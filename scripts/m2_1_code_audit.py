import ast,json,csv,re
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/"Muse/catalog/classification"
SRC=ROOT/"Muse/catalog/awesome-muse-skills"
INV=json.loads((BASE/"skills-classified.json").read_text(encoding="utf-8"))
AUD=json.loads((BASE/"m2/m2-audit.json").read_text(encoding="utf-8"))
risk_by_path={x["path"]:x["risk_level"] for x in AUD["results"]}
exts={".py",".pyw",".js",".jsx",".ts",".tsx",".mjs",".cjs",".sh",".bash",".zsh",".ps1",".bat",".cmd",".go",".rs",".java",".kt",".kts",".php",".rb",".pl",".lua",".sql",".yaml",".yml",".json",".toml",".tf",".hcl",".c",".cc",".cpp",".h",".hpp",".cs",".swift",".scala"}
findings=[]; skills=[]; total=0; skipped=0
def add(skill,p,line,rule,sev,evidence):
 findings.append({"skill":skill["name"],"skill_path":skill["path"],"file":str(p.relative_to(SRC)).replace("\\","/"),"line":line,"rule":rule,"severity":sev,"evidence":evidence.strip()[:300]})
def dotted(n):
 if isinstance(n,ast.Name): return n.id
 if isinstance(n,ast.Attribute): return dotted(n.value)+"."+n.attr
 return ""
for skill in INV["skills"]:
 if skill["category"] not in ("Orquestração","Segurança"): continue
 folder=SRC/Path(skill["path"]).parent
 if not folder.exists():
  skills.append({"name":skill["name"],"path":skill["path"],"category":skill["category"],"m2_risk":risk_by_path.get(skill["path"],"UNKNOWN"),"folder_exists":False,"code_files":0,"findings":0,"code_risk":"CRITICAL","status":"MISSING_FOLDER"}); continue
 local=[]; count=0
 for p in folder.rglob("*"):
  if not p.is_file() or any(x.lower() in {".git","node_modules","vendor",".venv","venv","__pycache__","dist","build"} for x in p.parts): continue
  if p.suffix.lower() not in exts and p.name.lower() not in {"dockerfile","makefile","justfile"}: continue
  try:
   if p.stat().st_size>2_000_000: skipped+=1; continue
   raw=p.read_text(encoding="utf-8",errors="replace")
  except Exception: skipped+=1; continue
  count+=1; total+=1
  if p.suffix.lower() in {".py",".pyw"}:
   try: tree=ast.parse(raw)
   except SyntaxError: tree=None
   if tree:
    for n in ast.walk(tree):
     if isinstance(n,ast.Call):
      fn=dotted(n.func); sev=None; rule=None
      if fn in {"eval","exec","builtins.eval","builtins.exec"}: rule="dynamic_code_execution"; sev="HIGH"
      elif fn in {"os.system","os.popen"}: rule="os_shell_execution"; sev="HIGH"
      elif fn in {"subprocess.run","subprocess.call","subprocess.Popen","subprocess.check_output","subprocess.check_call"} and any(k.arg=="shell" and isinstance(k.value,ast.Constant) and k.value.value is True for k in n.keywords): rule="subprocess_shell_true"; sev="HIGH"
      elif fn in {"pickle.load","pickle.loads","marshal.loads"}: rule="unsafe_deserialization"; sev="HIGH"
      elif fn=="yaml.load" and not any(k.arg=="Loader" for k in n.keywords): rule="yaml_load_without_explicit_loader"; sev="HIGH"
      elif fn in {"shutil.rmtree","os.remove","os.unlink"}: rule="filesystem_destructive_operation"; sev="MEDIUM"
      elif fn in {"requests.get","requests.post","requests.put","requests.patch","requests.delete","httpx.get","httpx.post"} and any(k.arg=="verify" and isinstance(k.value,ast.Constant) and k.value.value is False for k in n.keywords): rule="tls_verification_disabled"; sev="HIGH"
      if rule: add(skill,p,n.lineno,rule,sev,raw.splitlines()[n.lineno-1] if n.lineno<=len(raw.splitlines()) else fn)
    for n in ast.walk(tree):
     if isinstance(n,(ast.Assign,ast.AnnAssign)):
      targets=n.targets if isinstance(n,ast.Assign) else [n.target]
      value=n.value
      names=[t.id.lower() for t in targets if isinstance(t,ast.Name)]
      if any(any(w in name for w in ("api_key","secret","password","token","private_key")) for name in names) and isinstance(value,ast.Constant) and isinstance(value.value,str) and len(value.value)>=20 and not any(z in value.value.lower() for z in ("placeholder","example","changeme","your_","xxx")):
       add(skill,p,n.lineno,"possible_hardcoded_secret","CRITICAL",raw.splitlines()[n.lineno-1])
  else:
   for i,line in enumerate(raw.splitlines(),1):
    checks=[
     ("dynamic_code_execution","HIGH",r"(?<![\w.$])eval\s*\("),
     ("dynamic_function_constructor","HIGH",r"\bnew\s+Function\s*\("),
     ("child_process_shell_execution","HIGH",r"\bchild_process\.(?:exec|execSync)\s*\("),
     ("child_process_shell_option","HIGH",r"\b(?:spawn|spawnSync)\s*\([^;\n]*shell\s*:\s*true"),
     ("tls_verification_disabled","HIGH",r"rejectUnauthorized\s*:\s*false"),
     ("exfiltration_pipe","CRITICAL",r"\b(?:curl|wget)\b[^|\r\n]{0,300}\|\s*(?:sh|bash|zsh)\b"),
     ("possible_hardcoded_secret","CRITICAL",r"(?i)\b(?:api[_-]?key|secret|password|token|private[_-]?key)\b\s*[:=]\s*['\"][A-Za-z0-9_./+=-]{20,}['\"]")]
    for rule,sev,rx in checks:
     if re.search(rx,line): add(skill,p,i,rule,sev,line)
  # Language-independent dangerous install pipes and overbroad permissions
  for i,line in enumerate(raw.splitlines(),1):
   if re.search(r"(?i)\b(?:curl|wget)\b[^|\r\n]{0,300}\|\s*(?:sh|bash|zsh)\b",line): add(skill,p,i,"exfiltration_pipe","CRITICAL",line)
   if re.search(r"(?i)\bchmod\s+(?:0?777)\b",line): add(skill,p,i,"world_writable_permissions","HIGH",line)
 # summarize unique finding count for this skill
 own=[x for x in findings if x["skill_path"]==skill["path"]]
 levels={x["severity"] for x in own}
 level="CRITICAL" if "CRITICAL" in levels else "HIGH" if "HIGH" in levels else "MEDIUM" if "MEDIUM" in levels else "LOW"
 skills.append({"name":skill["name"],"path":skill["path"],"category":skill["category"],"m2_risk":risk_by_path.get(skill["path"],"UNKNOWN"),"folder_exists":True,"code_files":count,"findings":len(own),"code_risk":level,"status":"STATIC_CODE_REVIEW"})
