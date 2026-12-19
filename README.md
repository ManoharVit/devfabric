<div align="center">

# DevFabric

**An open-source, AI-powered Developer Experience Platform**

*Selected for [Social Winter of Code (SWoC)](https://www.swoc.in/)*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Program: SWoC](https://img.shields.io/badge/SWoC-Selected%20Project-orange.svg)](https://www.swoc.in/)
[![Backend: FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688.svg)](backend/app.py)
[![Frontend: React](https://img.shields.io/badge/Frontend-React%2018-61dafb.svg)](frontend/)
[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https%3A%2F%2Fgithub.com%2Fdeepikagandla7456%2Fdevfabric)

[Live Demo Setup](#-deploying-to-vercel) • [Quick Start](#-installation-and-setup) • [API Docs](#-api-endpoints) • [Contributing](#-how-to-contribute) • [Issues](https://github.com/deepikagandla7456/devfabric/issues)

</div>

---

> **Official Program Notice:** **DevFabric** is a part of and selected for **[Social Winter of Code (SWoC)](https://www.swoc.in/)**. Contributions, feature ideas, bug reports, tests, and documentation improvements are welcome from the community!

## 1. What is DevFabric?

DevFabric is an open-source, AI-powered **Developer Experience Platform** designed to simplify everyday software development tasks. It brings multiple AI-assisted developer tools into one unified platform, helping developers understand code, identify potential bugs, generate test cases, debug issues, and improve code quality.

The project combines:

- **React (Frontend):** Unified web dashboard for developers.
- **Python / FastAPI (Backend):** REST API for static analysis, test generation, debugging, and optional LLM orchestration.
- **Rust (CLI Prototype):** Terminal-based interaction scaffold for future developer workflows.
- **AI / LLM Integration:** Optional OpenAI-compatible provider support (`OPENAI_API_KEY`, `OPENAI_BASE_URL`, `OPENAI_MODEL`) with a deterministic local AST/heuristic analyzer fallback so the app works out-of-the-box without requiring API credentials.

## 2. Problem Statement

Software developers spend considerable time on repetitive tasks that slow down delivery:

1. **Understanding unfamiliar code:** Navigating complex functions, unfamiliar repositories, and legacy codebases.
2. **Identifying bugs:** Spotting logical issues, anti-patterns, syntax errors, and risky constructs.
3. **Writing test cases:** Building meaningful unit tests and edge-case coverage takes significant effort.
4. **Debugging issues:** Constantly jumping between docs, debuggers, and AI assistants.
5. **Fragmented developer tools:** Explanation, debugging, test generation, and quality checks live in disconnected tools.
6. **Beginner friction:** Students and new developers often struggle to interpret errors and follow best practices.

## 3. Proposed Solution

DevFabric unifies core developer assistance workflows into one modular, open-source platform:

1. **AI Code Understanding** — Submit source code to get structured breakdowns of functions, classes, imports, complexity, and behavior.
2. **AI-Powered Bug Detection & Debugging** — Detect syntax errors (with line numbers), bare `except:` clauses, mutable default arguments, unsafe `eval()`/`exec()`, loose equality (`==`), and other pitfalls with suggested fixes.
3. **Automated Test Generation** — Generate `pytest`-compatible test stubs (and Jest-style stubs for JS/TS) covering happy paths and edge cases.
4. **Code Quality Assistance** — Surface actionable recommendations such as type hints, docstrings, error handling, and logging practices.
5. **Developer Dashboard** — Clean React web interface to pick operations, switch languages (Python, JavaScript, TypeScript), load sample snippets, copy output, and inspect provider status.
6. **Developer CLI (Roadmap / Prototype)** — Terminal-first workflow in `devfabric-cli/` to interact with the DevFabric API without leaving the command line.

## 4. Overall Vision

DevFabric's long-term vision is to evolve into a modular, community-driven AI developer ecosystem supporting multiple programming languages, LLM providers, editor integrations, and CI workflows—while staying approachable for students and open-source contributors.

> *In one sentence: DevFabric brings AI-powered code understanding, debugging, test generation, and developer productivity tools together into one open-source platform.*

## Architecture Overview

```text
React Dashboard (frontend/)
  ├── Explain Code   ──POST──▶ /api/ai/explain
  ├── Generate Tests ──POST──▶ /api/ai/generate-tests
  └── Find Bugs      ──POST──▶ /api/ai/debug
                                    │
         Vercel Serverless Function (api/index.py)
                     or local Uvicorn
                                    │
                         FastAPI Backend (backend/app.py)
                           ├── Optional OpenAI-compatible LLM (via httpx)
                           └── Deterministic Local AST / Heuristic Analyzer

Rust CLI & Server (devfabric-cli/, devfabric-server/)
  └── Early-stage scaffolding (contributor roadmap)
```

## Implementation Status

| Component | Status | Notes |
| --- | --- | --- |
| FastAPI Backend (`backend/app.py`) | Working | Supports `/`, `/api/health`, `/api/ai/explain`, `/api/ai/generate-tests`, `/api/ai/debug`, input validation, and structured debug output. |
| Local Static Analyzer | Working | Uses Python `ast` (safe—never executes user code) plus JS/TS heuristics. Zero API key required. |
| Optional LLM Integration | Working | OpenAI-compatible `/chat/completions` client via `httpx` (works with OpenAI, Groq, OpenRouter, Ollama, etc.). |
| React Dashboard (`frontend/`) | Working | All 3 operations connected, language selector, sample snippets, copy output, error states, and responsive dark UI. |
| Vercel Deployment (`api/index.py`, `vercel.json`) | Ready | Builds React frontend and deploys FastAPI as a Python serverless function under `/api/*`. |
| Automated Tests & CI | Working | `pytest` suite in `backend/tests/test_api.py` and GitHub Actions workflow in `.github/workflows/ci.yml`. |
| Rust CLI (`devfabric-cli/`) | Prototype | Duplicate `serde_json` dependency fixed; missing modules are tracked in [STARTER_ISSUES.md](STARTER_ISSUES.md). |
| Rust Server (`devfabric-server/`) | Incomplete | Early scaffolding only; not wired into deployment. |

## Repository Structure

```text
.
├── api/
│   └── index.py               # Vercel serverless entrypoint for FastAPI
├── backend/
│   ├── __init__.py
│   ├── app.py                 # FastAPI application & analyzers
│   ├── requirements.txt       # Runtime dependencies
│   ├── requirements-dev.txt   # Runtime + pytest dependencies
│   └── tests/
│       └── test_api.py        # Backend unit/API tests
├── frontend/
│   ├── public/                # HTML entry
│   ├── src/
│   │   ├── App.jsx            # Main developer dashboard
│   │   ├── App.css            # Dark theme & responsive styles
│   │   └── index.js
│   └── package.json           # React 18 + local API proxy
├── devfabric-cli/             # Rust CLI prototype
├── devfabric-server/          # Rust server scaffold
├── .github/
│   ├── ISSUE_TEMPLATE/        # Bug & feature templates
│   ├── workflows/ci.yml       # GitHub Actions CI
│   ├── CODE_OF_CONDUCT.md
│   ├── CONTRIBUTING.md
│   ├── GOOD_FIRST_ISSUE.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── SECURITY.md
├── .env.example               # Environment variable template
├── dev.py                     # Safe environment check helper
├── requirements.txt           # Python runtime dependencies for Vercel
├── vercel.json                # Vercel build & routing config
├── STARTER_ISSUES.md          # Proposed contributor issue roadmap
├── LICENSE                    # MIT License
└── README.md
```

## Installation and Setup

### Prerequisites

- **Python** 3.10+ (3.12 recommended)
- **Node.js** 18+ and **npm**
- *(Optional)* **Rust & Cargo** if contributing to `devfabric-cli/`

You can quickly inspect your local environment with:

```bash
python dev.py
```

### 1. Backend (FastAPI)

From the repository root:

```bash
python -m venv .venv
```

Activate the virtual environment:

- **Windows PowerShell:** `.\.venv\Scripts\Activate.ps1`
- **macOS / Linux:** `source .venv/bin/activate`

Install dependencies and start the API server:

```bash
python -m pip install -r backend/requirements-dev.txt
python -m uvicorn backend.app:app --reload
```

The API runs at `http://127.0.0.1:8000` with interactive docs at `http://127.0.0.1:8000/docs`.

### 2. Frontend (React)

In a separate terminal:

```bash
cd frontend
npm install
npm start
```

Open `http://localhost:3000`. The Create React App dev server automatically proxies `/api/*` requests to `http://127.0.0.1:8000`.

### 3. Run Tests

```bash
pytest -v
```

## Environment Variables

Copy `.env.example` to `.env` for local configuration:

| Variable | Default | Description |
| --- | --- | --- |
| `DEVFABRIC_API_HOST` | `127.0.0.1` | Host used when running `backend/app.py` directly. |
| `DEVFABRIC_API_PORT` | `8000` | Port used when running `backend/app.py` directly. |
| `DEVFABRIC_DEBUG` | `False` | Enables Uvicorn auto-reload when running `backend/app.py` directly. |
| `CORS_ORIGINS` | `*` | Comma-separated allowed CORS origins. |
| `OPENAI_API_KEY` | *(unset)* | Optional API key for any OpenAI-compatible LLM provider. Leave unset to use the built-in local analyzer. |
| `OPENAI_BASE_URL` | `https://api.openai.com/v1` | Base URL for OpenAI-compatible endpoints (OpenAI, Groq, OpenRouter, Ollama, etc.). |
| `OPENAI_MODEL` | `gpt-4o-mini` | Model name sent to the configured LLM provider. |
| `DEVFABRIC_API_URL` | `http://127.0.0.1:8000` | Target backend URL for the Rust CLI prototype. |

<<<<<<< HEAD
## Deploying to Vercel

DevFabric is pre-configured for single-repository deployment on **Vercel** (`vercel.json` + `api/index.py` + `requirements.txt`):

1. Push this repository to GitHub.
2. Go to [vercel.com/new](https://vercel.com/new) and import `deepikagandla7456/devfabric`.
3. Leave the **Root Directory** as `./` — Vercel will automatically read `vercel.json`:
   - **Frontend:** builds `frontend/` and serves `frontend/build/`
   - **Backend:** deploys `api/index.py` as a Python serverless function for `/api/*`
   - The install command installs the root Python `requirements.txt` and the frontend npm dependencies; keep this command if you customize the deployment.
4. *(Optional)* In **Project Settings → Environment Variables**, add `OPENAI_API_KEY`, `OPENAI_BASE_URL`, and `OPENAI_MODEL` if you want live LLM responses. Without them, DevFabric runs seamlessly using its built-in local static analyzer.
5. Click **Deploy**!

=======
>>>>>>> 59d1e49fe3c469c2121a5b8c72ca1231dbe92ce0
## API Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Service metadata and endpoint directory |
| `GET` | `/api/health` | Health check status and version |
| `POST` | `/api/ai/explain` | Code breakdown and quality suggestions |
| `POST` | `/api/ai/generate-tests` | Unit test stub generation (`pytest` / `jest`) |
| `POST` | `/api/ai/debug` | Bug detection, syntax checks, and fix suggestions |

Example request:

```bash
curl -X POST http://127.0.0.1:8000/api/ai/explain \
  -H "Content-Type: application/json" \
  -d '{"code":"def add(a, b):\n    return a + b","query":"explain","language":"python","context":""}'
```

## How to Contribute

We welcome first-time and experienced contributors—especially participants of **[Social Winter of Code (SWoC)](https://www.swoc.in/)**!

1. Read [CONTRIBUTING.md](.github/CONTRIBUTING.md) and our [Code of Conduct](.github/CODE_OF_CONDUCT.md).
2. Browse [STARTER_ISSUES.md](STARTER_ISSUES.md) and [good first issue guidance](.github/GOOD_FIRST_ISSUE.md) for scoped task ideas.
3. Fork the repo, create a branch, add tests where applicable, and open a pull request using the [PR template](.github/PULL_REQUEST_TEMPLATE.md).

## Maintainer & Community

<<<<<<< HEAD
- **Project Admin:** [@deepikagandla7456](https://github.com/deepikagandla7456)
- **Program:** [Social Winter of Code (SWoC)](https://www.swoc.in/)
- **Issues & Discussions:** [GitHub Issues](https://github.com/deepikagandla7456/devfabric/issues)
- **Pull Requests:** [GitHub Pull Requests](https://github.com/deepikagandla7456/devfabric/pulls)
- **Security:** Please see [SECURITY.md](.github/SECURITY.md)

## License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.
=======
## How to contribute

Contributions are welcome in frontend development, backend engineering, AI integration, Rust tooling, testing, and documentation. Start with [CONTRIBUTING.md](.github/CONTRIBUTING.md), review [good first issue guidance](.github/GOOD_FIRST_ISSUE.md), and check the proposed tasks in [STARTER_ISSUES.md](STARTER_ISSUES.md). The starter list is a roadmap, not a list of already-open GitHub issues.

Before starting substantial work, open or comment on a GitHub issue so the scope can be agreed. Use the repository’s GitHub Issues to ask project questions or report problems.

## Good first issues

Some approachable starting points include:

- Display useful network and API error states in the existing React form.
- Add focused tests for the existing API health and heuristic behavior.
- Improve API and local setup documentation based on a fresh checkout.

See [STARTER_ISSUES.md](STARTER_ISSUES.md) for descriptions, acceptance criteria, prerequisites, and estimates.

## Development guidelines

- Keep changes focused and explain the problem they solve.
- Do not commit credentials, private code, or generated build artifacts.
- Update documentation when setup or behavior changes.
- Add tests for changed behavior where test infrastructure supports them; otherwise document the manual checks performed.
- Be explicit when behavior is heuristic, incomplete, or dependent on an external service.

See [CONTRIBUTING.md](.github/CONTRIBUTING.md) for the contribution workflow and current validation guidance.

## Project maintainers

For questions, use the repository’s GitHub Issues and tag the repository owner, [@deepikagandla7456](https://github.com/deepikagandla7456), where appropriate. Please see [SECURITY.md](.github/SECURITY.md) for reporting security concerns.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
>>>>>>> 5ef772a30c02ddd1ed1b9cd7d695df80da77d776
