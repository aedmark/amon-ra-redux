#!/usr/bin/env python3
"""
tools/compile.py - Recompile an SCI script using SCI Companion under Wine
and report the uppercase loose patch overrides written to LB2/ (D-048).
"""

import sys
import os
import re
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME_DIR = ROOT / "LB2"
SRC_DIR = GAME_DIR / "src"
TOOLS_DIR = ROOT / "tools"

SCRIPT_MAP = {
    "0": "Main",
    "main": "Main",
    "13": "aboutCode",
    "aboutcode": "aboutCode",
    "15": "invCode",
    "lbiconitem": "invCode",
    "17": "eRS",
    "lbroom": "eRS",
    "20": "inNotebook",
    "notebookitem": "inNotebook",
    "250": "rm250",
    "trash": "rm250",
    "530": "rm530",
    "screwinbulb": "rm530",
    "562": "theIntercom",
    "button": "theIntercom",
    "650": "rm650",
    "myfeature": "rm650",
    "937": "IconBar",
    "iconi": "IconBar",
}


def find_script_by_number(target_num):
    for path in sorted(SRC_DIR.glob("*.sc")):
        with path.open("r", errors="ignore") as f:
            for line in f:
                m = re.match(r"^\s*\(script#\s+(\d+)\)", line)
                if m:
                    if int(m.group(1)) == target_num:
                        return path.stem
                    break
    return None


def get_script_number(name):
    # Try finding in LB2/src/<name>.sc (case-insensitive stem match)
    src_path = SRC_DIR / f"{name}.sc"
    if not src_path.exists():
        matches = [p for p in SRC_DIR.glob("*.sc") if p.stem.lower() == name.lower()]
        if matches:
            src_path = matches[0]
    if src_path.exists():
        with src_path.open("r", errors="ignore") as f:
            for line in f:
                m = re.match(r"^\s*\(script#\s+(\d+)\)", line)
                if m:
                    return int(m.group(1))
    # If name is like rm500
    m = re.match(r"^rm(\d+)$", name, re.IGNORECASE)
    if m:
        return int(m.group(1))
    return None


def uppercase_name(path):
    """Rename a patch SCI Companion created under a lowercase name to its uppercase name (D-048)."""
    path = Path(path)
    folder, name = path.parent, path.name
    stored = next((f for f in os.listdir(folder) if f.lower() == name.lower()), None)
    if stored and stored != name:
        # Two steps, since a case-only rename can be a no-op on a case-insensitive filesystem.
        temp = folder / (name + ".casetmp")
        os.rename(folder / stored, temp)
        os.rename(temp, path)
        print(f"[*] Renamed {stored} to {name}")


def compile_script(target):
    cleaned = target[:-3] if target.lower().endswith(".sc") else target
    name = SCRIPT_MAP.get(cleaned.lower(), cleaned)
    if name.isdigit():
        resolved = find_script_by_number(int(name))
        if resolved:
            name = resolved

    script_num = get_script_number(name)
    if script_num is None:
        print(f"[-] Could not resolve script number for '{target}' in {SRC_DIR}")
        return False
    print(f"[*] Compiling script '{name}' (script number {script_num})...")

    # Patches are tracked uppercase (D-048). On a case-insensitive workspace SCI Companion
    # rewrites an existing patch in place under its name; a new one it writes lowercase.
    outputs = [GAME_DIR / f"{script_num}.SCR", GAME_DIR / f"{script_num}.HEP"]
    before = {p: p.stat().st_mtime if p.exists() else None for p in outputs}

    # Ensure compile_any.exe exists and is up to date with compile_any.c.
    exe_path = TOOLS_DIR / "compile_any.exe"
    src_c = TOOLS_DIR / "compile_any.c"
    if src_c.exists() and (not exe_path.exists() or src_c.stat().st_mtime > exe_path.stat().st_mtime):
        subprocess.run(["i686-w64-mingw32-gcc", "-Wall", "-o", str(exe_path), str(src_c)], check=True)

    # Leave a window the maintainer already had open; close the one we open.
    was_open = subprocess.run(["wine", str(exe_path), "--is-open", name],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0

    # Call compile_any.exe
    cmd = ["wine", str(exe_path), name]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.stdout:
        print(res.stdout, end="" if res.stdout.endswith("\n") else "\n")
    if res.returncode != 0:
        err = res.stderr.strip()[-500:]
        if err:
            print(f"[-] Compilation trigger failed (exit {res.returncode}): {err}")
        else:
            print(f"[-] Compilation trigger failed (exit {res.returncode}).")
        return False

    # SCI Companion can finish writing the patches after compile_any returns.
    deadline = time.time() + 30
    while time.time() < deadline and any(
            not p.exists() or p.stat().st_mtime == before[p] for p in outputs):
        time.sleep(0.5)
    time.sleep(1)

    for path in outputs:
        uppercase_name(path)

    ok = True
    for path in outputs:
        rel = path.relative_to(ROOT)
        if not path.exists():
            print(f"[-] Missing output {rel}")
            ok = False
        elif before[path] is not None and path.stat().st_mtime == before[path]:
            print(f"[-] {rel} was not rewritten")
            ok = False
        else:
            print(f"[+] {rel} ({path.stat().st_size} bytes)")

    if ok and not was_open:
        subprocess.run(["wine", str(exe_path), "--close", name],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    print(f"[{'+' if ok else '-'}] Compilation of {name} {'completed' if ok else 'FAILED'}.")
    return ok

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 tools/compile.py <script_name_or_number>")
        sys.exit(1)
    success = compile_script(sys.argv[1])
    sys.exit(0 if success else 1)
