import json,csv,re,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/"Muse/catalog/classification"
data=json.loads((BASE/"skills-classified.json").read_text(encoding="utf-8"))
targets=[s for s in data["skills"] if s["category"] in ("Orquestra\u00e7\u00e3o","Seguran\u00e7a")]
patterns={"critical_destructive":r"\b(rm\s+-rf|format\s+[a-z]:|diskpart|del\s+/[fq]|drop\s+database|drop\s+table|truncate\s+table|shred\b|wipe\b)\b","privilege_escalation":r"\b(sudo|administrator|runas|privilege escalation|root access|elevated privileges)\b","credential_access":r"\b(api[_ -]?key|secret|password|credential|access token|private key|\.env)\b","network_access":r"\b(curl|wget|requests\.|fetch\(|https?://|websocket|socket|http client|network access)\b","shell_execution":r"\b(subprocess|os\.system|child_process|exec\(|spawn\(|shell command|powershell|bash|terminal)\b","filesystem_access":r"\b(read_file|write_file|filesystem|file system|delete file|modify files|directory traversal)\b","code_loading":r"\b(eval\(|exec\(|importlib|dynamic import|loadstring|base64|decode.{0,20}execute)\b","external_tools":r"\b(mcp|tool call|function call|browser|playwright|puppeteer|agent|delegate|orchestrat|workflow)\b","data_exfiltration":r"\b(exfiltrat|upload.{0,30}(data|file|secret)|send.{0,30}(credential|token|secret)|collect.{0,30}(password|token))\b"}
compiled={k:re.compile(v,re.I) for k,v in patterns.items()}
results=[]
for s in targets:
 p=ROOT/"Muse"/"catalog"/"awesome-muse-skills"/s["path"]
 if not p.exists():
  results.append({**s,"audit_status":"FILE_MISSING","risk_level":"CRITICAL","risk_flags":"file_missing","sha256":""}); continue
 raw=p.read_text(encoding="utf-8",errors="replace")
 flags=[k for k,rx in compiled.items() if rx.search(raw)]
 critical=bool(set(flags)&{"critical_destructive","data_exfiltration"})
 high=bool(set(flags)&{"privilege_escalation","credential_access","code_loading"})
 medium=bool(set(flags)&{"network_access","shell_execution","filesystem_access","external_tools"})
 risk="CRITICAL" if critical else "HIGH" if high else "MEDIUM" if medium else "LOW"
 fm=raw.split("---",2)[1] if raw.startswith("---") and raw.count("---")>=2 else ""
 deps=[line.strip() for line in fm.splitlines() if re.match(r"^\s*(dependencies|requires|tools|allowed-tools)\s*:",line,re.I)]
 results.append({**s,"audit_status":"STATIC_REVIEW_REQUIRED","risk_level":risk,"risk_flags":";".join(flags) or "none_detected","declared_dependencies":" | ".join(deps),"sha256":hashlib.sha256(raw.encode("utf-8")).hexdigest(),"file_exists":True})
out=BASE/"m2"; out.mkdir(exist_ok=True)
(out/"m2-audit.json").write_text(json.dumps({"scope_count":len(results),"method":"static keyword and frontmatter triage; not execution, sandboxing, or human certification","results":results},ensure_ascii=False,indent=2),encoding="utf-8")
fields=list(results[0].keys())
with (out/"m2-audit.csv").open("w",newline="",encoding="utf-8-sig") as f:
 w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(results)
cats=Counter(x["category"] for x in results); risks=Counter(x["risk_level"] for x in results); flags=Counter()
for x in results:
 for z in x["risk_flags"].split(";"):
  if z!="none_detected": flags[z]+=1
lines=["# Atlas Skills M2 â€” Static audit report","",f"- Audited scope: **{len(results)}** skills (OrquestraÃ§Ã£o + SeguranÃ§a).","- Method: static scan of SKILL.md text, frontmatter hints, and SHA-256 integrity fingerprints.","- No skill code was executed. No skill was activated or promoted.","- This is triage, not a human security review or proof of safety.","","## Scope by category",""]
for k,v in cats.items(): lines.append(f"- {k}: {v}")
lines += ["","## Risk triage",""]
for k in ("CRITICAL","HIGH","MEDIUM","LOW"): lines.append(f"- {k}: {risks[k]}")
lines += ["","## Detected indicators (overlapping)",""]
for k,v in flags.most_common(): lines.append(f"- {k}: {v}")
lines += ["","## Interpretation","- A detected term is an investigation signal, not proof of malicious behavior.","- No detected term does not establish that a skill is safe.","- Review CRITICAL/HIGH findings first; inspect context, provenance, dependencies, network destinations, secrets handling, and side effects.","- LOW means no listed indicator matched, not approved.","","## Files","- m2-audit.csv â€” reviewable inventory.","- m2-audit.json â€” full machine-readable results."]
(out/"m2-audit-report.md").write_text("\n".join(lines),encoding="utf-8")
print("M2_STATIC_AUDIT_COMPLETE",len(results),dict(cats),dict(risks),dict(flags))




