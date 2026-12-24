# Contributing to DevFabric

Thank you for your interest in contributing to **DevFabric**! DevFabric is an open-source, AI-powered developer tools platform selected for **[Social Winter of Code (SWoC)](https://www.swoc.in/)**. We welcome contributions to the frontend, backend, CLI, tests, and documentation.

## Start here: choose an issue before you code

If you are new to the project, follow these steps first:

1. Read the project overview and setup instructions in the [README](README.md).
2. Browse the [good first issue guide](.github/GOOD_FIRST_ISSUE.md) and [open issues](https://github.com/deepikagandla7456/devfabric/issues). Choose one issue that matches your interests and experience.
3. Read the issue carefully. If anything is unclear, ask questions in the issue before changing code. Check that nobody else is already working on it.
4. Comment **"assign me"** on the issue and wait until a maintainer assigns it to you. **Do not start implementation or submit a pull request before you are assigned.**
5. Once assigned, work only on the issue's agreed scope. If you want to make a substantial change that does not have an issue, open an issue and discuss it with a maintainer first.

## Set up your fork

1. Fork [deepikagandla7456/devfabric](https://github.com/deepikagandla7456/devfabric) using the **Fork** button. GitHub creates a copy under your account, for example `https://github.com/YOUR-USERNAME/devfabric`.
2. Clone that copy. Replace `YOUR-USERNAME` with the username of the account where you created the fork (not `deepikagandla7456`, unless that is your own fork):

   ```bash
   git clone https://github.com/YOUR-USERNAME/devfabric.git
   cd devfabric
   ```

3. Add the original project as the `upstream` remote. Your fork is already configured as `origin` by the clone command:

   ```bash
   git remote add upstream https://github.com/deepikagandla7456/devfabric.git
   ```

4. Create a branch for your assigned issue:

   ```bash
   git switch -c feat/short-issue-description
   ```

## Install and run the project

You need **Python 3.10+**, **Node.js 18+**, and **npm**. Rust is optional and only needed for work in `devfabric-cli/`.

### Backend (FastAPI)

From the repository root, install the Python dependencies:

```bash
python -m venv .venv
```

- **Windows PowerShell:** `.\.venv\Scripts\Activate.ps1`
- **macOS / Linux:** `source .venv/bin/activate`

```bash
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload
```

The API runs at `http://127.0.0.1:8000`; its interactive documentation is at `http://127.0.0.1:8000/docs`.

### Frontend (React)

In a separate terminal:

```bash
cd frontend
npm install
npm start
```

Open `http://localhost:3000`. The frontend development server proxies API requests to the backend.

## Make and verify your change

- Keep your work focused on the assigned issue and follow the existing project structure and style.
- For API behavior changes, add or update tests in `backend/tests/`.
- For setup, environment variable, or endpoint changes, update the relevant documentation.
- Do not commit secrets, `.env` files, or generated build artifacts.
- Check the changes relevant to your work before opening a pull request. The project's CI checks are:

  ```bash
  python -m compileall -q app.py backend api dev.py
  pytest -v
  cd frontend
  npm run build
  ```

## Commit and open a pull request

1. Review your changes:

   ```bash
   git diff
   ```

2. Commit with a clear [conventional commit](https://www.conventionalcommits.org/) message, such as:

   ```bash
   git add <changed-files>
   git commit -m "fix: handle empty code input"
   ```

   Common prefixes are `feat:` (feature), `fix:` (bug fix), `docs:` (documentation), `style:` (formatting), and `refactor:` (code restructuring).

3. Push your branch to your fork:

   ```bash
   git push -u origin feat/short-issue-description
   ```

4. Open a pull request against the `main` branch of `deepikagandla7456/devfabric`. Fill out the [pull request template](.github/PULL_REQUEST_TEMPLATE.md), explain what you changed, describe how you tested it, and link the issue your work addresses.
5. If you are participating in NSoC, include **`NSoC'26`** in your pull request title.

## Need help?

Ask questions on your assigned issue or open a new issue for a bug or feature idea. Before opening a new issue, search the [existing issues](https://github.com/deepikagandla7456/devfabric/issues) to avoid duplicates. For security vulnerabilities, follow the private reporting instructions in [SECURITY.md](SECURITY.md).

## License

By contributing to DevFabric, you agree that your contributions will be licensed under the project's [MIT License](LICENSE).
