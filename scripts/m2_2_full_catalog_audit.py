#!/usr/bin/env python3
"""Static, non-executing audit of every skill in the pinned Muse catalog."""
from __future__ import annotations
import argparse, ast, csv, json, re, sys
from collections import Counter
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "Muse/catalog/classification"
SOURCE = ROOT / "Muse/catalog/awesome-muse-skills"
INPUT = BASE / "skills-classified.json"
OUTPUT = BASE / "m2.2"
EXTS = {".py",".pyw",".js",".jsx",".ts",".tsx",".mjs",".cjs",".sh",".bash",".zsh",".ps1",".bat",".cmd",".go",".rs",".java",".kt",".kts",".php",".rb",".pl",".lua",".sql",".yaml",".yml",".json",".toml",".tf",".hcl",".c",".cc",".cpp",".h",".hpp",".cs",".swift",".scala",".html",".htm",".css",".scss",".xml",".gradle",".properties",".ini",".cfg"}
SPECIAL = {"dockerfile","makefile","justfile",".env",".env.example","requirements.txt","pyproject.toml","package.json"}
EXCLUDED = {".git","node_modules","vendor",".venv","venv","__pycache__","dist","build",".next",".pytest_cache",".mypy_cache"}
TEXT_RULES = [
 ("dynamic_code_execution","HIGH",re.compile(r"(?<![\w.$])eval\s*\(")),
 ("dynamic_function_constructor","HIGH",re.compile(r"\bnew\s+Function\s*\(")),
 ("child_process_shell_execution","HIGH",re.compile(r"\bchild_process\.(?:exec|execSync)\s*\(")),
 ("tls_verification_disabled","HIGH",re.compile(r"rejectUnauthorized\s*:\s*false")),
 ("exfiltration_pipe","CRITICAL",re.compile(r"(?i)\b(?:curl|wget)\b[^|\r\n]{0,300}\|\s*(?:sh|bash|zsh)\b")),
 ("world_writable_permissions","HIGH",re.compile(r"(?i)\bchmod\s+(?:0?777)\b")),
 ("powershell_dynamic_execution","HIGH",re.compile(r"(?i)\bInvoke-Expression\b|\bIEX\s*\(")),
 ("powershell_encoded_command","HIGH",re.compile(r"(?i)-(?:EncodedCommand|enc)\s+[A-Za-z0-9+/=]{24,}")),
 ("possible_hardcoded_secret","CRITICAL",re.compile(r"""(?i)\b(?:api[_-]?key|secret|password|token|private[_-]?key)\b\s*[:=]\s*['"][A-Za-z0-9_./+=-]{20,}['"]""")),
]

def dotted(n):
    if isinstance(n, ast.Name): return n.id
    if isinstance(n, ast.Attribute):
        p = dotted(n.value)
        return f"{p}.{n.attr}" if p else n.attr
    return ""

