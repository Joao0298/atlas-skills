from pathlib import Path
from difflib import unified_diff

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Muse/catalog/awesome-muse-skills"
CONTROLLED = ROOT / "Muse/catalog/atlas-skills-remediated"
PATCH = ROOT / "patches/m2.3/atlas-m2.3-remediation.patch"
FILES = [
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
parts = []
for rel in FILES:
    before = (SOURCE / rel).read_text(encoding="utf-8").splitlines(keepends=True)
    after = (CONTROLLED / rel).read_text(encoding="utf-8").splitlines(keepends=True)
    for line in unified_diff(before, after, fromfile=f"a/{rel}", tofile=f"b/{rel}"):
        if not line.endswith("\n") and line[:1] in " +-":
            parts.append(line + "\n")
            parts.append("\\ No newline at end of file\n")
        else:
            parts.append(line)
PATCH.parent.mkdir(parents=True, exist_ok=True)
PATCH.write_text("".join(parts), encoding="utf-8", newline="")
packed = PATCH.with_suffix(PATCH.suffix + ".gz")
with PATCH.open("rb") as src, __import__("gzip").open(packed, "wb", compresslevel=9) as dst:
    dst.writelines(src)
PATCH.unlink()
print(f"Wrote {packed.relative_to(ROOT)} for {len(FILES)} files ({packed.stat().st_size} bytes).")
