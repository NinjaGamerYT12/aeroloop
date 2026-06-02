# 🌪️ AeroLoop

**The local-first, zero-dependency AI agent framework that writes its entire memory to Markdown files — so you can debug your agent by opening a folder.**

<p align="left">
  <img src="https://img.shields.io/github/stars/yourname/aeroloop?style=for-the-badge&logo=github&color=FFD700" alt="GitHub Stars"/>
  <img src="https://img.shields.io/badge/license-MIT-blue?style=for-the-badge" alt="License"/>
  <img src="https://img.shields.io/badge/python-3.9%2B-brightgreen?style=for-the-badge&logo=python&logoColor=white" alt="Python Version"/>
  <img src="https://img.shields.io/badge/dependencies-zero-ff69b4?style=for-the-badge" alt="Zero Dependencies"/>
</p>

---

## 👀 See It In Action

> **Live demo:** Every step the agent takes materialises as a new Markdown file on disk — in real time.

<!-- Replace with your terminal demo GIF -->
![AeroLoop terminal demo](./assets/demo.gif)

```python
from aeroloop import AeroLoop

# That's it. Seriously.
agent = AeroLoop(base_workspace_dir="my-agent-runs")
agent.run("Research the best 2026 open-source AI trends and write a report.")
```

Run it. Open `my-agent-runs/run_001/` in VS Code. Watch the files appear.  
**That's your agent's entire mind, laid bare, in plain text.**

---

## 🤔 Why Does This Exist?

Building AI agents in 2026 shouldn't require a PhD in distributed systems.

Yet here we are. You want to run a simple multi-step agent and suddenly you're wiring up:

- 🔴 A **vector database** just to store two sentences of agent memory
- 🔴 A **cloud graph engine** to track state transitions that could fit in a notepad
- 🔴 A **$300/month SaaS dashboard** just to see what your agent is *thinking*
- 🔴 A **10-service Docker Compose** before you've even written a single prompt

**AeroLoop says: no.**

Your file system is already a deterministic state machine. Markdown is already a perfect human-readable format. A folder of sequentially numbered files is already a perfect execution log.

We just made it official.

### ⚡ AeroLoop vs. The Old Way

| Metric | 🏗️ Traditional Cloud Frameworks | 🌪️ AeroLoop |
|---|---|---|
| **State Storage** | Remote vector DB, graph DB, or managed blob store | Local `.md` files in a folder on your machine |
| **Debugging Method** | Log into a dashboard, decode JSON traces, pray | Open a folder in VS Code and read plain English |
| **Setup Time** | 30–60 minutes (infra, API keys, Docker) | `pip install aeroloop` — done in 10 seconds |
| **Privacy** | Your agent's thoughts leave your machine | Air-gapped by design. Nothing ever hits the cloud |
| **Dependencies** | 20–80 packages | **Zero.** Pure Python standard library |
| **Cost** | $50–$500/month for orchestration infra | $0.00. Always. |

---

## 🧠 How It Works: The File-System State Machine

AeroLoop treats your **local file system as a fully deterministic state machine**.

Every action the agent takes — a thought, a tool call, an observation — is immediately written to a sequentially numbered Markdown file with YAML frontmatter. The folder *is* the execution graph. The files *are* the memory. There is no hidden state.

### Live Session Example

```
📂 my-agent-runs/
└── 📂 run_001/
    ├── 📝 001_initial_goal.md        [SUCCESS]
    ├── 📝 002_tool_search_web.md     [SUCCESS]
    ├── 📝 003_data_validation.md     [SUCCESS]
    └── 📝 004_final_response.md      [RUNNING]
```

Every file contains **strict YAML frontmatter** at the top, so it's machine-readable *and* human-readable simultaneously:

```yaml
---
step: 2
title: "tool_search_web"
status: "success"
timestamp: "2026-06-02T02:23:31.401774+00:00"
tool: "web_scraper"
---

# Web Search Results

| Trend              | Description                                        | Impact  |
|--------------------|----------------------------------------------------|---------|
| Local-First Agents | Running LLMs on user hardware, zero cloud required | High    |
| Markdown State     | Using text files for agent memory & orchestration  | Massive |
| Small LMs          | 7B models outperforming older 70B models           | High    |
```

