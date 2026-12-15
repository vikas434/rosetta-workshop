#!/usr/bin/env python3
"""Manage Rosetta workshop day-by-day locks for tutorials, prompts, and solutions.

Examples:
  python3 scripts/manage_locks.py status
  python3 scripts/manage_locks.py build
  python3 scripts/manage_locks.py unlock day2 --tutorial --prompt
  python3 scripts/manage_locks.py unlock day1 --solution --sync-harness
  python3 scripts/manage_locks.py lock day1 --solution
"""

import argparse
import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
LOCKS_PATH = ROOT / "locks.json"
VAULT_DIR = ROOT / "_instructor_vault"
SNAPSHOT_PATH = VAULT_DIR / "solutions_snapshot.json"
PUBLIC_SITE_DIR = ROOT / "site"
INSTRUCTOR_PREVIEW_DIR = VAULT_DIR / "instructor_preview_site"
HARNESS_REPO = ROOT / "harness"

ALL_UNLOCKED = {
    "day1": {"tutorial": True, "show_prompt": True, "show_solution": True},
    "day2": {"tutorial": True, "show_prompt": True, "show_solution": True},
    "day3": {"tutorial": True, "show_prompt": True, "show_solution": True},
    "capstone": {"tutorial": True, "show_prompt": True},
}


def load_locks() -> dict:
    return json.loads(LOCKS_PATH.read_text(encoding="utf-8"))


def save_locks(locks: dict) -> None:
    LOCKS_PATH.write_text(json.dumps(locks, indent=2) + "\n", encoding="utf-8")


def _write_site(target_dir: Path, locks: dict, solutions: dict, instructor_edition: bool) -> None:
    sys.path.insert(0, str(VAULT_DIR))
    import pages_data  # local instructor vault module

    tut_dir = target_dir / "tutorials"
    tut_dir.mkdir(parents=True, exist_ok=True)
    src_figs = VAULT_DIR / "figures"
    dst_figs = tut_dir / "figures"
    if dst_figs.exists():
        shutil.rmtree(dst_figs)
    if src_figs.exists():
        dst_figs.mkdir(parents=True, exist_ok=True)
        for img in sorted(src_figs.glob("*")):
            if not img.is_file():
                continue
            prefix = img.name.split("-", 1)[0]
            if prefix in locks and not locks[prefix].get("tutorial", False):
                continue
            if img.name == "day1-solution-blueprint.jpg" and not locks["day1"].get("show_solution", False):
                continue
            if img.name == "day2-solution-blueprint.jpg" and not locks["day2"].get("show_solution", False):
                continue
            if img.name == "day3-solution-blueprint.jpg" and not locks["day3"].get("show_solution", False):
                continue
            shutil.copy2(img, dst_figs / img.name)
    (target_dir / "index.html").write_text(
        pages_data.render_landing_page(locks, solutions, instructor_edition=instructor_edition),
        encoding="utf-8",
    )
    (tut_dir / "index.html").write_text(
        pages_data.render_tutorials_hub(locks, solutions, instructor_edition=instructor_edition),
        encoding="utf-8",
    )
    (tut_dir / "day1.html").write_text(
        pages_data.render_day1(locks, solutions, instructor_edition=instructor_edition),
        encoding="utf-8",
    )
    (tut_dir / "day2.html").write_text(
        pages_data.render_day2(locks, solutions, instructor_edition=instructor_edition),
        encoding="utf-8",
    )
    (tut_dir / "day3.html").write_text(
        pages_data.render_day3(locks, solutions, instructor_edition=instructor_edition),
        encoding="utf-8",
    )
    (tut_dir / "capstone.html").write_text(
        pages_data.render_capstone(locks, instructor_edition=instructor_edition),
        encoding="utf-8",
    )