def analyze_python(source, filename="<memory>"):
    found=[]
    try:
        tree=ast.parse(source, filename=filename)
        compile(tree, filename, "exec")
    except (SyntaxError, ValueError, TypeError) as e:
        return found, {"line":getattr(e,"lineno",None),"column":getattr(e,"offset",None),"message":getattr(e,"msg",str(e))}
    lines=source.splitlines()
    def add(node, rule, severity):
        ln=getattr(node,"lineno",1)
        found.append({"line":ln,"rule":rule,"severity":severity,"evidence":lines[ln-1].strip()[:300] if 0<ln<=len(lines) else rule})
    for n in ast.walk(tree):
        if isinstance(n,ast.Call):
            fn=dotted(n.func)
            if fn in {"eval","exec","builtins.eval","builtins.exec"}: add(n,"dynamic_code_execution","HIGH")
            elif fn in {"os.system","os.popen"}: add(n,"os_shell_execution","HIGH")
            elif fn in {"subprocess.run","subprocess.call","subprocess.Popen","subprocess.check_output","subprocess.check_call"} and any(k.arg=="shell" and isinstance(k.value,ast.Constant) and k.value.value is True for k in n.keywords): add(n,"subprocess_shell_true","HIGH")
            elif fn in {"pickle.load","pickle.loads","marshal.loads"}: add(n,"unsafe_deserialization","HIGH")
            elif fn=="yaml.load" and not any(k.arg=="Loader" for k in n.keywords): add(n,"yaml_load_without_explicit_loader","HIGH")
            elif fn in {"shutil.rmtree","os.remove","os.unlink"}: add(n,"filesystem_destructive_operation","MEDIUM")
            elif fn in {"requests.get","requests.post","requests.put","requests.patch","requests.delete","httpx.get","httpx.post"} and any(k.arg=="verify" and isinstance(k.value,ast.Constant) and k.value.value is False for k in n.keywords): add(n,"tls_verification_disabled","HIGH")
        elif isinstance(n,(ast.Assign,ast.AnnAssign)):
            targets=n.targets if isinstance(n,ast.Assign) else [n.target]
            names=[t.id.lower() for t in targets if isinstance(t,ast.Name)]
            sensitive=any(any(w in name for w in ("api_key","secret","password","private_key","access_token","auth_token")) for name in names)
            if sensitive and isinstance(n.value,ast.Constant) and isinstance(n.value.value,str):
                value=n.value.value.strip()
                if len(value)>=20 and not any(x in value.lower() for x in ("placeholder","example","changeme","your_","xxx","test_","do-not-print-this")): add(n,"possible_hardcoded_secret","CRITICAL")
    return found,None

