"""Run scenarios via claude -p and parse tool calls from stream-json output."""

from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path

from scripts.parser import ObservationEvent
from scripts.scenario_generator import Scenario

SANDBOX_BASE = Path(tempfile.gettempdir()) / "skill-comply-sandbox"
ALLOWED_MODELS = frozenset({"haiku", "sonnet", "opus"})
SANDBOX_IMAGE_ENV = "SKILL_COMPLY_SANDBOX_IMAGE"
API_KEY_ENV = "ANTHROPIC_API_KEY"
SAFE_SETUP_COMMANDS = frozenset({"mkdir", "touch"})
REPORT_VALUE_LIMIT = 5000


@dataclass(frozen=True)
class ScenarioRun:
    scenario: Scenario
    observations: tuple[ObservationEvent, ...]
    sandbox_dir: Path


def run_scenario(
    scenario: Scenario,
    model: str = "sonnet",
    max_turns: int = 30,
    timeout: int = 300,
) -> ScenarioRun:
    """Run only inside a digest-pinned Docker image with a constrained container."""
    if model not in ALLOWED_MODELS:
        raise ValueError(f"Unknown model: {model!r}. Allowed: {ALLOWED_MODELS}")
    image = os.environ.get(SANDBOX_IMAGE_ENV, "").strip()
    if not re.fullmatch(r"(?:[^@\s]+@sha256:[0-9a-f]{64}|sha256:[0-9a-f]{64})", image):
        raise RuntimeError(
            f"Execution disabled: set {SANDBOX_IMAGE_ENV} to a reviewed image pinned by sha256 digest or an immutable local sha256 image ID."
        )
    if not os.environ.get(API_KEY_ENV):
        raise RuntimeError(f"Execution disabled: {API_KEY_ENV} is required for the isolated runner.")
    docker = shutil.which("docker")
    if not docker:
        raise RuntimeError("Execution disabled: Docker CLI is not available.")
    sandbox_dir = _safe_sandbox_dir(scenario.id)
    _setup_sandbox(sandbox_dir, scenario)
    argv = [
        docker, "run", "--rm", "--pull=never", "--network", "bridge",
        "--read-only", "--tmpfs", "/tmp:rw,noexec,nosuid,size=128m",
        "--cap-drop=ALL", "--security-opt=no-new-privileges",
        "--pids-limit=128", "--memory=1g", "--cpus=1", "--user=10001:10001",
        "--mount", f"type=bind,source={sandbox_dir.resolve()},target=/workspace",
        "--workdir", "/workspace", "--env", "HOME=/tmp", "--env", API_KEY_ENV,
        image, "claude", "-p", scenario.prompt,
        "--model", model, "--max-turns", str(max_turns),
        "--add-dir", "/workspace", "--allowedTools", "Read,Write,Edit,Glob,Grep",
        "--output-format", "stream-json", "--verbose",
    ]
    result = subprocess.run(argv, shell=False, capture_output=True, text=True,
                            timeout=timeout, cwd=sandbox_dir)
    nonfatal_max_turns = result.returncode == 1 and '"terminal_reason":"max_turns"' in result.stdout
    if result.returncode != 0 and not nonfatal_max_turns:
        raise RuntimeError(
            f"isolated claude runner failed (rc={result.returncode}): "
            f"stderr={result.stderr[:500]!r} stdout_tail={result.stdout[-500:]!r}"
        )
    observations = _parse_stream_json(result.stdout)
    return ScenarioRun(scenario=scenario, observations=tuple(observations), sandbox_dir=sandbox_dir)


def _safe_sandbox_dir(scenario_id: str) -> Path:
    """Sanitize scenario ID and ensure path stays within sandbox base."""
    safe_id = re.sub(r"[^a-zA-Z0-9\-_]", "_", scenario_id)
    path = SANDBOX_BASE / safe_id
    # Validate path stays within sandbox base (raises ValueError on traversal)
    path.resolve().relative_to(SANDBOX_BASE.resolve())
    return path


def _safe_setup_target(sandbox_dir: Path, raw_path: str) -> Path:
    """Resolve a relative setup path without allowing traversal or symlinks."""
    if not raw_path or Path(raw_path).is_absolute() or re.match(r"^[A-Za-z]:", raw_path):
        raise ValueError(f"setup path must be relative to the scenario workspace: {raw_path!r}")
    if "\\" in raw_path or any(char in raw_path for char in ";&|<>$" + chr(96)):
        raise ValueError(f"unsafe character in setup path: {raw_path!r}")
    parts = Path(raw_path).parts
    if any(part in {"..", "."} for part in parts):
        raise ValueError(f"path traversal is not allowed: {raw_path!r}")
    root = sandbox_dir.resolve()
    candidate = root
    for part in parts:
        candidate = candidate / part
        if candidate.is_symlink():
            raise ValueError(f"symlinks are not allowed in setup paths: {raw_path!r}")
        candidate.resolve().relative_to(root)
    return candidate


