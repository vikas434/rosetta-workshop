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

**Rosetta** is a complete coding-agent harness written in **~770 lines of pure standard-library Python (zero third-party packages)**. Modelled on the [Odysseus Workshop](https://odysseus-harness.vercel.app/tutorials/index.html) and fitted to an intensive **3-day cohort + live Java Capstone**, participants build Rosetta from an empty folder — one architectural layer per day — using **Antigravity** and `gemini-3.1-flash-lite`.

It is small enough to read every line in one sitting, and real enough to autonomously ship a feature and pass `mvn test` on a Spring Boot microservice on Day 3.

---

## How the 3 Layers Fit Together

```mermaid
flowchart LR
  subgraph L3["Day 3 · Durability & Orchestration"]
    CLI["client.py / __main__.py<br/>python -m rosetta"]
    HAR["harness.py<br/>Unified Harness"]
    SES["session.py<br/>.rosetta/sessions/*.jsonl"]
    SUB["subagent.py<br/>delegate() fresh context"]
    FLO["flow.py<br/>triage, fix, verify"]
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
  FLO --> SUB
```

---

## 3-Day Curriculum & Capstone Roadmap

Future days and reference code solutions are **progressively unlocked** by the instructor as the cohort completes each evening's tag check.

| Session | Layer & Theme | Files You Build | What Your Agent Learns to Do | Evening Tag |
| :--- | :--- | :--- | :--- | :--- |
| **Day 1** | **The Loop** *(`< 200` lines total)* | `provider.py`, `tools.py` (`read_file`), `loop.py`, `tests/test_loop.py` | Call `gemini-3.1-flash-lite` over REST, print Thought / Action / Observation, feed tool errors back as observations instead of crashing, stop at `max_turns`, and detect stuck duplicate calls. | `day-1` |
| **Day 2** | **Tools, Safety, Context, Memory & Skills** | `tools.py` (6 tools + `@tool`), `security.py`, `context.py`, `memory.py`, `skills.py` | Read/write/edit files, grep, and run shell commands safely inside a `workspace/` path jail with a shell deny list and `allow\|ask\|deny` modes; compact history past 60% of the window; load `ROSETTA.md` memory; lazily load `skills/*/SKILL.md`. | `day-2` |
| **Day 3** | **Durability & Orchestration** | `subagent.py`, `flow.py`, `session.py`, `harness.py`, `client.py`, `__main__.py` | Isolate noisy research with `delegate` subagents; run an issue as a small graph (triage, fix, verify) where code decides what runs next; persist every message to append-only `.rosetta/sessions/*.jsonl` and resume after `kill -9` (`SIGKILL`); compose everything into `Harness` and a headless `python -m rosetta -p ... --stats`. | `day-3` |
| **Capstone** | **Real Repo Challenge** | Run your own `python -m rosetta` | Clone [`vikas434/spring-java-microservice-demo`](https://github.com/vikas434/spring-java-microservice-demo) into `workspace/` and let Rosetta build coupon codes at checkout (brief: `CAPSTONE.md` in that repo), headless. Qualify when `mvn -Pcapstone test` passes; rank by fewest tokens, then fewest turns. | Scoreboard |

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
   git add . && git commit -m "Day 3: subagents, flow, sessions, harness, CLI" && git tag day-3 && git push origin main --tags
   ```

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

## Acknowledgements

Inspired by and modelled on the [Odysseus Workshop](https://github.com/VizuaraAI/Odysseus-Workshop) ([tutorials](https://odysseus-harness.vercel.app/tutorials/index.html)), adapted to a 3-day Python + Gemini 3.1 Flash-Lite + Spring Java Capstone format.
