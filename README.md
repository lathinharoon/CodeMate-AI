# 🧠 CodeMate AI — Agentic Developer Assistant

### *LLM-powered tool that reviews code, writes docs, and generates tests — in seconds.*

---

## 🚀 Overview

**CodeMate AI** is an **agentic developer assistant** built to enhance **developer experience (DevEx)** through automation.
It uses **LLMs**, **LangChain**, and **FastAPI** to analyze source code, provide intelligent feedback, generate documentation, and create unit tests — all through a single unified interface.

Inspired by real-world developer challenges and Wave’s mission to improve engineering productivity at scale, CodeMate AI demonstrates how **AI agents** can collaborate to streamline the software development lifecycle.

---

## 🎯 Why This Project

As an AI and full-stack engineer, I’ve seen how repetitive developer tasks — like writing tests, updating docs, or reviewing code — slow teams down.
This project explores how **multi-agent LLM systems** can automate these tasks to create **a fairer, faster, and more transparent developer workflow**.

---

## 🧩 Features

* 🤖 **Code Review Agent** — Identifies potential bugs, style issues, and optimization opportunities.
* 📝 **Documentation Agent** — Converts code comments and signatures into structured docstrings or Markdown docs.
* 🧪 **Test Generator Agent** — Auto-generates unit tests (pytest format) for given functions or classes.
* 🧭 **Coordinator Agent** — Routes code between agents and merges results intelligently.
* 💾 **SQLite or Supabase Logging** — Keeps a record of inputs, outputs, and feedback cycles.
* 🌐 **FastAPI Backend** — RESTful API endpoints for easy integration with editors or CI tools.
* 💬 **Optional Streamlit Interface** — Upload code, view AI responses, and export docs/tests interactively.

---

## ⚙️ Tech Stack

| Area                    | Tools                               |
| ----------------------- | ----------------------------------- |
| **Language**            | Python 3.11                       |
| **AI/ML**               | MIstralAI API, LangChain |
| **Backend**             | FastAPI                             |
| **Storage**             | SQLite / Supabase                   |
| **Infra**               | Docker, Vercel / GCP                |
| **Frontend (optional)** | Streamlit or Next.js                |
| **Dev Tools**           | Git, Postman, VSCode                |

---

## 🏗️ Architecture

```
.
├── backend/
│   ├── main.py               # FastAPI entry point
│   ├── routes/
│   │   └── v1.py              # Endpoint for code review, documentation, test gen
│   ├── agents/
│   │   ├── reviewer.py       # Code Reviewer Agent
│   │   ├── documenter.py     # Documentation Agent
│   │   ├── tester.py         # Test Generator Agent
│   │   └── coordinator.py    # Orchestrator
│   ├── utils/
│   │   └── parser.py         # Code parsing utilities
│   └── db/
│       └── models.py         # Logging schema
├── requirements.txt
├── README.md
└── run.sh
```

Each agent is an independent module with its own reasoning prompt, decision logic, and output formatter.
The **Coordinator Agent** manages dependencies between them, ensuring consistent outputs.

---

## 🔌 API Endpoints

| Method | Endpoint    | Description                       |
| ------ | ----------- | --------------------------------- |
| `POST` | `/review`   | Submit code for AI review         |
| `POST` | `/document` | Generate structured documentation |
| `POST` | `/test`     | Auto-generate test cases          |
| `POST` | `/pipeline` | Run all agents in sequence        |
| `GET`  | `/logs`     | Retrieve past sessions            |

---

## 🧠 Example Workflow

1. Upload a Python file via API or UI.
2. **Code Reviewer Agent** highlights potential issues.
3. **Documentation Agent** writes structured docstrings and Markdown documentation.
4. **Test Generator Agent** suggests pytest cases.
5. All outputs are combined and returned as a downloadable report.

---

## 🗓️ Development Plan (Weekend Sprint)

| Day       | Goal                                                                      |
| --------- | ------------------------------------------------------------------------- |
| **Day 1** | Setup FastAPI + LangChain, build `/review` endpoint, integrate OpenAI API |
| **Day 2** | Add multi-agent coordination (review → document → test), basic UI         |
| **Day 3** | Polish responses, add persistence, finalize README/demo                   |

---

## 🌍 Future Improvements

* 🤝 GitHub/GitLab integration (auto-review open PRs)
* 🔍 RAG-enhanced context retrieval for large repos
* 🧩 LLM fine-tuning for project-specific style guides
* 🧠 “Ask the Repo” chat assistant
* 🪄 Developer Slack bot interface

---

## 🧾 Example Output

```json
{
  "review": [
    "Function `process_data` may throw KeyError if 'id' key is missing.",
    "Consider adding type hints for clarity."
  ],
  "documentation": "Adds or updates a record in the local data store.\n\nArgs:\n  record (dict): Data entry with 'id' and 'value'.\nReturns:\n  bool: True if updated successfully.",
  "tests": [
    "def test_process_data_updates_existing_record(): ...",
    "def test_process_data_creates_new_record(): ..."
  ]
}
```

---

## 👤 Author

**Abdullah Haroon**
AI Engineer — Full-Stack Developer
[LinkedIn](https://linkedin.com/in/abdullahharoon1) • [Email](mailto:lathinharoon@gmail.com)
