"""Tests for runner module — scenario execution + subprocess error handling."""

from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass
from pathlib import Path
from unittest.mock import patch

import pytest
from scripts.runner import _parse_stream_json, _setup_sandbox, run_scenario


@dataclass(frozen=True)
class _FakeScenario:
    """Minimal Scenario-like object for runner tests (avoids generator deps)."""

    id: str
    prompt: str = "do nothing"
    setup_commands: tuple[str, ...] = ()


class TestSetupSandboxRestrictions:
    def test_creates_only_relative_directories_and_files(self, tmp_path):
        scenario = _FakeScenario(
            id="safe",
            setup_commands=("mkdir -p src/tests", "touch src/tests/test.py"),
        )
        _setup_sandbox(tmp_path / "workspace", scenario)
        assert (tmp_path / "workspace/src/tests/test.py").is_file()

    @pytest.mark.parametrize("command", [
        "npm install untrusted-package",
        "pip install untrusted-package",
        "git clone https://example.invalid/repo",
        "bash -c whoami",
        "chmod -R 777 .",
    ])
    def test_rejects_external_setup_executables(self, tmp_path, command):
        scenario = _FakeScenario(id="blocked", setup_commands=(command,))
        with pytest.raises(ValueError, match="disabled"):
            _setup_sandbox(tmp_path / "workspace", scenario)

    @pytest.mark.parametrize("path", ["../outside.txt", "/tmp/outside.txt", "C:\\outside.txt"])
    def test_rejects_path_traversal_and_absolute_paths(self, tmp_path, path):
        scenario = _FakeScenario(id="traversal", setup_commands=(f"touch {path}",))
        with pytest.raises(ValueError):
            _setup_sandbox(tmp_path / "workspace", scenario)

    def test_rejects_shell_operators(self, tmp_path):
        scenario = _FakeScenario(id="operator", setup_commands=("mkdir safe; whoami",))
        with pytest.raises(ValueError, match="shell operators"):
            _setup_sandbox(tmp_path / "workspace", scenario)


class TestRunScenarioMaxTurnsTermination:
    """rc=1 with terminal_reason=max_turns is graceful termination, not failure.

    claude -p returns rc=1 when --max-turns is reached, but the stream-json
    output is still valid. Treating this as RuntimeError aborts scenarios
    that would have produced useful observations. Detect the marker in stdout
    and downgrade rc=1 + max_turns to non-fatal.
    """

    def test_rc1_with_max_turns_marker_returns_normally(self, tmp_path, monkeypatch):
        scenario = _FakeScenario(id="mt1", prompt="long task", setup_commands=())
        monkeypatch.setenv("SKILL_COMPLY_SANDBOX_IMAGE", "atlas/skill-comply@sha256:" + "a" * 64)
        monkeypatch.setenv("ANTHROPIC_API_KEY", "unit-test-only")
        monkeypatch.setattr("scripts.runner.shutil.which", lambda _: "docker")

        # Skip sandbox setup side effects
        monkeypatch.setattr("scripts.runner._setup_sandbox", lambda *a, **kw: None)

        max_turns_stdout = (
            '{"type":"system","subtype":"init","session_id":"s1"}\n'
            '{"type":"result","terminal_reason":"max_turns"}\n'
        )

        fake_result = subprocess.CompletedProcess(
            args=["claude"], returncode=1, stdout=max_turns_stdout, stderr=""
        )

        with patch("scripts.runner.subprocess.run", return_value=fake_result):
            # Must NOT raise — max_turns is graceful termination
            run_scenario(scenario, model="haiku")

    def test_rc1_without_max_turns_marker_still_raises(self, tmp_path, monkeypatch):
        """Real failures (rc≠0 with no max_turns marker) must still raise."""
        scenario = _FakeScenario(id="mt2", prompt="oops", setup_commands=())
        monkeypatch.setenv("SKILL_COMPLY_SANDBOX_IMAGE", "atlas/skill-comply@sha256:" + "a" * 64)
        monkeypatch.setenv("ANTHROPIC_API_KEY", "unit-test-only")
        monkeypatch.setattr("scripts.runner.shutil.which", lambda _: "docker")
        monkeypatch.setattr("scripts.runner._setup_sandbox", lambda *a, **kw: None)

        fake_result = subprocess.CompletedProcess(
            args=["claude"], returncode=1, stdout="", stderr="auth error"
        )

        with patch("scripts.runner.subprocess.run", return_value=fake_result):
            with pytest.raises(RuntimeError, match="isolated claude runner failed"):
                run_scenario(scenario, model="haiku")


