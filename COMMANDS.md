# Commands

Commands used while building this project, in the order they came up. Run them in PowerShell from the repo root.

## Session 1: project setup

| Command | What it does |
| --- | --- |
| `git switch -c session-1` | Creates a branch named `session-1` and switches to it |
| `uv --version` | Shows the installed uv version |
| `uv init --package` | Creates a packaged project: `pyproject.toml`, `.python-version` and `src/ask_handbook/` |
| `uv run ask-handbook` | Syncs `.venv` and `uv.lock`, then runs the `ask-handbook` script from `pyproject.toml` |
| `uv sync` | Rebuilds `.venv` to match `uv.lock`, for example after deleting it |
| `git status` | Shows changed and untracked files |
| `git add <file>` | Stages one file by name for the next commit |
| `git commit -m "message"` | Saves the staged changes as a commit |
| `git log --oneline` | Lists commits, one per line |
| `git push -u origin session-1` | Uploads the branch to GitHub and remembers where to push next |
| `gh pr create` | Opens a pull request from the current branch |

## Session 1: Azure setup

| Command | What it does |
| --- | --- |
| `winget install --exact --id Microsoft.AzureCLI` | Installs the Azure CLI (`az`). Restart VS Code afterwards |
| `az version` | Shows the installed Azure CLI version |
| `az login` | Signs in to Azure through a browser or Windows sign-in window |
| `az login --tenant <tenant-id>` | Signs in to one directory. Use it when sign-in fails asking for multi-factor authentication |
| `az account show` | Shows the subscription the CLI is using |
| `az group list -o table` | Lists resource groups in the subscription |
