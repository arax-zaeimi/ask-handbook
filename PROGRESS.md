# Progress

The learning plan and what is done so far. Updated at the end of each session.

Last copied: 2026-12-29 (1 step finished)

The goal is the work of a generative AI developer on Azure: RAG, agents, MCP servers, APIs and cloud delivery.

## RAG foundations

### Session 1: Your first RAG

Ask a question about 50 handbook pages and get an answer with its source.

- [x] Create the project with uv and run a hello-world module (Python)
- [ ] Upgrade to a pay-as-you-go subscription, run az login, and set budget alerts at $5, $15 and $25 (Azure)
- [ ] Create a Foundry project and deploy one chat model and one embedding model (Azure)
- [ ] Call both models from Python, signing in with Entra ID instead of an API key (Python)
- [ ] Write a function that reads 50 Markdown files into LangChain documents (Python)
- [ ] Split, embed and search them with an in-memory vector store (RAG & agents)
- [ ] Build the answer chain and return the source pages (RAG & agents)
- [ ] Read the model deployment name from a setting instead of writing it in code (Python)
- [ ] Add logging with info, warning and error levels (Python)
- [ ] Turn on LangSmith and read one full trace (RAG & agents)

Finished when: You ask five questions from the terminal, and can point to the page behind each answer.

### Session 2: Loading and splitting

Turn all 4,770 messy files into clean, searchable pieces.

- [ ] Model a page and a chunk as dataclasses (Python)
- [ ] Stream files with a generator so memory stays flat (Python)
- [ ] Clean front matter and site shortcodes out of the Markdown (RAG & agents)
- [ ] Split by heading first, then by size, keeping title, section and URL (RAG & agents)
- [ ] Write pytest tests for the ugly cases: empty pages, tables, code blocks (Python)
- [ ] Create a private Blob Storage container with Terraform, and upload the raw pages (Azure)

Finished when: All pages are processed with a printed count of loaded, skipped and failed files, and the tests pass.

### Session 3: Measuring and prompting

Get a score for your answers, then improve the prompt and prove it helped.

- [ ] Draft about 50 questions with a model, then check each against its page yourself (RAG & agents)
- [ ] Add questions the handbook cannot answer (RAG & agents)
- [ ] Write a script that computes recall@5 and mean reciprocal rank (Python)
- [ ] Score faithfulness and correctness with a model as judge (RAG & agents)
- [ ] Hand-grade 15 answers and compare your grades with the judge (RAG & agents)
- [ ] Try three prompt techniques (clear rules, examples, asking for quotes first) and score each (RAG & agents)
- [ ] Keep prompts in versioned files and record which version produced each score (Python)
- [ ] Record tokens and cost per run, and handle throttling with retries (Azure)
- [ ] Score two chat models and compare quality, cost and speed (RAG & agents)

Finished when: One command prints your scores, and you can show which prompt change helped and by how much.

### Session 4: Better search

Find the right page more often, and compare two search engines with your scores.

- [ ] Run Postgres with pgvector in Docker and store all chunks (Python)
- [ ] Write the vector query in SQL yourself, then use the LangChain store (Python)
- [ ] Add keyword search and merge both lists with reciprocal rank fusion (RAG & agents)
- [ ] Add a reranker over the top candidates (RAG & agents)
- [ ] Create an Azure AI Search index on the free tier and load part of the handbook (Azure)
- [ ] Run hybrid search in Azure AI Search, and try semantic ranking if your tier allows it (RAG & agents)
- [ ] Score both engines on the same pages, and keep only what helps (RAG & agents)
- [ ] Put both behind one retriever interface, chosen by a setting (Python)

Finished when: You have a before-and-after table, and can say when you would pick Azure AI Search over a database.

### Session 5: Answers you can trust

Cite sources, refuse when unsure, and resist hostile text.

