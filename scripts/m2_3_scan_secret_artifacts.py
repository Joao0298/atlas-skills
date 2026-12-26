from pathlib import Path
import json, re

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "Muse/catalog/atlas-skills-remediated"
EXCLUDED = {".git", "__pycache__", "node_modules", ".pytest_cache", ".venv", "venv"}
name_patterns = [
    re.compile(r"(?i)^id_(rsa|ed25519)$"),
    re.compile(r"(?i)\.(pem|p12|pfx|key|keystore|jks)$"),
    re.compile(r"(?i)^credentials\.json$"),
    re.compile(r"(?i)^\.pypirc$"),
    re.compile(r"(?i)^\.npmrc$"),
]
content_patterns = {
    "private_key_block": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "github_token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    "aws_access_key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "slack_token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b"),
    "google_api_key": re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b"),
    "stripe_live_secret": re.compile(r"\bsk_live_[A-Za-z0-9]{20,}\b"),
    "anthropic_api_key": re.compile(r"\bsk-ant-[A-Za-z0-9_-]{30,}\b"),
    "openai_project_key": re.compile(r"\bsk-proj-[A-Za-z0-9_-]{30,}\b"),
}
findings = []
scanned = 0
for path in CATALOG.rglob("*"):
    if not path.is_file() or any(x.lower() in EXCLUDED for x in path.parts):
        continue
    rel = path.relative_to(CATALOG).as_posix()
    if any(rx.search(path.name) for rx in name_patterns):
        findings.append({"file": rel, "rule": "sensitive_filename"})
    if path.suffix.lower() not in {".py",".js",".ts",".tsx",".jsx",".json",".yaml",".yml",".toml",".md",".txt",".sh",".ps1",".env",".ini",".cfg"}:
        continue
    if path.stat().st_size > 2_000_000:
        continue
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        continue
    scanned += 1
    for rule, rx in content_patterns.items():
        if rx.search(text):
            findings.append({"file": rel, "rule": rule})
result = {"text_files_scanned": scanned, "high_confidence_secret_indicators": len(findings), "findings": findings}
out = ROOT / "Muse/catalog/classification/m2.3/m2.3-secret-artifact-review.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))