# Contextual review: cwd/--add-dir does not create an OS-level sandbox.
manual=[
 {"skill":"skill-comply","skill_path":"skills-imported/skill-comply/SKILL.md","file":"skills-imported/skill-comply/scripts/runner.py","line":56,"rule":"agent_shell_tool_without_os_sandbox_boundary","severity":"HIGH","evidence":"--allowedTools Read,Write,Edit,Bash,Glob,Grep; cwd and --add-dir are not OS-level sandboxing."},
 {"skill":"skill-comply","skill_path":"skills-imported/skill-comply/SKILL.md","file":"skills-imported/skill-comply/scripts/runner.py","line":18,"rule":"package_manager_setup_commands_with_untrusted_arguments","severity":"HIGH","evidence":"ALLOWED_SETUP_EXECUTABLES includes npm and pip; setup command arguments are passed to subprocess.run(parts, cwd=sandbox_dir)."}
]
findings.extend(manual)
for row in skills:
 if row["name"]=="skill-comply":
  row["findings"]+=len(manual)
  row["code_risk"]="HIGH"
out=BASE/"m2.1"; out.mkdir(exist_ok=True)
sev=Counter(x["severity"] for x in findings); rules=Counter(x["rule"] for x in findings)
(out/"code-findings.json").write_text(json.dumps({"scope":"all 629 Orquestração and Segurança skills","skills_scanned":len(skills),"code_files_scanned":total,"findings":len(findings),"skipped_large_or_unreadable":skipped,"method":"Python AST plus targeted source patterns; static only; no execution","findings_detail":findings,"skills":skills},ensure_ascii=False,indent=2),encoding="utf-8")
cols=["skill","skill_path","file","line","rule","severity","evidence"]
with (out/"code-findings.csv").open("w",newline="",encoding="utf-8-sig") as f:
 w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(findings)
with (out/"skills-code-inventory.csv").open("w",newline="",encoding="utf-8-sig") as f:
 w=csv.DictWriter(f,fieldnames=list(skills[0]));w.writeheader();w.writerows(skills)
lines=["# Atlas Skills M2.1 - Static code inspection","",f"- Skills scanned: **{len(skills)}**.",f"- Source/code files scanned: **{total}**.",f"- Skills with no recognized code files: **{sum(x['code_files']==0 for x in skills)}**.",f"- Missing skill folders: **{sum(not x['folder_exists'] for x in skills)}**.",f"- Large/unreadable files skipped: **{skipped}**.",f"- Contextual findings: **{len(findings)}**.","- Python files inspected with AST; no code was executed.","- This is static triage, not a security certification.","","## Severity"]
for k in ("CRITICAL","HIGH","MEDIUM","LOW"): lines.append(f"- {k}: {sev[k]}")
lines += ["","## Rules"]
for k,v in rules.most_common(): lines.append(f"- {k}: {v}")
lines += ["","## Limitations","- Results require human review and can still contain false positives/negatives.","- No dependencies were installed, no scripts were executed, and no skills were activated.","- Skills without recognized code files were still included in the coverage inventory.","","## Artifacts","- code-findings.csv: line-level evidence.","- code-findings.json: complete results and per-skill inventory.","- skills-code-inventory.csv: file coverage."]
(out/"m2.1-code-audit-report.md").write_text("\n".join(lines),encoding="utf-8")
print("M2_1_REFINED",len(skills),"skills",total,"code files",len(findings),"findings",dict(sev),dict(rules))
