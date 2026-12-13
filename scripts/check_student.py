#!/usr/bin/env python3
"""Evening evaluator for Rosetta workshop student repositories.

Checks the four instructor gates for Day N (1, 2, or 3):
  1. Tag `day-N` exists.
  2. Tests pass at that tag.
  3. README.md has a `Day N` section (and `.gitignore` includes `.env`; Day 1 <= 200 lines).
  4. No leaked API keys in git history (`git log -p`).
"""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


SECRET_PATTERNS = [
    re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
    re.compile(r"GEMINI_API_KEY\s*=\s*['\"](?!your-|YOUR_|<|\$\{)[A-Za-z0-9_-]{12,}['\"]"),
]


def _run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def check_repo(target: str, day: int, ref_override: str | None = None) -> tuple[bool, list[str]]:
    report = []
    ok = True
    tag = ref_override or f"day-{day}"

    with tempfile.TemporaryDirectory() as tmp:
        clone_dir = Path(tmp) / "student_repo"
        res = _run(["git", "clone", "--no-hardlinks", target, str(clone_dir)])
        if res.returncode != 0:
            return False, [f"[FAIL] Could not clone {target}: {res.stderr.strip()}"]

        # 1. Tag / ref exists
        if ref_override:
            chk = _run(["git", "rev-parse", "--verify", tag], cwd=clone_dir)
        else:
            chk = _run(["git", "rev-parse", "--verify", f"refs/tags/{tag}"], cwd=clone_dir)
        if chk.returncode != 0:
            report.append(f"[FAIL] Tag '{tag}' does not exist.")
            return False, report
        report.append(f"[PASS] Tag '{tag}' exists ({chk.stdout.strip()[:8]}).")

        _run(["git", "checkout", "-q", tag], cwd=clone_dir)

        # 2. Tests pass
        pytest_bin = shutil.which("pytest")
        test_cmd = [pytest_bin, "-q"] if pytest_bin else [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"]
        t_res = _run(test_cmd, cwd=clone_dir)
        if t_res.returncode == 0:
            report.append("[PASS] Test suite passed.")
        else:
            ok = False
            tail = ((t_res.stdout or "") + "\n" + (t_res.stderr or "")).strip()[-500:]
            report.append(f"[FAIL] Tests failed:\n{tail}")

        # 3. README has Day N section + .gitignore has .env + Day 1 line budget
        readme = clone_dir / "README.md"
        if readme.exists() and re.search(rf"\bDay\s*{day}\b", readme.read_text(encoding="utf-8"), re.IGNORECASE):
            report.append(f"[PASS] README.md includes 'Day {day}' section.")
        else:
            ok = False
            report.append(f"[FAIL] README.md missing 'Day {day}' section.")

        gitignore = clone_dir / ".gitignore"
        if gitignore.exists() and ".env" in gitignore.read_text(encoding="utf-8"):
            report.append("[PASS] .gitignore includes .env.")
        else:
            ok = False
            report.append("[FAIL] .gitignore does not include .env.")

        if day == 1:
            py_files = list((clone_dir / "rosetta").rglob("*.py")) if (clone_dir / "rosetta").exists() else []
            pkg_lines = sum(len(p.read_text(encoding="utf-8").splitlines()) for p in py_files)
            if pkg_lines <= 200:
                report.append(f"[PASS] Day 1 rosetta/ line budget satisfied ({pkg_lines} <= 200 lines).")
            else:
                ok = False
                report.append(f"[FAIL] Day 1 rosetta/ exceeds 200 lines ({pkg_lines} lines).")

        # 4. No leaked API keys in git log -p
        log_res = _run(["git", "log", "--all", "-p"], cwd=clone_dir)
        leaks = []
        for line in (log_res.stdout or "").splitlines():
            if not line.startswith("+") or line.startswith("+++"):
                continue
            for pat in SECRET_PATTERNS:
                if pat.search(line):
                    leaks.append(line[:120])
        if not leaks:
            report.append("[PASS] No hardcoded API keys found in git history.")
        else:
            ok = False
            report.append(f"[FAIL] Potential leaked API key in git history: {leaks[0]}")

    return ok, report


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a student Rosetta repo for Day 1, 2, or 3.")
    parser.add_argument("repo", help="Local git repo path or remote GitHub URL.")
    parser.add_argument("--day", type=int, choices=[1, 2, 3], required=True, help="Workshop day to verify.")
    parser.add_argument("--ref", default=None, help="Optional branch/ref override instead of refs/tags/day-N.")
    args = parser.parse_args()

    passed, lines = check_repo(args.repo, args.day, ref_override=args.ref)
    print(f"=== Rosetta Day {args.day} Check: {args.repo} ===")
    for line in lines:
        print(" ", line)
    print("Result:", "PASSED" if passed else "FAILED")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
