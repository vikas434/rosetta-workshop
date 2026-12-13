# Rosetta — Build Your Own Coding-Agent Harness (3-Day Workshop)

Rosetta is a minimalist coding-agent harness in pure Python (zero third-party dependencies), built one layer a day across 3 days using **Antigravity** and `gemini-3.1-flash-lite`, modelled on the Odysseus workshop.

## Workshop Portal

Open `site/index.html` (or visit the deployed GitHub Pages / Vercel site) for interactive visual diagrams, checkpoints, and each day's **Show Prompt** and **Show Solution** tabs:

- **Day 1 — The Loop (`< 200` lines)**: `provider.py`, `tools.py` (`read_file`), `loop.py`, offline `tests/test_loop.py` (`tag: day-1`) — **Tutorial & Prompt Open | Solution Locked**
- **Day 2 — Agency, Safety & Context**: 6 tools + `@tool` decorator, `workspace/` path jail & shell deny policy (`allow|ask|deny`), 60% context compaction, `ROSETTA.md` memory, and lazy `SKILL.md` skills (`tag: day-2`) — **Locked**
- **Day 3 — Durability & Orchestration**: `.rosetta/sessions/` crash-proof JSONL logs, `delegate` subagents, `Harness` composition, and `python -m rosetta` CLI (`tag: day-3`) — **Locked**
- **Capstone**: Run your own `python -m rosetta` on `vikas434/spring-java-microservice-demo` until `mvn test` passes, and share `mvn test` pass/fail + total tokens + turns — **Locked**

## Daily Student Ritual

1. Open today's unlocked tutorial in `site/tutorials/` and click **Show Prompt**.
2. Paste the prompt into **Antigravity**, inspect every generated file, and run the offline tests (`python3 -m unittest discover -s tests -v`).
3. Make sure `.env` is in `.gitignore` and **never** commit an API key into any file (`export GEMINI_API_KEY="..."` in your shell).
4. Commit, tag (`day-1`, `day-2`, `day-3`), and push:
   ```bash
   git add . && git commit -m "Day 1: the loop" && git tag day-1 && git push origin main --tags
   ```

## Instructor Controls

- **Check a student's evening submission:**
  ```bash
  python3 scripts/check_student.py https://github.com/<student>/rosetta --day 1
  ```
- **Check or update day/prompt/solution locks (on instructor machine):**
  ```bash
  python3 scripts/manage_locks.py status
  python3 scripts/manage_locks.py unlock day2 --tutorial --prompt
  python3 scripts/manage_locks.py unlock day1 --solution
  ```