- [ ] Define the answer as a Pydantic model with citations (Python)
- [ ] Reject any citation that was not in the retrieved chunks (RAG & agents)
- [ ] Return "I don't know" when the evidence is weak (RAG & agents)
- [ ] Plant a malicious page and see whether it changes the answer (RAG & agents)
- [ ] Turn on content filters and Prompt Shields, and measure what they catch and wrongly block (Azure)
- [ ] Handle timeouts and model failures with clear errors (Python)

Finished when: Unanswerable questions get a refusal, and the planted page cannot change the behavior you tested.

## Agents and APIs

### Session 6: LangGraph and agents

Rebuild the chain as a graph that can decide, retry, use tools and ask for help.

- [ ] Rebuild your answer chain as a LangGraph graph with typed state (RAG & agents)
- [ ] Grade the retrieved pages, and rewrite the question and search again when they are weak (RAG & agents)
- [ ] Give the model tools and let it choose: search, read a page, list a section (RAG & agents)
- [ ] Add conversation memory with a checkpointer (RAG & agents)
- [ ] Pause for human approval before a tool that changes something (RAG & agents)
- [ ] Split the work into a supervisor with a researcher and a writer (RAG & agents)
- [ ] Limit steps and tokens, and test every route with a fake model (Python)
- [ ] Compare chain, single agent and multi-agent on quality, cost and speed (RAG & agents)

Finished when: You can draw your graph, and say from the numbers when an agent is worth its extra cost.

### Session 7: MCP servers and Foundry agents

Offer the handbook as tools any agent can use, and run an agent on Microsoft Foundry.

- [ ] Write an MCP server with a search tool and a read-page tool (Python)
- [ ] Connect it to your LangGraph agent and to a coding assistant (RAG & agents)
- [ ] Require sign-in, and check each tool's input (RAG & agents)
- [ ] Host the MCP server on Azure Functions (Azure)
- [ ] Create a Foundry agent that uses your MCP server (Azure)
- [ ] Run your LangGraph agent as a Foundry hosted agent, and compare with hosting it yourself (Azure)
- [ ] Test a tool description or result that tries to give the agent orders (RAG & agents)

Finished when: Two different clients use your tools, and a signed-out client cannot.

### Session 8: A real API

Serve answers over HTTP, showing people only what they may see.

- [ ] Build /ask and /health endpoints with FastAPI (Python)
- [ ] Stream the answer as it is written (Python)
- [ ] Register the app in Entra ID with Finance and Engineering roles (Azure)
- [ ] Turn the token's roles into a filter inside the search query (RAG & agents)
- [ ] Test that an Engineering user cannot get Finance content (RAG & agents)
- [ ] Write JSON logs with a request ID that also appears in LangSmith (Python)
- [ ] Add a thumbs up/down endpoint linked to the trace (RAG & agents)

Finished when: Two users ask the same question and get different results, and a test proves nothing leaks.

### Session 9: The web app

Give people a chat page, and give admins a page to switch models safely.

- [ ] Agree on the design with Claude: look, colors and main screens (React)
- [ ] Claude builds the React app with shadcn/ui and Entra sign-in (React)
- [ ] Claude builds the chat page: streamed answers, clickable sources, thumbs up/down (React)
- [ ] Put Azure OpenAI and one other engine behind the same interface (Python)
- [ ] Store the active engine and model in the database, and log who changed it (Python)
- [ ] Add admin-only endpoints, and test that other users are refused (Python)
- [ ] Claude builds the admin page: engine, model, latest score, cost and speed (React)
- [ ] Allow only models that passed the test set, with a fallback if one fails (RAG & agents)
- [ ] Rebuild the index safely when the embedding model changes (RAG & agents)
- [ ] Host the built UI on Static Web Apps (Azure)

Finished when: An admin switches the model on the page, the next answer uses it without a restart, and other users cannot.

## Ship it on Azure

### Session 10: Keeping it current

When the handbook changes, a small separate service updates the index.

- [ ] Detect new, changed and deleted pages from Git (RAG & agents)
- [ ] Hash content so unchanged chunks are not embedded again (Python)
- [ ] Create a Service Bus queue with Terraform (Azure)
- [ ] Write a queue-triggered Azure Function that can safely process the same message twice (Python)
- [ ] Remove deleted pages from search, and test it (RAG & agents)
- [ ] Start the sync with a timer-triggered Function (Azure)
- [ ] Send a broken message and find it in the dead-letter queue (Azure)