def build_sites() -> None:
    if not VAULT_DIR.exists() or not SNAPSHOT_PATH.exists():
        raise RuntimeError(f"Instructor vault missing at {VAULT_DIR}; run on instructor machine.")
    locks = load_locks()
    solutions = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
    _write_site(PUBLIC_SITE_DIR, locks, solutions, instructor_edition=False)
    _write_site(INSTRUCTOR_PREVIEW_DIR, copy.deepcopy(ALL_UNLOCKED), solutions, instructor_edition=True)
    print(f"Built public site      -> {PUBLIC_SITE_DIR}")
    print(f"Built instructor site  -> {INSTRUCTOR_PREVIEW_DIR}")


def print_status() -> None:
    locks = load_locks()
    print("Current Rosetta Lock Configuration (locks.json):")
    for key in ("day1", "day2", "day3", "capstone"):
        cfg = locks[key]
        parts = [f"tutorial={'OPEN' if cfg.get('tutorial') else 'LOCKED'}",
                 f"show_prompt={'OPEN' if cfg.get('show_prompt') else 'LOCKED'}"]
        if "show_solution" in cfg:
            parts.append(f"show_solution={'OPEN' if cfg.get('show_solution') else 'LOCKED'}")
        print(f"  {key:<9} : " + " | ".join(parts))


def sync_harness_tag(day_key: str) -> None:
    mapping = {"day1": ("_vault/day-1", "day-1"), "day2": ("_vault/day-2", "day-2"), "day3": ("_vault/day-3", "day-3")}
    if day_key not in mapping or not (HARNESS_REPO / ".git").exists():
        return
    branch, tag = mapping[day_key]
    subprocess.run(["git", "-C", str(HARNESS_REPO), "checkout", "main"], check=True)
    subprocess.run(["git", "-C", str(HARNESS_REPO), "merge", "--ff-only", branch], check=True)
    subprocess.run(["git", "-C", str(HARNESS_REPO), "tag", "-f", tag], check=True)
    print(f"Fast-forwarded harness main to {branch} and tagged {tag}.")


def mutate_locks(target: str, value: bool, tutorial: bool, prompt: bool, solution: bool, sync_harness: bool) -> None:
    locks = load_locks()
    targets = ["day1", "day2", "day3", "capstone"] if target == "all" else [target]
    # If no specific flag given, toggle tutorial + prompt (and solution only when locking, unless --solution explicitly set)
    any_flag = tutorial or prompt or solution
    for t in targets:
        if tutorial or not any_flag:
            locks[t]["tutorial"] = value
        if prompt or not any_flag:
            locks[t]["show_prompt"] = value
        if "show_solution" in locks[t] and (solution or (not any_flag and not value)):
            locks[t]["show_solution"] = value
            if value and sync_harness:
                sync_harness_tag(t)
    save_locks(locks)
    print_status()
    build_sites()


def main() -> int:
    parser = argparse.ArgumentParser(description="Lock/unlock Rosetta workshop tutorials, prompts, and solutions.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status", help="Show current lock status.")
    sub.add_parser("build", help="Rebuild public site/ and local instructor preview site.")

    for action in ("unlock", "lock"):
        p = sub.add_parser(action, help=f"{action.capitalize()} a day's tutorial, prompt, or solution.")
        p.add_argument("target", choices=["day1", "day2", "day3", "capstone", "all"])
        p.add_argument("--tutorial", action="store_true", help=f"{action.capitalize()} tutorial content.")
        p.add_argument("--prompt", action="store_true", help=f"{action.capitalize()} Show Prompt tab.")
        p.add_argument("--solution", action="store_true", help=f"{action.capitalize()} Show Solution tab.")
        if action == "unlock":
            p.add_argument("--sync-harness", action="store_true", help="Also fast-forward harness/ main and create git tag.")

    args = parser.parse_args()
    if args.cmd == "status":
        print_status()
    elif args.cmd == "build":
        build_sites()
    elif args.cmd in ("unlock", "lock"):
        mutate_locks(
            args.target,
            value=(args.cmd == "unlock"),
            tutorial=args.tutorial,
            prompt=args.prompt,
            solution=args.solution,
            sync_harness=getattr(args, "sync_harness", False),
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
