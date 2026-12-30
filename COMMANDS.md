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
| `git switch main` then `git pull --ff-only` | After a merge, moves to `main` and downloads the merged work |

## Session 1: Foundry resource

| Command | What it does |
| --- | --- |
| `az group create --name rg-ask-handbook --location canadaeast` | Creates the resource group that holds the project's Azure resources |
| `az cognitiveservices account create --name <resource-name> --resource-group rg-ask-handbook --location canadaeast --kind AIServices --sku S0 --custom-domain <resource-name> --assign-identity --allow-project-management true` | Creates the Foundry resource |
| `az cognitiveservices account project create --name <resource-name> --resource-group rg-ask-handbook --project-name ask-handbook --location canadaeast` | Creates a Foundry project inside the resource |
| `az cognitiveservices account deployment create --name <resource-name> --resource-group rg-ask-handbook --deployment-name gpt-5.6-luna --model-name gpt-5.6-luna --model-version 2026-07-09 --model-format OpenAI --sku-name GlobalStandard --sku-capacity 50` | Deploys the chat model, limited to about 50,000 tokens a minute |
| `az cognitiveservices account deployment create --name <resource-name> --resource-group rg-ask-handbook --deployment-name text-embedding-3-small --model-name text-embedding-3-small --model-version 1 --model-format OpenAI --sku-name GlobalStandard --sku-capacity 100` | Deploys the embedding model |
| `az cognitiveservices account deployment list --name <resource-name> --resource-group rg-ask-handbook -o table` | Lists the model deployments |

## Session 1: permission to call the models

| Command | What it does |
| --- | --- |
| `$me = az ad signed-in-user show --query id -o tsv` | Stores your user's object ID in a PowerShell variable |
| `$scope = az cognitiveservices account show --name <resource-name> --resource-group rg-ask-handbook --query id -o tsv` | Stores the Foundry resource's full ID |
| `az role assignment create --assignee-object-id $me --assignee-principal-type User --role "Cognitive Services OpenAI User" --scope $scope` | Lets your user call the models on that one resource |

## Session 1: packages

| Command | What it does |
| --- | --- |
| `uv add langchain-openai azure-identity` | Adds packages to `pyproject.toml`, locks the exact versions in `uv.lock` and installs them |
| `uv tree` | Shows which package pulled in which |

## Session 1: call the models

| Command | What it does |
| --- | --- |
| `$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com/openai/v1/"` | Sets the endpoint for this terminal only |
| `uv run python -m ask_handbook.models` | Runs the `models` module of the package |
