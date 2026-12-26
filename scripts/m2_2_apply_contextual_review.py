import csv, json
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
base = root / "Muse/catalog/classification/m2.2"
audit_path = base / "m2.2-audit.json"
data = json.loads(audit_path.read_text(encoding="utf-8"))
for item in data["findings"]:
    if item["skill"] == "typescript-expert" and item["rule"] == "subprocess_shell_true":
        item["severity"] = "MEDIUM"
counts = Counter(x["severity"] for x in data["findings"])
data["summary"]["severity_counts"] = dict(counts)
audit_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
(base / "m2.2-summary.json").write_text(json.dumps(data["summary"], ensure_ascii=False, indent=2), encoding="utf-8")
cols = ["skill","skill_path","file","line","rule","severity","evidence"]
with (base / "m2.2-findings.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(data["findings"])
report = (base / "m2.2-audit-report.md").read_text(encoding="utf-8")
report = report.replace("- HIGH: 3", "- HIGH: 2").replace("- MEDIUM: 15", "- MEDIUM: 16")
(base / "m2.2-audit-report.md").write_text(report, encoding="utf-8")
print("Contextual review applied:", dict(counts))