def analyze_text(source):
    found=[]
    for ln,line in enumerate(source.splitlines(),1):
        for rule,sev,rx in TEXT_RULES:
            if not rx.search(line):
                continue
            low=line.lower()
            if rule=="possible_hardcoded_secret" and any(x in low for x in ("changeme","do-not-print-this","color_token","date_token","re.compile","regex","pattern")):
                continue
            found.append({"line":ln,"rule":rule,"severity":sev,"evidence":line.strip()[:300]})
    return found

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--max-file-bytes",type=int,default=2_000_000)
    args=ap.parse_args()
    catalog=json.loads(INPUT.read_text(encoding="utf-8"))
    skills=catalog["skills"]; skill_dirs={Path(x["path"]).parent.as_posix() for x in skills}; findings=[]; syntax=[]; inventory=[]; seen=set(); skipped=[]; scanned=0
    for skill in skills:
        skill_dir=Path(skill["path"]).parent.as_posix()
        folder=SOURCE/skill_dir
        row={"name":skill["name"],"path":skill["path"],"category":skill.get("category","Unclassified"),"confidence":skill.get("classification_confidence","unknown"),"folder_exists":folder.is_dir(),"code_files":0,"syntax_errors":0,"findings":0,"status":"SCANNED"}
        if not folder.is_dir():
            row["status"]="MISSING_FOLDER"; inventory.append(row); continue
        own=[]; ownsyntax=[]; count=0
        for p in folder.rglob("*"):
            if not p.is_file() or any(x.lower() in EXCLUDED for x in p.parts): continue
            if p.suffix.lower() not in EXTS and p.name.lower() not in SPECIAL: continue
            rel=p.relative_to(SOURCE).as_posix()
            # Assign nested skill trees to their own manifest entry, not the parent skill.
            if any(sd.startswith(skill_dir + "/") and rel.startswith(sd + "/") for sd in skill_dirs):
                continue
            if rel in seen: continue
            seen.add(rel)
            try:
                if p.stat().st_size>args.max_file_bytes:
                    skipped.append({"file":rel,"reason":"over_size_limit"}); continue
                raw=p.read_text(encoding="utf-8")
            except (OSError,UnicodeError) as e:
                skipped.append({"file":rel,"reason":type(e).__name__}); continue
            count+=1; scanned+=1
            if p.suffix.lower() in {".py",".pyw"}:
                py,err=analyze_python(raw,str(p))
                if err: ownsyntax.append({"skill":skill["name"],"skill_path":skill["path"],"file":rel,**err})
                for f in py: own.append({"skill":skill["name"],"skill_path":skill["path"],"file":rel,**f})
            else:
                for f in analyze_text(raw): own.append({"skill":skill["name"],"skill_path":skill["path"],"file":rel,**f})
        row.update({"code_files":count,"syntax_errors":len(ownsyntax),"findings":len(own)})
        if ownsyntax: row["status"]="SYNTAX_ERROR"
        elif own: row["status"]="REVIEW_REQUIRED"
        elif count==0: row["status"]="NO_RECOGNIZED_CODE"
        inventory.append(row); findings.extend(own); syntax.extend(ownsyntax)
    OUTPUT.mkdir(parents=True,exist_ok=True)
    sev=Counter(x["severity"] for x in findings)
    summary={"audit":"M2.2 full catalog static code audit","upstream_repository":catalog.get("upstream_repository"),"upstream_commit":catalog.get("upstream_commit"),"catalog_skill_records":len(skills),"unique_code_files_scanned":scanned,"skills_with_code":sum(x["code_files"]>0 for x in inventory),"skills_without_recognized_code":sum(x["status"]=="NO_RECOGNIZED_CODE" for x in inventory),"missing_skill_folders":sum(x["status"]=="MISSING_FOLDER" for x in inventory),"skills_with_syntax_errors":sum(x["syntax_errors"]>0 for x in inventory),"syntax_error_count":len(syntax),"static_findings":len(findings),"severity_counts":dict(sev),"skipped_files":skipped,"method":"Python AST + compile-only syntax validation; targeted text rules for other code/config; no execution.","limitations":["Static indicators are not confirmed vulnerabilities; human contextual review is required.","Regex rules can produce false positives and false negatives.","No skill, script, installer, dependency, build, or network workflow was executed.","The upstream submodule is preserved at its pinned commit; remediation patches are maintained in Atlas."]}
    (OUTPUT/"m2.2-audit.json").write_text(json.dumps({"summary":summary,"syntax_errors":syntax,"findings":findings,"inventory":inventory},ensure_ascii=False,indent=2),encoding="utf-8")
    (OUTPUT/"m2.2-summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding="utf-8")
    exports=[("m2.2-findings.csv",findings,["skill","skill_path","file","line","rule","severity","evidence"]),("m2.2-syntax-errors.csv",syntax,["skill","skill_path","file","line","column","message"]),("m2.2-skills-inventory.csv",inventory,["name","path","category","confidence","folder_exists","code_files","syntax_errors","findings","status"])]
    for name,rows,fields in exports:
        with (OUTPUT/name).open("w",newline="",encoding="utf-8-sig") as f:
            w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    report=["# M2.2 — Full 3,500-skill static code audit","",f"- Audit date: {date.today().isoformat()}",f"- Pinned upstream commit: {catalog.get('upstream_commit')}",f"- Skill records inventoried: **{len(skills)}**",f"- Unique code/config files scanned: **{scanned}**",f"- Skills containing recognized code: **{summary['skills_with_code']}**",f"- Skills without recognized code: **{summary['skills_without_recognized_code']}**",f"- Missing skill folders: **{summary['missing_skill_folders']}**",f"- Skills with Python syntax errors: **{summary['skills_with_syntax_errors']}**",f"- Python syntax errors: **{len(syntax)}**",f"- Static indicators: **{len(findings)}**","","## Severity counts"]
    report += [f"- {k}: {sev[k]}" for k in ("CRITICAL","HIGH","MEDIUM","LOW")]
    report += ["","## Python syntax errors"] + [f"- {x['file']}:{x.get('line')} — {x['message']}" for x in syntax]
    report += ["","## Method and limitations","- Python is parsed with AST and compile-checked; nothing is executed.","- Other languages/configuration files use targeted static patterns.","- Static indicators are leads for review, not proof of exploitability.","- Skills without recognized code remain in the inventory.",f"- Files skipped for size or read/encoding errors: **{len(skipped)}**.","- No dependencies were installed; no skill was activated.","","## Artifacts","- m2.2-audit.json: complete result, findings, syntax issues and inventory.","- m2.2-summary.json: machine-readable summary.","- m2.2-findings.csv: line-level static indicators.","- m2.2-syntax-errors.csv: Python syntax errors.","- m2.2-skills-inventory.csv: coverage for every skill."]
    (OUTPUT/"m2.2-audit-report.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    return 0

if __name__=="__main__": sys.exit(main())