Finished when: An edited page gives a new answer and a deleted one disappears, with only those pages reprocessed.

### Session 11: Live on Azure

Run the whole system in the cloud, with a dashboard and alerts.

- [ ] Move configuration into typed settings with no secrets in code (Python)
- [ ] Build a small non-root Docker image (Python)
- [ ] Draw the architecture: what is public, what is private, and who may call what (Azure)
- [ ] Review the cost estimate, then apply the Terraform (Azure)
- [ ] Push to Container Registry and run the API on Container Apps (Azure)
- [ ] Replace keys with managed identity, and keep the remaining secrets in Key Vault (Azure)
- [ ] Send OpenTelemetry traces and metrics to Application Insights (Azure)
- [ ] Build one dashboard and three alerts: errors, slowness, queue age (Azure)
- [ ] Run the test set against the live app and compare with local (RAG & agents)
- [ ] Destroy everything and bring it back with one command (Azure)

Finished when: You ask a question at a public HTTPS address, and an alert reaches you when you break something.

### Session 12: Automatic releases

Every change is tested, scored and shipped the same way.

- [ ] Add Ruff, a type checker and pytest to GitHub Actions (Python)
- [ ] Build, check and deploy the React app in the same pipeline (React)
- [ ] Let GitHub deploy through workload identity federation with a narrow role (Azure)
- [ ] Run a small, fast test set on every pull request (RAG & agents)
- [ ] Set score limits that allow for normal variation (RAG & agents)
- [ ] Open a PR with a worse prompt and watch it get blocked (RAG & agents)
- [ ] Deploy on merge as a new revision, and roll back automatically on failure (Azure)

Finished when: A bad prompt is blocked by its score, and a good change reaches Azure with no manual steps.

## Stand out

### Session 13: Fine-tuning

Fine-tune a small model once, and decide from the numbers whether it was worth it.

- [ ] Pick one narrow task, such as rewriting a question into a search query (RAG & agents)
- [ ] Build and validate training and test files that do not overlap (Python)
- [ ] Check the models, price and limits offered today, and approve the cost (Azure)
- [ ] Run one small fine-tuning job (Azure)
- [ ] Deploy it on the developer tier, test it, then delete the deployment (Azure)
- [ ] Compare with the base model plus a good prompt on quality, cost and speed (RAG & agents)

Finished when: You can show the comparison and explain why you would or would not use the fine-tuned model.

### Session 14: Scale, Kubernetes and clients

Find the limits, run it on Kubernetes, and explain it like a consultant.

- [ ] Load-test the API with a fake model and find the first thing that breaks (Python)
- [ ] Cache safely, without sharing answers across permissions (RAG & agents)
- [ ] Add autoscale rules and repeat the load test (Azure)
- [ ] Run the API on a local Kubernetes cluster with a deployment, service and health probes (Azure)
- [ ] Solve three planted failures using only the dashboards (Azure)
- [ ] Work out the cost per 1,000 questions and tear everything down (Azure)
- [ ] Turn a vague client request into written requirements and questions (Consulting)
- [ ] Write a two-page design note with the options you rejected and why (Consulting)
- [ ] Practise ten interview questions and tell three stories from this project (Consulting)

Finished when: You can state your limits and cost per question, and walk a client through the design.

## AWS path (optional, after Azure)

### AWS 1: Bedrock as a second cloud

Run your app on Amazon Bedrock by adding a provider, not rewriting it.

- [ ] Sign in with aws sso login, agree an AWS budget and set alerts (AWS)
- [ ] Call a chat model and an embedding model on Bedrock (AWS)
- [ ] Add Bedrock as a provider behind your engine interface (Python)
- [ ] Build a second index with Bedrock embeddings and run the test set (RAG & agents)
- [ ] Compare quality, cost and speed with Azure OpenAI (RAG & agents)