Want to know what your agent did at step 3? Open `003_data_validation.md`.  
Want to replay from a specific point? Delete the files after step 2 and re-run.  
Want to hand the logs to a colleague? Zip the folder. Done.

---

## ✨ Features

- **⚡ Zero Dependencies** — Built entirely on the Python standard library (`os`, `pathlib`, `datetime`, `time`). Install Python, clone the repo, and you're running. No pip hell, no dependency conflicts, no surprises.

- **🔍 Absolute Transparency** — Every thought, every tool call, every intermediate result is a readable file on disk. If your agent goes wrong, you'll know exactly which step caused it — in plain English.

- **🏠 Local-First by Design** — Your data never leaves your machine. No telemetry, no cloud sync, no "we may use your data to improve our services." AeroLoop is air-gapped from the moment it starts.

- **📁 Human-Readable Logs** — YAML frontmatter + Markdown body means your logs are simultaneously structured data *and* readable prose. Open them in VS Code, Obsidian, Notion, or a text editor from 1995 — they all work.

- **🔢 Deterministic Session Isolation** — Each run creates a fresh, auto-incrementing session folder (`run_001`, `run_002`…). No run ever pollutes another. Perfect for reproducible testing and benchmarking.

- **🌲 Live Terminal Dashboard** — A gorgeous, real-time ASCII tree renders in your terminal as files appear on disk, showing you exactly what your agent is doing at any moment without needing a browser tab.

- **🔌 Pluggable Agent Loop** — The simulation engine is a clean drop-in replacement layer. Swap it for a real LLM call (OpenAI, Gemini, Anthropic, Ollama) with a single method override — no framework rewiring required.

- **📋 Replay & Audit Ready** — Because every run is a plain folder with timestamped files, compliance teams, security auditors, and curious teammates can inspect every decision your agent ever made.

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repo (pip package coming soon!)
git clone https://github.com/yourname/aeroloop.git
cd aeroloop

# No pip install needed — zero dependencies means zero setup.
python3 aeroloop_core.py
```

Or drop `aeroloop_core.py` directly into your project and import it:

```python
from aeroloop_core import AeroLoop
```

### Your First Agent Run

```python
from aeroloop_core import AeroLoop

# 1. Point it at a local folder
agent = AeroLoop(base_workspace_dir="./my_agent_workspace")

# 2. Give it a task
agent.run("Research the top open-source AI trends of 2026 and produce a summary report.")

# 3. Open ./my_agent_workspace/run_001/ in VS Code
# Your agent's entire execution is right there, in plain Markdown.
```

### Run via CLI

```bash
python3 aeroloop_core.py
```

Watch the live terminal dashboard light up in real time:

```
📂 run_001/
├── 📝 001_initial_goal.md        [SUCCESS]
├── 📝 002_tool_search_web.md     [SUCCESS]
├── 📝 003_data_validation.md     [SUCCESS]
└── 📝 004_final_response.md      [RUNNING]

✓ AeroLoop task execution completed successfully.
```

---

## 🗺️ Roadmap

- [ ] `argparse` CLI interface (`aeroloop --task "..."`)
- [ ] Real LLM provider adapter (Gemini, Claude, Ollama)
- [ ] Live HTTP tool executor (real web scraping via `urllib`)
- [ ] `pip install aeroloop` PyPI release
- [ ] VS Code extension for live session monitoring
- [ ] Async parallel step execution

---

## 🤝 Contributing

AeroLoop is early-stage and contributions are extremely welcome. The codebase is intentionally minimal — if you can read Python, you can contribute.

1. Fork the repo
2. Create a feature branch (`git checkout -b feat/real-llm-adapter`)
3. Submit a PR with a clear description

Please keep the **zero external dependencies** rule sacred. It's the whole point.

---

## 📄 License

MIT — do whatever you want with it. Attribution appreciated. Stars deeply appreciated. 🌟

---

<p align="center">
  <strong>Built for developers who believe the best tool is the one you can actually understand.</strong><br/>
  <em>If you can open a folder, you can debug an AI agent.</em>
</p>