def _setup_sandbox(sandbox_dir: Path, scenario: Scenario) -> None:
    """Create a fresh workspace; accept only safe, declarative mkdir/touch setup."""
    if sandbox_dir.is_symlink():
        raise ValueError("scenario workspace must not be a symlink")
    if sandbox_dir.exists():
        shutil.rmtree(sandbox_dir)
    sandbox_dir.mkdir(parents=True)
    for command in scenario.setup_commands:
        if any(char in command for char in ";&|<>$" + chr(96) + "\n\r"):
            raise ValueError("shell operators are forbidden in setup_commands")
        parts = shlex.split(command)
        if not parts:
            continue
        operation, *arguments = parts
        if operation not in SAFE_SETUP_COMMANDS:
            raise ValueError(
                f"setup command {operation!r} is disabled; package managers and arbitrary executables "
                "must be baked into a reviewed, digest-pinned sandbox image"
            )
        if operation == "mkdir":
            if arguments[:1] == ["-p"]:
                arguments = arguments[1:]
            if not arguments:
                raise ValueError("mkdir requires at least one relative path")
            for raw_path in arguments:
                _safe_setup_target(sandbox_dir, raw_path).mkdir(parents=True, exist_ok=True)
        elif operation == "touch":
            if not arguments or any(arg.startswith("-") for arg in arguments):
                raise ValueError("touch accepts relative file paths only")
            for raw_path in arguments:
                target = _safe_setup_target(sandbox_dir, raw_path)
                target.parent.mkdir(parents=True, exist_ok=True)
                if target.is_symlink():
                    raise ValueError(f"symlink target is not allowed: {raw_path!r}")
                target.touch(exist_ok=True)


def _redact_home_path(text: str) -> str:
    """Replace the operator's home directory with a portable placeholder.

    Observations flow into grade() and then into a written report
    (results/<skill>.md) that's meant to be read, diffed, and shared â€”
    an absolute path bakes the operator's username into every tool call
    that happened to touch anything under $HOME (including the sandbox
    itself, which lives under a tempdir but scenario setup_commands or
    an agent's own tool calls can still reference $HOME directly).
    """
    home = str(Path.home()).rstrip("/\\")
    if not home or home == "/" or re.fullmatch(r"[A-Za-z]:", home):
        return text

    parts = re.split(r"[\\/]+", home)
    home_pattern = r"[\\/]".join(re.escape(part) for part in parts)
    right_boundary = r"(?=$|[\\/]|[\s\"'`,;:)}\]])"
    flags = re.IGNORECASE if re.match(r"^[A-Za-z]:[\\/]", home) else 0
    pattern = re.compile(
        rf"(?<![\w.~+-]){home_pattern}{right_boundary}",
        flags,
    )
    return pattern.sub("~", text)


def _redact_home_paths(value: object) -> object:
    """Return a copy with home paths redacted from string keys and leaves.

    Redacted mapping keys receive a stable numeric suffix when two original
    keys collapse to the same portable value. This preserves every observation
    without leaking the original home path or silently dropping data.
    """
    if isinstance(value, str):
        return _redact_home_path(value)
    if isinstance(value, dict):
        redacted: dict[object, object] = {}
        for key, item in value.items():
            redacted_key = _redact_home_path(key) if isinstance(key, str) else key
            candidate = redacted_key
            suffix = 2
            while candidate in redacted:
                candidate = f"{redacted_key}#{suffix}"
                suffix += 1
            redacted[candidate] = _redact_home_paths(item)
        return redacted
    if isinstance(value, list):
        return [_redact_home_paths(item) for item in value]
    return value


def _serialize_report_value(value: object) -> str:
    """Redact structured report data before encoding and truncating it."""
    redacted = _redact_home_paths(value)
    if isinstance(redacted, (dict, list)):
        serialized = json.dumps(redacted)
    else:
        serialized = str(redacted)
    return serialized[:REPORT_VALUE_LIMIT]


def _parse_stream_json(stdout: str) -> list[ObservationEvent]:
    """Parse claude -p stream-json output into ObservationEvents.

    Stream-json format:
    - type=assistant with content[].type=tool_use â†’ tool call (name, input)
    - type=user with content[].type=tool_result â†’ tool result (output)
    """
    events: list[ObservationEvent] = []
    pending: dict[str, dict] = {}
    event_counter = 0

    for line in stdout.strip().splitlines():
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue

        msg_type = msg.get("type")

        if msg_type == "assistant":
            content = msg.get("message", {}).get("content", [])
            for block in content:
                if block.get("type") == "tool_use":
                    tool_use_id = block.get("id", "")
                    tool_input = block.get("input", {})
                    pending[tool_use_id] = {
                        "tool": block.get("name", "unknown"),
                        "input": _serialize_report_value(tool_input),
                        "order": event_counter,
                    }
                    event_counter += 1

        elif msg_type == "user":
            content = msg.get("message", {}).get("content", [])
            if isinstance(content, list):
                for block in content:
                    tool_use_id = block.get("tool_use_id", "")
                    if tool_use_id in pending:
                        info = pending.pop(tool_use_id)
                        output_content = block.get("content", "")
                        events.append(ObservationEvent(
                            timestamp=f"T{info['order']:04d}",
                            event="tool_complete",
                            tool=info["tool"],
                            session=msg.get("session_id", "unknown"),
                            input=info["input"],
                            output=_serialize_report_value(output_content),
                        ))

    for _tool_use_id, info in pending.items():
        events.append(ObservationEvent(
            timestamp=f"T{info['order']:04d}",
            event="tool_complete",
            tool=info["tool"],
            session="unknown",
            input=info["input"],
            output="",
        ))

    return sorted(events, key=lambda e: e.timestamp)
