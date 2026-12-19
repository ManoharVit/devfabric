# Contributing to DevFabric

Thank you for contributing to **DevFabric**! This project is selected for **[Social Winter of Code (SWoC)](https://www.swoc.in/)**, and we welcome contributions across frontend, backend, AI integrations, Rust/CLI, testing, and documentation.

## Before you start

1. Read the root [README](../README.md) for the project overview, architecture, and setup steps.
2. Check [good first issue guidance](GOOD_FIRST_ISSUE.md) and the proposed roadmap in [STARTER_ISSUES.md](../STARTER_ISSUES.md).
3. Search existing [GitHub Issues](https://github.com/deepikagandla7456/devfabric/issues) before creating a duplicate.
4. For substantial features or refactors, open or comment on an issue first to align on scope. Small documentation or typo fixes can go straight to a PR.

## Fork and clone

1. Fork `https://github.com/deepikagandla7456/devfabric` on GitHub.
2. Clone your fork:

   ```bash
   git clone https://github.com/<your-github-username>/devfabric.git
   cd devfabric
   ```

3. Add the upstream remote:

   ```bash
   git remote add upstream https://github.com/deepikagandla7456/devfabric.git
   ```

4. Create a feature branch:

   ```bash
   git switch -c feat/describe-your-change
   ```

## Local setup

Run `python dev.py` for a quick environment check, or follow the backend and frontend steps in [README.md](../README.md).

- **Backend:** `python -m pip install -r backend/requirements-dev.txt` then `python -m uvicorn backend.app:app --reload`
- **Frontend:** `cd frontend && npm install && npm start` (configured to proxy `/api/*` requests to `http://127.0.0.1:8000`)

## Verification checks

GitHub Actions (`.github/workflows/ci.yml`) runs these checks on every push and pull request to `main`:

- Backend syntax: `python -m compileall -q backend api dev.py`
- Backend tests: `pytest -v`
- Frontend production build: `cd frontend && npm run build`

Please run the checks relevant to your change before opening a PR.

> **Note:** The Rust crates (`devfabric-cli/` and `devfabric-server/`) are still early-stage scaffolding and are not yet part of the default CI checks.

## Guidelines

- Keep pull requests focused on a single issue or improvement.
- Do not commit secrets, `.env` files, or generated build artifacts.
- Add or update tests in `backend/tests/` whenever you change API behavior.
- Update documentation when setup steps, environment variables, or endpoints change.
- Follow the [Code of Conduct](CODE_OF_CONDUCT.md) and report security vulnerabilities privately as described in [SECURITY.md](SECURITY.md).

## Submitting a pull request

1. Review your changes with `git diff`.
2. Commit with a clear message:

   ```bash
   git add <changed-files>
   git commit -m "Add descriptive commit message"
   ```

3. Push to your fork:

   ```bash
   git push -u origin feat/describe-your-change
   ```

4. Open a pull request against `main`, fill out the [PR template](PULL_REQUEST_TEMPLATE.md), and link the related issue if applicable.

## License

By contributing to DevFabric, you agree that your contributions will be licensed under the project's [MIT License](../LICENSE).
