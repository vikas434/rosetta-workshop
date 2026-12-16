# Rosetta — Build Your Own Coding-Agent Harness in 3 Days

[![Live Workshop Website](https://img.shields.io/badge/Live_Workshop_Portal-vikas434.github.io%2Frosetta--workshop-B85D19?style=for-the-badge)](https://vikas434.github.io/rosetta-workshop/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-1B6B63?style=for-the-badge)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-1B1A17?style=for-the-badge)](#why-rosetta)
[![Model](https://img.shields.io/badge/Model-gemini--3.1--flash--lite-7A2E5D?style=for-the-badge)](#prerequisites)

> **Live Interactive Workshop Website:** **https://vikas434.github.io/rosetta-workshop/**  
> *(Includes visual diagrams, an interactive loop simulator, concept checkpoints, and each day's **Show Prompt** & **Show Solution** tabs.)*

---

## What is Rosetta?

A bare language model cannot open a file, run a test suite, remember project conventions across sessions, or recover when a process crashes. **Everything that turns a stateless LLM into a working coding agent lives in the harness around it.**

**Rosetta** is a complete coding-agent harness written in **~770 lines of pure standard-library Python (zero third-party packages)**. Sharing the same core architectural layers as minimalist open coding agents like **pi** and **Hermes**, and fitted to an intensive **3-day cohort + live Java Capstone**, participants build Rosetta from an empty folder — one architectural layer per day — using **Antigravity** and `gemini-3.1-flash-lite`.

It is small enough to read every line in one sitting, and real enough to autonomously ship a feature and pass `mvn test` on a Spring Boot microservice on Day 3.

---

## How the 3 Layers Fit Together

```mermaid
flowchart LR
  subgraph L3["Day 3 · Durability & Orchestration"]
    CLI["cli.py / __main__.py<br/>python -m rosetta"]
    HAR["harness.py<br/>Unified Harness"]
    SES["session.py<br/>.rosetta/sessions/*.jsonl"]
    SUB["subagent.py<br/>delegate() fresh context"]
  end

  subgraph L2["Day 2 · Agency, Safety & Context"]
    SEC["security.py<br/>workspace/ jail · deny list · allow|ask|deny"]
    TLS["tools.py<br/>6 built-in tools + @tool"]
    CTX["context.py<br/>60% token budget compactor"]
    MEM["memory.py & skills.py<br/>ROSETTA.md + lazy SKILL.md"]
  end

  subgraph L1["Day 1 · The Core Loop (<200 lines)"]
    LP["loop.py<br/>Thought -> Action -> Observation"]
    PRV["provider.py<br/>gemini-3.1-flash-lite REST"]
  end

  CLI --> HAR
  HAR --> SES
  HAR --> LP
  HAR --> MEM
  LP --> CTX
  LP --> PRV
  LP --> SEC
  SEC --> TLS
  TLS --> SUB
```

---

## 3-Day Curriculum & Capstone Roadmap

Future days and reference code solutions are **progressively unlocked** by the instructor as the cohort completes each evening's tag check.

| Session | Layer & Theme | Files You Build | What Your Agent Learns to Do | Evening Tag |
| :--- | :--- | :--- | :--- | :--- |
| **Day 1** | **The Loop** *(`< 200` lines total)* | `provider.py`, `tools.py` (`read_file`), `loop.py`, `tests/test_loop.py` | Call `gemini-3.1-flash-lite` over REST, print Thought / Action / Observation, feed tool errors back as observations instead of crashing, stop at `max_turns`, and detect stuck duplicate calls. | `day-1` |
| **Day 2** | **Tools, Safety, Context, Memory & Skills** | `tools.py` (6 tools + `@tool`), `security.py`, `context.py`, `memory.py`, `skills.py` | Read/write/edit files, grep, and run shell commands safely inside a `workspace/` path jail with a shell deny list and `allow\|ask\|deny` modes; compact history past 60% of the window; load `ROSETTA.md` memory; lazily load `skills/*/SKILL.md`. | `day-2` |
| **Day 3** | **Durability & Orchestration** | `session.py`, `subagent.py`, `harness.py`, `cli.py`, `__main__.py` | Persist every turn to append-only `.rosetta/sessions/*.jsonl` and survive `kill -9` (`SIGKILL`) mid-task; isolate noisy research with `delegate` subagents; compose everything into `Harness` and `python -m rosetta`. | `day-3` |
| **Capstone** | **Real Repo Challenge** | Run your own `python -m rosetta` | Clone [`vikas434/spring-java-microservice-demo`](https://github.com/vikas434/spring-java-microservice-demo) into `workspace/`, build the instructor's live feature until `mvn test` passes, and report **`mvn test` pass/fail + total tokens + turns**. | Scoreboard |

---

## Participant Quickstart (How to Build Along)

You will build Rosetta in **your own GitHub repository** (not by forking solutions), one layer each day.

### 1. Prerequisites

- **Python 3.10+** (no `pip install` needed — Rosetta uses only the Python standard library)
- **Git** & a public **GitHub** repository (e.g. `https://github.com/<your-username>/rosetta`)
- **Antigravity** installed
- A **Gemini API Key** exported in your shell environment:
  ```bash
  export GEMINI_API_KEY="your-gemini-key-here"
  ```
  > **Security Rule #1:** Never paste your API key into any Python file, test, or committed `.env` file. Always put `.env` inside `.gitignore` before your first commit.

### 2. Daily Workflow

1. **Learn the Layer:** Open the [Live Workshop Website](https://vikas434.github.io/rosetta-workshop/), step through today's architecture diagrams, loop simulator, and quick checkpoints.
2. **Copy Today's Prompt:** Scroll to the bottom of today's tutorial, click **Show Prompt**, and paste it into **Antigravity** inside your `rosetta` workspace.
3. **Read & Verify Offline:** Inspect every generated module so you can explain how each guard works, then run your offline fake-provider test suite (zero network calls):
   ```bash
   python3 -m unittest discover -s tests -v
   ```
4. **Commit, Tag & Push Before Evening Check:**
   ```bash
   # End of Day 1
   git add . && git commit -m "Day 1: the loop" && git tag day-1 && git push origin main --tags

   # End of Day 2
   git add . && git commit -m "Day 2: tools, safety, context, memory, skills" && git tag day-2 && git push origin main --tags

   # End of Day 3
   git add . && git commit -m "Day 3: sessions, subagents, CLI" && git tag day-3 && git push origin main --tags
   ```

---

## Step-by-Step Capstone Walkthrough (Run Your Own Rosetta Harness!)

Once your Day 3 `python3 -m rosetta` CLI passes all unit tests, run it autonomously on [`vikas434/spring-java-microservice-demo`](https://github.com/vikas434/spring-java-microservice-demo) to build the **Coupon Codes at Checkout (`SAVE10` / `FLAT20`)** feature defined in `CAPSTONE.md`:

```bash
# 1. Inside your rosetta/ repo, export your Gemini API key & verify Day 3 tests
export GEMINI_API_KEY="your-gemini-key-here"
python3 -m unittest discover -s tests -v

# 2. Clone the Spring Boot microservices repo into Rosetta's workspace/ jail & warm Maven once
rm -rf workspace
git clone https://github.com/vikas434/spring-java-microservice-demo workspace
(cd workspace && mvn -B -Pcapstone test || true)   # 5 pass, 6 coupon acceptance tests fail at baseline

# 3. (Recommended) Copy starter ROSETTA.md and skills/spring-capstone/SKILL.md from:
#    https://vikas434.github.io/rosetta-workshop/tutorials/capstone.html#memory-skill

# 4. Run Rosetta headless until mvn -B -Pcapstone test passes (6/6 acceptance tests)
python3 -m rosetta "$(cat capstone_prompt.txt)" --mode allow --max-turns 35 | tee run.log

# 5. If paused by max-turns or a free-tier HTTP 429, resume from Day 3's JSONL black box
python3 -m rosetta --resume latest --mode allow --max-turns 20 | tee -a run.log

# 6. Score your run and share the SCORE line!
(cd workspace && python3 scripts/capstone_score.py --name YOUR_NAME --stats ../run.log --offline)
```

> **4 Harness Pre-Flight Checks (Tested Live!):**
> 1. Set your default `window_tokens=128000` (not a tiny 8k test value — 60% of 8k wipes out Java files mid-run and causes amnesia!).
> 2. Set `run_shell` timeout to `180` seconds and truncate giant Maven logs (~12k chars).
> 3. Add exponential backoff retry on HTTP `429 / 500 / 502 / 503` in `provider.py` for Gemini free-tier rate limits.
> 4. Print a JSON stats line at the end of `cli.py` (`{"turns": 27, "input_tokens": 380977, "output_tokens": 3962}`) so `capstone_score.py --stats ../run.log` parses it automatically!
>
> **Verified Reference Benchmark (`gemini-3.1-flash-lite`):**  
> `SCORE | rosetta-ref | qualified yes | tests 11/11 | acceptance 6/6 | tokens 384,939 | turns 27` (1m 38s) — can you beat it with tighter context engineering?

---

## Evening Verification Checklist (Self-Check Before Pushing!)

Every evening, each participant repository is verified against four gates:

1. **Tag exists:** `day-1`, `day-2`, or `day-3` is pushed to GitHub (`git push origin main --tags`).
2. **Tests pass offline:** All unit tests run with a fake provider (no network) and pass cleanly.
3. **Documentation & scope:** `README.md` explains how to run Rosetta and includes a `Day 1` / `Day 2` / `Day 3` section (and Day 1 stays under 200 lines).
4. **Zero API keys in git history:** `.gitignore` includes `.env`, and `git log -p` contains zero hardcoded keys.

You can run the exact same automated checker the instructor uses against your own repo locally or by URL:

```bash
python3 scripts/check_student.py https://github.com/<your-username>/rosetta --day 1
```

---

## Repository Structure (This Portal Repo)

```text
rosetta-workshop/
├── site/                      # Static workshop website deployed to GitHub Pages
│   ├── index.html             # Landing page & 3-day anatomy overview
│   └── tutorials/             # Day 1, Day 2, Day 3 & Capstone interactive pages
├── scripts/
│   ├── check_student.py       # Automated 4-gate evening evaluator for student repos
│   └── manage_locks.py        # Instructor CLI to lock/unlock tutorials, prompts & solutions
├── locks.json                 # Current public lock state for tutorials, prompts & solutions
└── .github/workflows/pages.yml
```

### Instructor Lock Controls

Tutorials, **Show Prompt** tabs, and **Show Solution** tabs are controlled via `locks.json` and rebuilt with `scripts/manage_locks.py`:

```bash
# View what is currently open vs. locked
python3 scripts/manage_locks.py status

# Unlock Day 2 tutorial + Show Prompt (while keeping Day 2 solution locked)
python3 scripts/manage_locks.py unlock day2 --tutorial --prompt

# Unlock Day 1 reference solution after evening tag check
python3 scripts/manage_locks.py unlock day1 --solution
```

---

## Further Reading & Real-World Harnesses

Once you finish building Rosetta's 770 lines, the exact same loop, tool, compaction, memory, skill, and session patterns make larger open-source coding agents like **pi** and **Hermes** immediately readable.