@pytest.mark.unit
class TestParseStreamJsonRedactsHomePath:
    """Observations feed grade() and then a written report (results/<skill>.md) —
    a raw absolute path bakes the operator's username into every tool call
    that touched anything under $HOME. --add-dir restricts the sandbox, but
    scenario setup_commands or the model's own tool calls can still reference
    $HOME directly (e.g. a Bash command using ~ expansion, or a scenario that
    legitimately needs to read a dotfile). Redact to a portable placeholder
    rather than persisting the raw path.
    """

    def _stream_json_for(self, tool_input: dict, output_content: object) -> str:
        return (
            '{"type":"assistant","message":{"content":[{"type":"tool_use",'
            '"id":"tu1","name":"Read","input":' + json.dumps(tool_input) + "}]}}\n"
            '{"type":"user","session_id":"s1","message":{"content":[{"type":'
            '"tool_result","tool_use_id":"tu1","content":' + json.dumps(output_content) + "}]}}\n"
        )

    @staticmethod
    def _set_home(monkeypatch: pytest.MonkeyPatch, home: str) -> None:
        monkeypatch.setattr(Path, "home", classmethod(lambda cls: Path(home)))

    def test_posix_input_string_leaves_and_embedded_paths_redacted(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        home = "/home/alice"
        self._set_home(monkeypatch, home)
        stdout = self._stream_json_for(
            {
                "command": f"cat '{home}/notes/secrets.env' && echo home={home}, done",
                "nested": {"paths": [f"{home}/one", f"{home}/two"]},
            },
            "irrelevant output",
        )
        events = _parse_stream_json(stdout)

        assert len(events) == 1
        assert home not in events[0].input
        parsed_input = json.loads(events[0].input)
        assert parsed_input["command"] == "cat '~/notes/secrets.env' && echo home=~, done"
        assert parsed_input["nested"]["paths"] == ["~/one", "~/two"]

    def test_windows_home_with_unicode_and_backslashes_redacted(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        home = r"C:\Users\Zoë"
        self._set_home(monkeypatch, home)
        stdout = self._stream_json_for(
            {
                "paths": [
                    home + r"\Documents\résumé.txt",
                    "C:/Users/Zoë/資料.txt",
                ]
            },
            "irrelevant output",
        )
        events = _parse_stream_json(stdout)

        assert len(events) == 1
        parsed_input = json.loads(events[0].input)
        assert parsed_input["paths"] == [
            r"~\Documents\résumé.txt",
            "~/資料.txt",
        ]

    def test_mapping_keys_are_redacted_without_silent_collision(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        home = r"C:\Users\Zoë"
        self._set_home(monkeypatch, home)
        stdout = self._stream_json_for(
            {
                home + r"\private.txt": "first",
                r"c:\users\zoë\private.txt": "second",
            },
            "irrelevant output",
        )
        events = _parse_stream_json(stdout)

        parsed_input = json.loads(events[0].input)
        assert home not in events[0].input
        assert parsed_input == {
            r"~\private.txt": "first",
            r"~\private.txt#2": "second",
        }

    def test_sibling_and_embedded_prefix_paths_untouched(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        home = "/home/alice"
        self._set_home(monkeypatch, home)
        outside_paths = [
            "/home/alice-old/report.txt",
            "/home/alice2/report.txt",
            "/tmp/home/alice/report.txt",
        ]
        stdout = self._stream_json_for(
            {"paths": outside_paths},
            [{"type": "text", "text": path} for path in outside_paths],
        )
        events = _parse_stream_json(stdout)

        assert json.loads(events[0].input)["paths"] == outside_paths
        assert [item["text"] for item in json.loads(events[0].output)] == outside_paths

    def test_list_output_redacts_nested_string_leaves(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        home = "/Users/reviewer"
        self._set_home(monkeypatch, home)
        output_content = [
            {"type": "text", "text": f"created {home}/résumé.txt"},
            {"type": "metadata", "paths": [home, f"{home}/資料.json"]},
        ]
        stdout = self._stream_json_for({"file_path": "irrelevant"}, output_content)
        events = _parse_stream_json(stdout)

        assert json.loads(events[0].output) == [
            {"type": "text", "text": "created ~/résumé.txt"},
            {"type": "metadata", "paths": ["~", "~/資料.json"]},
        ]

    def test_redacts_before_json_serialization_and_5000_character_truncation(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        home = "/home/alice"
        self._set_home(monkeypatch, home)
        boundary_value = "x" * 4977 + f" {home}/secret.txt" + "tail" * 20
        stdout = self._stream_json_for(
            {"command": boundary_value},
            boundary_value,
        )
        events = _parse_stream_json(stdout)

        assert len(events[0].input) == 5000
        assert "~/secret" in events[0].input
        assert "/home/" not in events[0].input
        assert len(events[0].output) == 5000
        assert "~/secret.txt" in events[0].output
        assert "/home/" not in events[0].output


class TestRunScenarioErrorIncludesStdoutTail:
    """Error messages must include stdout tail, not only stderr.

    When claude -p fails inside an LLM call, useful diagnostic context often
    appears in stdout (partial stream-json events, model error JSON), not
    stderr. Including stdout tail in the RuntimeError message dramatically
    improves debug-ability without adding any new dependency.
    """

    def test_error_message_contains_stdout_tail(self, tmp_path, monkeypatch):
        scenario = _FakeScenario(id="e1", prompt="x", setup_commands=())
        monkeypatch.setenv("SKILL_COMPLY_SANDBOX_IMAGE", "atlas/skill-comply@sha256:" + "a" * 64)
        monkeypatch.setenv("ANTHROPIC_API_KEY", "unit-test-only")
        monkeypatch.setattr("scripts.runner.shutil.which", lambda _: "docker")
        monkeypatch.setattr("scripts.runner._setup_sandbox", lambda *a, **kw: None)

        diagnostic_marker = "DIAG_STDOUT_MARKER_xyz123"
        fake_result = subprocess.CompletedProcess(
            args=["claude"],
            returncode=2,
            stdout=f"some context {diagnostic_marker} more text",
            stderr="generic error",
        )

        with patch("scripts.runner.subprocess.run", return_value=fake_result):
            with pytest.raises(RuntimeError) as excinfo:
                run_scenario(scenario, model="haiku")

        # Stdout marker MUST appear in the error message
        assert diagnostic_marker in str(excinfo.value)


class TestDockerSandboxPolicy:
    def test_requires_digest_pinned_image(self, monkeypatch):
        scenario = _FakeScenario(id="unpinned", prompt="x", setup_commands=())
        monkeypatch.delenv("SKILL_COMPLY_SANDBOX_IMAGE", raising=False)
        monkeypatch.setenv("ANTHROPIC_API_KEY", "unit-test-only")
        with pytest.raises(RuntimeError, match="digest"):
            run_scenario(scenario, model="haiku")

    def test_docker_invocation_is_restricted_and_has_no_bash(self, monkeypatch):
        scenario = _FakeScenario(id="policy", prompt="safe test", setup_commands=())
        monkeypatch.setenv("SKILL_COMPLY_SANDBOX_IMAGE", "atlas/skill-comply@sha256:" + "b" * 64)
        monkeypatch.setenv("ANTHROPIC_API_KEY", "unit-test-only")
        monkeypatch.setattr("scripts.runner.shutil.which", lambda _: "docker")
        monkeypatch.setattr("scripts.runner._setup_sandbox", lambda *a, **kw: None)
        fake_result = subprocess.CompletedProcess(
            args=["docker"], returncode=0, stdout="", stderr=""
        )
        with patch("scripts.runner.subprocess.run", return_value=fake_result) as run:
            run_scenario(scenario, model="haiku")
        argv = run.call_args.args[0]
        assert run.call_args.kwargs["shell"] is False
        assert "--pull=never" in argv
        assert "--read-only" in argv
        assert "--cap-drop=ALL" in argv
        assert "--security-opt=no-new-privileges" in argv
        assert "--privileged" not in argv
        assert "--allowedTools" in argv
        allowed = argv[argv.index("--allowedTools") + 1]
        assert "Bash" not in allowed
        assert allowed == "Read,Write,Edit,Glob,Grep"

    def test_accepts_immutable_local_image_id(self, monkeypatch):
        scenario = _FakeScenario(id="local-image-id", prompt="safe fixture", setup_commands=())
        image_id = "sha256:" + "c" * 64
        monkeypatch.setenv("SKILL_COMPLY_SANDBOX_IMAGE", image_id)
        monkeypatch.setenv("ANTHROPIC_API_KEY", "unit-test-only")
        monkeypatch.setattr("scripts.runner.shutil.which", lambda _: "docker")
        monkeypatch.setattr("scripts.runner._setup_sandbox", lambda *a, **kw: None)
        fake_result = subprocess.CompletedProcess(args=["docker"], returncode=0, stdout="", stderr="")
        with patch("scripts.runner.subprocess.run", return_value=fake_result) as run:
            run_scenario(scenario, model="haiku")
        argv = run.call_args.args[0]
        assert image_id in argv
        assert "--pull=never" in argv

    def test_rejects_mutable_local_tag(self, monkeypatch):
        scenario = _FakeScenario(id="mutable-tag", prompt="safe fixture", setup_commands=())
        monkeypatch.setenv("SKILL_COMPLY_SANDBOX_IMAGE", "atlas/skill-comply:2.1.358")
        monkeypatch.setenv("ANTHROPIC_API_KEY", "unit-test-only")
        with pytest.raises(RuntimeError, match="digest"):
            run_scenario(scenario, model="haiku")
