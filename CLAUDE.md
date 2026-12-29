# Ask the Handbook

A production-style RAG app over GitLab's public handbook, built step by step to learn RAG, agents, Python and Azure. The plan is in `PROGRESS.md`.

This repo is public. Never commit secrets, account ids or personal details.

## Stack
- Python with uv, LangChain, LangGraph, FastAPI, MCP.
- Search in Postgres with pgvector and in Azure AI Search, behind one interface.
- React and TypeScript UI with shadcn/ui: a chat page and an admin page.
- Azure, with Azure OpenAI in Microsoft Foundry and Terraform. A Canadian region where model quota allows. GitHub Actions for CI/CD.
- Optional, after the Azure path: the same app on AWS in ca-central-1, with Bedrock and Terraform. No OpenSearch. Agree a separate AWS budget before starting.
- LangSmith for RAG traces and evaluation. OpenTelemetry and Application Insights for app logs, metrics and alerts.

## Who writes what
- The repo owner writes the Python by hand. Claude explains, reviews and does not write it unless asked.
- Claude writes the React UI.

## UI
- Build with shadcn/ui components and Tailwind. Do not add a second component library.
- It must look like a polished commercial product, not a default template. Before building, agree on the design with the owner: look, colors, type and main screens.
- Define colors, type and spacing once as theme tokens. Support light and dark themes, phones, and keyboard and screen-reader use.
- Design the loading, empty, error and "I don't know" states, not only the successful one.
- Run the app and look at each screen before calling it done.

## Rules
- Engine and model are settings an admin can change at runtime, checked on the server and logged. Only models that passed the test set may be chosen. Changing the embedding model requires rebuilding the index.
- Sign in to Azure with Entra ID and managed identity rather than keys, where the service allows it.
- API keys never reach the UI, the logs or Git.
- Access filtering happens in the search query, before text reaches a model.
- Measure each search or prompt change with the test set.

## Git
- Work on a branch and open a PR. The owner merges.
- Stage files by name.

## Cost
- Total budget: US$25. Show an estimate and ask before every `terraform apply` or `destroy`.
- Run locally by default. Tear down hourly-billed or daily-billed Azure resources after each session and check nothing is left.
- Use free tiers first. No managed Kubernetes (AKS) or NAT gateway; Kubernetes is practised on a local cluster. Load-test with a fake model.
- Budget alerts only warn. They do not stop spending.