Finished when: One setting moves the app between Azure OpenAI and Bedrock, and you have scores for both.

### AWS 2: AWS data and search

Do storage, vector search and safety filters the AWS way.

- [ ] Upload the pages to a private S3 bucket with Terraform (AWS)
- [ ] Create a small RDS Postgres database with pgvector, load it, then destroy it (AWS)
- [ ] Build a Bedrock knowledge base on part of the handbook, without OpenSearch (RAG & agents)
- [ ] Compare the knowledge base with your own retriever on the test set (RAG & agents)
- [ ] Add a Bedrock guardrail and compare it with Azure Content Safety (AWS)

Finished when: You can say when a managed knowledge base is enough and when you would build retrieval yourself.

### AWS 3: AWS agents and tools

Run the agent and the MCP server on AWS.

- [ ] Host your MCP server on Lambda (AWS)
- [ ] Run your LangGraph agent on AgentCore Runtime (AWS)
- [ ] Expose a tool through AgentCore Gateway, if your region offers it (AWS)
- [ ] Compare with Foundry: sign-in, tracing, limits and cost (RAG & agents)

Finished when: The same graph and tools run on both clouds with little change.

### AWS 4: Live on AWS

Deploy the whole app to AWS, then take it down again.

- [ ] Draw the AWS architecture beside the Azure one, and review the cost estimate (AWS)
- [ ] Run the API on ECS Fargate from an ECR image (AWS)
- [ ] Move sign-in to Cognito, keeping the same access tests (AWS)
- [ ] Move the sync to SQS, Lambda and EventBridge (AWS)
- [ ] Serve the UI from S3 and CloudFront (AWS)
- [ ] Send logs, traces and alarms to CloudWatch (AWS)
- [ ] Deploy from GitHub Actions through an OIDC role (AWS)
- [ ] Run the test set against the AWS app (RAG & agents)
- [ ] Destroy everything and check nothing is left billing (AWS)

Finished when: The app answers at an AWS address with the same access rules and scores, and then costs nothing.

### AWS 5: Two clouds, one story

Turn both builds into something you can explain to a client.

- [ ] Write your own Azure to AWS service table from memory, then check it (Consulting)
- [ ] Write a one-page recommendation: which cloud for which client, and why (Consulting)
- [ ] Practise five interview questions about moving between the two (Consulting)

Finished when: You can answer how you would build the same system on either cloud.

## Skills covered

| Skill | Sessions |
|---|---|
| Azure OpenAI: GPT models and embeddings | 1, 3, 6 |
| Fine-tuning | 13 |
| Azure AI Foundry: deploy, evaluate, host | 1, 3, 7, 13 |
| LangChain | 1, 2, 4, 5 |
| LangGraph, multi-step and multi-agent | 6, 7 |
| RAG with Azure AI Search and vector databases | 1, 2, 4, 10 |
| AI agents and MCP servers | 6, 7 |
| Prompt engineering | 3, 5, 13 |
| APIs and microservices | 8, 9, 10 |
| Azure Functions and Storage | 2, 7, 10 |
| Docker and Kubernetes | 4, 11, 14 |
| Code quality, security, performance | 2, 5, 8, 12, 14 |
| Client work and explaining designs | 4, 14 |

## Azure and AWS

| Job | Azure | AWS |
|---|---|---|
| Models | Azure OpenAI in Foundry | Amazon Bedrock |
| Search | Azure AI Search | Bedrock Knowledge Bases |
| Database | Database for PostgreSQL | RDS for PostgreSQL |
| Files | Blob Storage | S3 |
| Safety | Content Safety | Bedrock Guardrails |
| Agents | Foundry Agent Service | Bedrock AgentCore |
| Functions | Azure Functions | Lambda |
| Containers | Container Apps | ECS Fargate |
| Queue | Service Bus | SQS |
| Sign-in | Entra ID | Cognito |
| Web hosting | Static Web Apps | S3 and CloudFront |
| Monitoring | Application Insights | CloudWatch |

## My notes

None yet.

## Parked for later

Nothing yet.
