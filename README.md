# Ask the Handbook

An internal knowledge assistant: ask a question in plain English and get an answer with links to its sources, or "I don't know" when the answer isn't there. It uses the public [GitLab handbook](https://handbook.gitlab.com/) as its documents.

**Status:** just started. Nothing runs yet; see [PROGRESS.md](PROGRESS.md) for the plan and what is done.

## What it will do

- Combine keyword and vector search, then rerank the results
- Cite its sources, and refuse when the evidence is weak
- Show people only the documents they may see (with made-up access rules, as the handbook is public)
- Answer multi-step questions with a LangGraph agent, and offer its tools through an MCP server
- Follow changes to the handbook without a full rebuild
- Let an admin switch the AI engine and model
- Block a release when answer quality drops

## Planned stack

Python, LangChain, LangGraph, MCP, FastAPI, Postgres with pgvector, React with shadcn/ui, Azure (Azure OpenAI in Microsoft Foundry, AI Search, Container Apps, Functions, Service Bus, Entra ID), Terraform, GitHub Actions, LangSmith and OpenTelemetry.

An optional later stage moves the same app to AWS (Bedrock, ECS Fargate, Lambda, SQS, Cognito, CloudFront).

This is a personal learning project. It is not affiliated with GitLab.
