#!/usr/bin/env python3
"""Static TypeScript project diagnostics without shell command construction."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path


def run_cmd(argv: list[str]) -> str:
    """Run a trusted executable with an argv array; never invoke a shell."""
    if not argv or not all(isinstance(item, str) and item for item in argv):
        raise ValueError("argv must be a non-empty list of strings")
    try:
        result = subprocess.run(
            argv,
            shell=False,
            capture_output=True,
            text=True,
            check=False,
        )
        return result.stdout + result.stderr
    except OSError as exc:
        return str(exc)


def find_tsc_command() -> list[str] | None:
    """Prefer the repository-local TypeScript compiler; never download tooling."""
    node = shutil.which("node")
    local_tsc = Path("node_modules/typescript/bin/tsc")
    if node and local_tsc.is_file():
        return [node, str(local_tsc)]
    global_tsc = shutil.which("tsc")
    if global_tsc and Path(global_tsc).suffix.lower() not in {".cmd", ".bat"}:
        return [global_tsc]
    return None


def source_files() -> list[Path]:
    root = Path("src")
    if not root.is_dir():
        return []
    ignored = {"node_modules", ".git", "dist", "build", ".next"}
    return [
        path for path in root.rglob("*")
        if path.is_file()
        and path.suffix.lower() in {".ts", ".tsx"}
        and not any(part in ignored for part in path.parts)
    ]


def check_versions() -> None:
    print("\nVersions")
    print("-" * 40)
    node = shutil.which("node")
    print(f"  Node.js: {run_cmd([node, '-v']).strip() if node else 'Not found'}")
    tsc = find_tsc_command()
    print(f"  TypeScript: {run_cmd(tsc + ['--version']).strip() if tsc else 'Not found (no auto-install fallback)'}")


def check_tsconfig() -> None:
    print("\nTSConfig Analysis")
    print("-" * 40)
    path = Path("tsconfig.json")
    if not path.is_file():
        print("  tsconfig.json not found")
        return
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"  Unable to parse tsconfig.json: {exc}")
        return
    options = config.get("compilerOptions", {})
    for key in ("strict", "noUncheckedIndexedAccess", "noImplicitOverride", "skipLibCheck", "incremental"):
        print(f"  {key}: {options.get(key, 'not set')}")
    print(f"  module: {options.get('module', 'not set')}")
    print(f"  moduleResolution: {options.get('moduleResolution', 'not set')}")
    print(f"  target: {options.get('target', 'not set')}")


def check_tooling() -> None:
    print("\nTooling Detection")
    print("-" * 40)
    path = Path("package.json")
    if not path.is_file():
        print("  package.json not found")
        return
    try:
        package = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"  Unable to parse package.json: {exc}")
        return
    deps = {**package.get("dependencies", {}), **package.get("devDependencies", {})}
    for tool in ("typescript", "biome", "eslint", "prettier", "vitest", "jest", "turborepo", "nx"):
        if any(tool in name.lower() for name in deps):
            print(f"  {tool}: declared")


def check_monorepo() -> None:
    print("\nMonorepo Check")
    print("-" * 40)
    indicators = {
        "pnpm-workspace.yaml": "PNPM Workspace",
        "lerna.json": "Lerna",
        "nx.json": "Nx",
        "turbo.json": "Turborepo",
    }
    found = [label for filename, label in indicators.items() if Path(filename).is_file()]
    print("  " + (", ".join(found) if found else "No monorepo configuration detected"))


def check_any_usage() -> None:
    print("\nExplicit any Usage")
    print("-" * 40)
    matches = []
    pattern = re.compile(r":\s*any\b")
    for path in source_files():
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeError):
            continue
        for number, line in enumerate(lines, 1):
            if pattern.search(line):
                matches.append((path, number, line.strip()))
    print(f"  Found {len(matches)} occurrence(s) of ': any'")
    for path, number, line in matches[:5]:
        print(f"  {path}:{number}: {line}")


def check_type_assertions() -> None:
    print("\nType Assertions")
    print("-" * 40)
    pattern = re.compile(r"\bas\b")
    count = 0
    for path in source_files():
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeError):
            continue
        count += sum(1 for line in lines if pattern.search(line) and not line.lstrip().startswith("import "))
    print(f"  Found {count} possible type assertion(s); review context before changing code.")


def check_type_errors() -> None:
    print("\nType Check")
    print("-" * 40)
    compiler = find_tsc_command()
    if not compiler:
        print("  TypeScript compiler not found locally; skipped without downloading packages.")
        return
    result = run_cmd(compiler + ["--noEmit"])
    errors = result.count("error TS")
    print(f"  {errors} TypeScript error(s)")
    if errors:
        print("\n".join(result.splitlines()[:20]))


def check_performance() -> None:
    print("\nType Check Performance")
    print("-" * 40)
    compiler = find_tsc_command()
    if not compiler:
        print("  TypeScript compiler not found locally; skipped without downloading packages.")
        return
    result = run_cmd(compiler + ["--extendedDiagnostics", "--noEmit"])
    selected = [
        line for line in result.splitlines()
        if any(label in line for label in ("Check time:", "Files:", "Lines:", "Nodes:"))
    ]
    print("\n".join(selected) if selected else "  No diagnostics returned.")


def main() -> None:
    print("=" * 50)
    print("TypeScript Project Diagnostic Report")
    print("=" * 50)
    check_versions()
    check_tsconfig()
    check_tooling()
    check_monorepo()
    check_any_usage()
    check_type_assertions()
    check_type_errors()
    check_performance()
    print("\nDiagnostic Complete")


if __name__ == "__main__":
    main()
