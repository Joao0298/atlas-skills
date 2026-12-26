from __future__ import annotations
import ast
import importlib.util
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "Muse/catalog/atlas-skills-remediated/skills-imported"

def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

class RewardExecutionTests(unittest.TestCase):
    def test_generated_python_is_not_executed_by_default(self):
        path = CATALOG / "post-training-grpo-rl-training/examples/reward_functions_library.py"
        module = load_module("atlas_remediated_reward_library", path)
        completions = [[{"content": "raise RuntimeError('must not execute')"}]]
        self.assertEqual(module.code_execution_reward([], completions, []), [0.0])

    def test_reward_library_has_no_exec_or_eval_calls(self):
        path = CATALOG / "post-training-grpo-rl-training/examples/reward_functions_library.py"
        tree = ast.parse(path.read_text(encoding="utf-8"))
        calls = [node.func.id for node in ast.walk(tree)
                 if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)]
        self.assertNotIn("exec", calls)
        self.assertNotIn("eval", calls)
        self.assertNotIn("run_test_cases", [node.name for node in tree.body if isinstance(node, ast.FunctionDef)])

class WebServerLauncherTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_module("atlas_remediated_with_server", CATALOG / "webapp-testing/scripts/with_server.py")

    def test_argv_is_parsed_as_json_list(self):
        self.assertEqual(self.module.parse_argv('["python","server.py"]'), ["python", "server.py"])

    def test_shell_and_batch_executables_are_rejected(self):
        for raw in ('["bash","-c","whoami"]', '["npm.cmd","run","dev"]'):
            with self.subTest(raw=raw), self.assertRaises(Exception):
                self.module.parse_argv(raw)

    def test_main_uses_shell_false_and_explicit_cwd(self):
        fake_process = Mock()
        fake_process.poll.return_value = 0
        fake_run = Mock(return_value=Mock(returncode=0))
        argv = ["with_server.py", "--server", '["python","server.py"]',
                "--cwd", ".", "--port", "8000", "--timeout", "1",
                "--", "python", "test.py"]
        with patch.object(sys, "argv", argv), patch.object(self.module, "is_server_ready", return_value=True), patch.object(self.module.subprocess, "Popen", return_value=fake_process) as popen, patch.object(self.module.subprocess, "run", fake_run):
            self.assertEqual(self.module.main(), 0)
        self.assertIs(popen.call_args.kwargs["shell"], False)
        self.assertEqual(popen.call_args.args[0], ["python", "server.py"])
        self.assertIs(fake_run.call_args.kwargs["shell"], False)

class SyntaxRepairTests(unittest.TestCase):
    def test_remediated_python_files_compile(self):
        paths = [
            CATALOG / "post-training-grpo-rl-training/examples/reward_functions_library.py",
            CATALOG / "webapp-testing/scripts/with_server.py",
            CATALOG / "skill-comply/scripts/runner.py",
            CATALOG / "ui-design-system/scripts/design_token_generator.py",
            CATALOG / "brenda-database/scripts/brenda_queries.py",
            CATALOG / "typescript-expert/scripts/ts_diagnostic.py",
        ]
        for path in paths:
            with self.subTest(path=path):
                compile(path.read_text(encoding="utf-8"), str(path), "exec")

    def test_typescript_diagnostic_never_uses_shell(self):
        path = CATALOG / "typescript-expert/scripts/ts_diagnostic.py"
        tree = ast.parse(path.read_text(encoding="utf-8"))
        calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
        subprocess_calls = [node for node in calls if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and node.func.value.id == "subprocess"]
        self.assertTrue(subprocess_calls)
        for node in subprocess_calls:
            self.assertTrue(any(k.arg == "shell" and isinstance(k.value, ast.Constant) and k.value.value is False for k in node.keywords))
        self.assertNotIn("npx", path.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
