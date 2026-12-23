<div align="center">

# DevFabric

**An open-source developer experience platform for understanding code, finding bugs, and generating tests**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Program: SWoC](https://img.shields.io/badge/SWoC-Selected%20Project-orange.svg)](https://www.swoc.in/)
[![Backend: FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688.svg)](backend/app.py)
[![Frontend: React](https://img.shields.io/badge/Frontend-React%2018-61dafb.svg)](frontend/)

[Quick start](#quick-start) | [Features](#features) | [API](#api) | [Contributing](#contributing)

</div>

---

## About DevFabric

DevFabric brings practical code-assistance tools together in one web application. Developers can submit a code snippet to get an explanation, review potential issues, or generate test starting points. The project includes a React frontend, a Python/FastAPI backend, and early Rust CLI and server scaffolding.

DevFabric is an evolving open-source project selected for [Social Winter of Code (SWoC)](https://www.swoc.in/). Contributions to the application, tests, tooling, and documentation are welcome.

## Features

- **Explain code:** Review code structure, functions, classes, and improvement suggestions.
- **Find potential bugs:** Surface selected syntax issues, common pitfalls, and anti-patterns.
- **Generate test starting points:** Create basic test snippets for supported code.
- **Use the web dashboard:** Choose an operation and language, load sample code, and review or copy results.
- **Choose local or provider-assisted analysis:** The built-in analysis works without an API key. An optional OpenAI-compatible provider can be configured for LLM responses.

Analysis is heuristic unless an LLM provider is configured. Treat the output and generated tests as suggestions, and review them before relying on them.

## Technology

- **Frontend:** React 18 and Create React App
- **Backend:** Python, FastAPI, Pydantic, and Uvicorn
- **Optional LLM provider:** OpenAI-compatible chat completions endpoint
- **Tests:** pytest and GitHub Actions
- **Rust:** CLI and server scaffolding for future development

## Quick start

### Prerequisites

- Python 3.10 or newer
- Node.js 18 or newer and npm
- Rust and Cargo only if working on the Rust crates

### 1. Start the backend

From the repository root, install the Python dependencies and start FastAPI:

```bash
python -m pip install -r requirements.txt
python -m uvicorn backend.app:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive API documentation is at `http://127.0.0.1:8000/docs`.

### 2. Start the frontend

In a separate terminal:

```bash
cd frontend
npm install
npm start
```

Open `http://localhost:3000`. The frontend development server proxies API requests to the local backend.

### 3. Run tests

From the repository root:

```bash
pytest -v
```

The CI workflow also runs a Python compile check and builds the frontend:

```bash
python -m compileall -q backend api dev.py
cd frontend
npm run build
```

## API

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/` | Service information and available endpoints |
| `GET` | `/api/health` | Health and version information |
| `POST` | `/api/ai/explain` | Explain submitted code and return suggestions |
| `POST` | `/api/ai/generate-tests` | Generate test snippets for submitted code |
| `POST` | `/api/ai/debug` | Report selected potential issues and suggestions |

The API accepts Python, JavaScript, and TypeScript code for analysis. See the interactive documentation at `/docs` for request and response schemas.

## Configuration

Copy `.env.example` to `.env` to configure the backend. The LLM settings are optional; without an API key, the built-in local analyzer is used.

| Variable | Default | Purpose |
| --- | --- | --- |
| `DEVFABRIC_API_HOST` | `127.0.0.1` | Backend host when running the app directly |
| `DEVFABRIC_API_PORT` | `8000` | Backend port when running the app directly |
| `DEVFABRIC_DEBUG` | `False` | Enables reload in the direct-run configuration |
| `CORS_ORIGINS` | `*` | Comma-separated allowed browser origins |
| `OPENAI_API_KEY` | *(unset)* | Optional key for an OpenAI-compatible provider |
| `OPENAI_BASE_URL` | `https://api.openai.com/v1` | Provider API base URL |
| `OPENAI_MODEL` | `gpt-4o-mini` | Model name sent to the provider |
| `DEVFABRIC_API_URL` | `http://127.0.0.1:8000` | Backend URL used by the Rust CLI prototype |

Do not commit `.env` files or credentials.

## Deployment

The repository includes a Vercel configuration in [`vercel.json`](vercel.json) for the frontend and backend services. To deploy, import `deepikagandla7456/devfabric` in Vercel and configure any required environment variables in the Vercel project settings. LLM credentials are optional.

## Contributing

New to the project? Start by reading [`CONTRIBUTING.md`](CONTRIBUTING.md), then review the [good first issue guide](.github/GOOD_FIRST_ISSUE.md) and [open GitHub issues](https://github.com/deepikagandla7456/devfabric/issues).

1. Choose an issue and ask to be assigned before you begin work.
2. Follow the contribution guide to fork the repository, set up your environment, and run relevant checks.
3. Open a focused pull request that links the issue and explains how you tested your changes.

### Issue levels

Issue level labels and their definitions are **coming soon**. Until they are published, use each issue's description to understand its scope and ask for clarification if needed.

See the [`CONTRIBUTING.md`](CONTRIBUTING.md) guide for program-specific pull request requirements.

## Project layout

```text
.
├── api/                      # API entry point
├── backend/
│   ├── app.py                # FastAPI application and analysis logic
│   └── tests/                # Backend tests
├── frontend/                 # React web application
├── devfabric-cli/            # Rust CLI scaffold
├── devfabric-server/         # Rust server scaffold
├── requirements.txt          # Python runtime and test dependencies
├── .github/
│   ├── workflows/            # CI workflow
│   └── GOOD_FIRST_ISSUE.md   # Contributor guidance
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── vercel.json
└── README.md
```

## Maintainer and community

- **Repository owner:** [@deepikagandla7456](https://github.com/deepikagandla7456)
- **Repository:** [deepikagandla7456/devfabric](https://github.com/deepikagandla7456/devfabric)
- **Issues:** [GitHub Issues](https://github.com/deepikagandla7456/devfabric/issues)
- **Pull requests:** [GitHub Pull Requests](https://github.com/deepikagandla7456/devfabric/pulls)
- **Community standards:** [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) and [`SECURITY.md`](SECURITY.md)

## License

DevFabric is licensed under the [MIT License](LICENSE).
