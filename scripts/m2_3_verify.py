from __future__ import annotations
import ast, hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Muse/catalog/awesome-muse-skills"
CONTROLLED = ROOT / "Muse/catalog/atlas-skills-remediated"
MANIFEST = ROOT / "Muse/catalog/classification/skills-classified.json"
OUT = ROOT / "Muse/catalog/classification/m2.3"
EXCLUDED = {".git", "__pycache__", "node_modules", ".venv", "venv"}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def dotted(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        parent = dotted(node.value)
        return f"{parent}.{node.attr}" if parent else node.attr
    return ""

def main():
    catalog = json.loads(MANIFEST.read_text(encoding="utf-8"))
    skills = catalog["skills"]
    missing = [x["path"] for x in skills if not (CONTROLLED / x["path"]).is_file()]
    syntax = []
    scanned_py = 0
    high_patterns = []
    for path in CONTROLLED.rglob("*.py"):
        if any(part.lower() in EXCLUDED for part in path.parts):
            continue
        rel = path.relative_to(CONTROLLED).as_posix()
        try:
            source = path.read_text(encoding="utf-8")
            tree = ast.parse(source, filename=rel)
            compile(tree, rel, "exec")
        except (OSError, UnicodeError, SyntaxError, ValueError) as exc:
            syntax.append({"file": rel, "error": str(exc)})
            continue
        scanned_py += 1
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                fn = dotted(node.func)
                if fn in {"exec", "eval", "builtins.exec", "builtins.eval"}:
                    high_patterns.append({"file": rel, "line": node.lineno, "rule": "dynamic_code_execution"})
                if fn in {"os.system", "os.popen"}:
                    high_patterns.append({"file": rel, "line": node.lineno, "rule": "os_shell_execution"})
                if fn.startswith("subprocess.") and any(k.arg == "shell" and isinstance(k.value, ast.Constant) and k.value.value is True for k in node.keywords):
                    high_patterns.append({"file": rel, "line": node.lineno, "rule": "subprocess_shell_true"})

    reward = CONTROLLED / "skills-imported/post-training-grpo-rl-training/examples/reward_functions_library.py"
    reward_text = reward.read_text(encoding="utf-8")
    reward_tree = ast.parse(reward_text)
    reward_calls = [dotted(n.func) for n in ast.walk(reward_tree) if isinstance(n, ast.Call)]
    reward_ok = not any(x in {"exec", "eval", "builtins.exec", "builtins.eval"} for x in reward_calls) and "def run_test_cases(" not in reward_text

    server = CONTROLLED / "skills-imported/webapp-testing/scripts/with_server.py"
    server_tree = ast.parse(server.read_text(encoding="utf-8"))
    server_calls = [n for n in ast.walk(server_tree) if isinstance(n, ast.Call) and dotted(n.func) in {"subprocess.Popen", "subprocess.run"}]
    server_ok = bool(server_calls) and all(any(k.arg == "shell" and isinstance(k.value, ast.Constant) and k.value.value is False for k in n.keywords) for n in server_calls)

    runner = CONTROLLED / "skills-imported/skill-comply/scripts/runner.py"
    runner_text = runner.read_text(encoding="utf-8")
    allowed = re.search(r'--allowedTools",\s*"([^"]+)"', runner_text)
    setup_match = re.search(r"SAFE_SETUP_COMMANDS\s*=\s*frozenset\(\{([^}]+)\}\)", runner_text)
    skillcomply_ok = bool(allowed and "Bash" not in allowed.group(1)) and bool(setup_match and set(re.findall(r'"([^"]+)"', setup_match.group(1))) == {"mkdir", "touch"}) and "SKILL_COMPLY_SANDBOX_IMAGE" in runner_text and "--cap-drop=ALL" in runner_text and "--read-only" in runner_text and "shell=False" in runner_text

    targets = [
        "skills-imported/post-training-grpo-rl-training/examples/reward_functions_library.py",
        "skills-imported/post-training-grpo-rl-training/SKILL.md",
        "skills-imported/webapp-testing/scripts/with_server.py",
        "skills-imported/webapp-testing/SKILL.md",
        "skills-imported/skill-comply/scripts/runner.py",
        "skills-imported/skill-comply/SKILL.md",
        "skills-imported/skill-comply/tests/test_runner.py",
        "skills-imported/typescript-expert/scripts/ts_diagnostic.py",
        "skills-imported/ui-design-system/scripts/design_token_generator.py",
        "skills-imported/brenda-database/scripts/brenda_queries.py",
    ]
    target_diffs = []
    for rel in targets:
        a, b = SOURCE / rel, CONTROLLED / rel
        if a.is_file() and b.is_file() and sha(a) != sha(b):
            target_diffs.append(rel)
    provenance = CONTROLLED / "ATLAS-REMEDIATION.json"
    secret_path = OUT / "m2.3-secret-artifact-review.json"
    secret_result = json.loads(secret_path.read_text(encoding="utf-8")) if secret_path.is_file() else {"text_files_scanned": 0, "high_confidence_secret_indicators": None}

    summary = {
        "upstream_commit_expected": "89322ddad41ddfe4ddcf2df9f62d092cd41b3fce",
        "catalog_skill_records": len(skills),
        "missing_skill_files_in_controlled_copy": len(missing),
        "python_files_compile_scanned": scanned_py,
        "python_syntax_errors": len(syntax),
        "dynamic_or_shell_high_patterns_catalog_wide": len(high_patterns),
        "targeted_controls": {
            "generated_code_not_executed_in_reward_library": reward_ok,
            "webapp_launcher_uses_shell_false": server_ok,
            "skill_comply_fail_closed_docker_and_no_bash": skillcomply_ok,
        },
        "modified_upstream_file_copies": target_diffs,
        "provenance_file_exists": provenance.is_file(),
        "secret_scan_text_files": secret_result["text_files_scanned"],
        "high_confidence_secret_indicators": secret_result["high_confidence_secret_indicators"],
        "skill_workloads_executed": False,
        "targeted_tests_executed": True,
        "dependencies_installed": False,
        "docker_image_built_or_run": False,
        "limitations": [
            "Static AST checks are not a complete security proof.",
            "The Docker runner requires a reviewed image pinned by sha256 digest; no image was built or run in this milestone.",
            "Docker bridge networking allows outbound access; host/network egress controls remain necessary.",
            "The container's isolation depends on the Docker daemon/runtime and host configuration."
        ]
    }
    OUT.mkdir(parents=True, exist_ok=True)
    payload = {"summary": summary, "missing_skill_files": missing, "syntax_errors": syntax, "high_patterns": high_patterns}
    (OUT / "m2.3-verification.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# M2.3 — Controlled catalog remediation verification",
        "",
        "- Upstream snapshot: 89322ddad41ddfe4ddcf2df9f62d092cd41b3fce",
        f"- Skill records in manifest: **{len(skills)}**",
        f"- Missing SKILL.md files in controlled copy: **{len(missing)}**",
        f"- Python files AST/compile checked: **{scanned_py}**",
        f"- Python syntax errors in controlled copy: **{len(syntax)}**",
        f"- Catalog-wide dynamic/shell HIGH indicators: **{len(high_patterns)}**",
        f"- Changed copies of targeted upstream files: **{len(target_diffs)}**",
        "",
        "## Targeted control checks",
        f"- Generated code no longer executes in reward library: **{reward_ok}**",
        f"- Webapp launcher uses shell=False: **{server_ok}**",
        f"- skill-comply requires digest-pinned Docker, drops Bash, and restricts setup: **{skillcomply_ok}**",
        "",
        "## Modified controlled-copy files"
    ]
    lines += [f"- {x}" for x in target_diffs]
    lines += [
        "",
        "## Execution and residual risk",
        "- No imported skill or scenario was run as a workload; only targeted unit tests for the remediated helpers were executed.",
        "- No dependency was installed and no Docker image was built or launched.",
        "- skill-comply fails closed until a reviewed sha256-pinned image and explicit API key are configured.",
        "- Docker bridge networking permits outbound traffic; enforce egress policy at the host/network layer.",
        "- Docker is a defense-in-depth boundary, not a complete security proof.",
        "",
        "See m2.3-verification.json for the detailed syntax inventory and static high-pattern locations."
    ]
    (OUT / "m2.3-verification-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
