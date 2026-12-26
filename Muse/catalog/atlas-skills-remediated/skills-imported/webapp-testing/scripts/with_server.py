#!/usr/bin/env python3
"""Start servers from explicit argv arrays, wait for readiness, run a test, clean up.

Example:
  python scripts/with_server.py --server '["python","server.py"]' --cwd backend --port 3000 -- python test.py
  python scripts/with_server.py --server '["node","node_modules/vite/bin/vite.js","--host","127.0.0.1"]' --cwd frontend --port 5173 -- python test.py

This helper avoids shell parsing; it is not an OS sandbox. Only run trusted commands.
"""
from __future__ import annotations
import argparse, json, socket, subprocess, sys, time
from pathlib import Path

FORBIDDEN_EXECUTABLES = {"sh", "bash", "zsh", "fish", "cmd", "powershell", "pwsh"}

def is_server_ready(port: int, timeout: int = 30) -> bool:
    start = time.monotonic()
    while time.monotonic() - start < timeout:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=1):
                return True
        except OSError:
            time.sleep(0.5)
    return False

def parse_argv(raw: str) -> list[str]:
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise argparse.ArgumentTypeError("server must be a JSON array of arguments") from exc
    if not isinstance(value, list) or not value or not all(isinstance(x, str) and x for x in value):
        raise argparse.ArgumentTypeError("server must be a non-empty JSON array of strings")
    executable = Path(value[0]).name.lower()
    if executable in FORBIDDEN_EXECUTABLES or executable.endswith((".bat", ".cmd")):
        raise argparse.ArgumentTypeError("shells and batch files are not accepted as server executables")
    return value

def main() -> int:
    parser = argparse.ArgumentParser(description="Run a command after explicitly configured servers are ready")
    parser.add_argument("--server", action="append", dest="servers", type=parse_argv, required=True,
                        help='JSON argv array; repeat for each server, e.g. \'["python","server.py"]\'')
    parser.add_argument("--cwd", action="append", default=[],
                        help="Working directory for each server; repeat in the same order")
    parser.add_argument("--port", action="append", dest="ports", type=int, required=True,
                        help="Port for each server; repeat in the same order")
    parser.add_argument("--timeout", type=int, default=30, help="Readiness timeout in seconds")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="Test command after --")
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("a test command is required after --")
    test_executable = Path(command[0]).name.lower()
    if test_executable in FORBIDDEN_EXECUTABLES or test_executable.endswith((".bat", ".cmd")):
        parser.error("shells and batch files are not accepted as test executables")
    if len(args.servers) != len(args.ports):
        parser.error("the number of --server and --port arguments must match")
    if args.cwd and len(args.cwd) != len(args.servers):
        parser.error("provide either zero --cwd values or one for each --server")
    if not 1 <= args.timeout <= 300:
        parser.error("--timeout must be between 1 and 300 seconds")
    if any(not 1 <= port <= 65535 for port in args.ports):
        parser.error("ports must be between 1 and 65535")
    base = Path.cwd().resolve()
    working_dirs = args.cwd or ["."] * len(args.servers)
    processes: list[subprocess.Popen] = []
    try:
        for index, (argv, cwd, port) in enumerate(zip(args.servers, working_dirs, args.ports), 1):
            raw_cwd = Path(cwd)
            if raw_cwd.is_absolute() or ".." in raw_cwd.parts:
                raise ValueError("server --cwd must stay inside the invocation workspace")
            workdir = (base / raw_cwd).resolve()
            workdir.relative_to(base)
            if not workdir.is_dir():
                raise ValueError(f"server working directory does not exist: {workdir}")
            print(f"Starting server {index}/{len(args.servers)}: {argv[0]}")
            process = subprocess.Popen(argv, shell=False, cwd=workdir, stdin=subprocess.DEVNULL,
                                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            processes.append(process)
            if not is_server_ready(port, timeout=args.timeout):
                raise RuntimeError(f"server failed to start on port {port} within {args.timeout}s")
            print(f"Server ready on port {port}")
        result = subprocess.run(command, shell=False, check=False)
        return result.returncode
    finally:
        for process in reversed(processes):
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)

if __name__ == "__main__":
    raise SystemExit(main())
