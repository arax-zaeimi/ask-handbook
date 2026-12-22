# Progress

The learning plan and what is done so far. Updated at the end of each session.

Last copied: 2026-12-22 (nothing finished yet)

## Session 1: Your first RAG

Ask a question about 50 handbook pages and get an answer with its source.

- [ ] Create the project with uv and run a hello-world module (Python)
- [ ] Sign in with aws sso login and set AWS Budgets alerts at $5, $15 and $25 (AWS)
- [ ] Call one chat model and one embedding model on Bedrock (AWS)
- [ ] Write a function that reads 50 Markdown files into LangChain documents (Python)
- [ ] Split, embed and search them with an in-memory vector store (RAG)
- [ ] Build the answer chain and return the source pages (RAG)
- [ ] Read the model name from a setting instead of writing it in code (Python)
- [ ] Add logging with info, warning and error levels (Python)
- [ ] Turn on LangSmith and read one full trace (RAG)

Finished when: You ask five questions from the terminal, and can point to the page behind each answer.

## Session 2: Loading and splitting

Turn all 4,770 messy files into clean, searchable pieces.

- [ ] Model a page and a chunk as dataclasses (Python)
- [ ] Stream files with a generator so memory stays flat (Python)
- [ ] Clean front matter and site shortcodes out of the Markdown (RAG)
- [ ] Split by heading first, then by size, keeping title, section and URL (RAG)
- [ ] Write pytest tests for the ugly cases: empty pages, tables, code blocks (Python)
- [ ] Create a private S3 bucket with Terraform, and upload the raw pages (AWS)

Finished when: All pages are processed with a printed count of loaded, skipped and failed files, and the tests pass.

## Session 3: Measuring quality

Replace "it looks good" with numbers you can compare.

- [ ] Draft about 50 questions with a model, then check each against its page yourself (RAG)
- [ ] Add questions the handbook cannot answer (RAG)
- [ ] Write a script that computes recall@5 and mean reciprocal rank (Python)
- [ ] Score faithfulness and correctness with a model as judge (RAG)
- [ ] Hand-grade 15 answers and compare your grades with the judge (RAG)
- [ ] Record tokens and cost per run, and handle throttling with retries (AWS)
- [ ] Score two chat models and compare quality, cost and speed (RAG)

Finished when: One command prints your baseline scores, and the run is saved in LangSmith.

## Session 4: Better search

Find the right page more often, and prove it with the scores.

- [ ] Run Postgres with pgvector in Docker and store all chunks (Python)
- [ ] Write the vector query in SQL yourself, then use the LangChain store (Python)
- [ ] Add keyword search and merge both lists with reciprocal rank fusion (RAG)
- [ ] Add a reranker over the top candidates (RAG)
- [ ] Run the test set after each change and keep only what helps (RAG)
- [ ] Create a small RDS database with Terraform, connect, then destroy it (AWS)

Finished when: You have a before-and-after table, and can defend each part you kept.

## Session 5: Answers you can trust

Cite sources, refuse when unsure, and resist hostile text.

- [ ] Define the answer as a Pydantic model with citations (Python)
- [ ] Reject any citation that was not in the retrieved chunks (RAG)
- [ ] Return "I don't know" when the evidence is weak (RAG)
- [ ] Plant a malicious page and see whether it changes the answer (RAG)
- [ ] Add a Bedrock guardrail and measure what it catches and wrongly blocks (AWS)
- [ ] Handle timeouts and model failures with clear errors (Python)

Finished when: Unanswerable questions get a refusal, and the planted page cannot change the behavior you tested.

## Session 6: A real API

Serve answers over HTTP, showing people only what they may see.

- [ ] Build /ask and /health endpoints with FastAPI (Python)
- [ ] Stream the answer as it is written (Python)
- [ ] Create a Cognito user pool with Finance and Engineering groups (AWS)
- [ ] Turn the token's groups into a filter inside the search query (RAG)
- [ ] Test that an Engineering user cannot get Finance content (RAG)
- [ ] Write JSON logs with a request ID that also appears in LangSmith (Python)
- [ ] Add a thumbs up/down endpoint linked to the trace (RAG)

Finished when: Two users ask the same question and get different results, and a test proves nothing leaks.

## Session 7: The web app

Give people a chat page, and give admins a page to switch models safely.

- [ ] Agree on the design with Claude: look, colors and main screens (React)
- [ ] Claude builds the React app with shadcn/ui and Cognito sign-in (React)
- [ ] Claude builds the chat page: streamed answers, clickable sources, thumbs up/down (React)
- [ ] Put Bedrock and one other engine behind the same interface (Python)
- [ ] Store the active engine and model in the database, and log who changed it (Python)
- [ ] Add admin-only endpoints, and test that other users are refused (Python)
- [ ] Claude builds the admin page: engine, model, latest score, cost and speed (React)
- [ ] Allow only models that passed the test set, with a fallback if one fails (RAG)
- [ ] Rebuild the index safely when the embedding model changes (RAG)
- [ ] Host the built UI on a private S3 bucket behind CloudFront (AWS)

Finished when: An admin switches the model on the page, the next answer uses it without a restart, and other users cannot.

## Session 8: Keeping it current

When the handbook changes, the index follows without a full rebuild.

- [ ] Detect new, changed and deleted pages from Git (RAG)
- [ ] Hash content so unchanged chunks are not embedded again (Python)
- [ ] Create an SQS queue with a dead-letter queue (AWS)
- [ ] Write a worker that can safely process the same message twice (Python)
- [ ] Remove deleted pages from search, and test it (RAG)
- [ ] Trigger the sync with EventBridge Scheduler (AWS)
- [ ] Send a broken message and find it in the dead-letter queue (AWS)

Finished when: An edited page gives a new answer and a deleted one disappears, with only those pages reprocessed.

## Session 9: Live on AWS

Run the whole system in the cloud, with a dashboard and alerts.

- [ ] Move configuration into typed settings with no secrets in code (Python)
- [ ] Build a small non-root Docker image (Python)
- [ ] Draw the network: public load balancer, private app and database (AWS)
- [ ] Review the cost estimate, then apply the Terraform (AWS)
- [ ] Push to ECR and run the API and worker on Fargate (AWS)
- [ ] Serve the UI and API from one CloudFront address over HTTPS (AWS)
- [ ] Send OpenTelemetry traces and metrics to CloudWatch (AWS)
- [ ] Build one dashboard and three alarms: errors, slowness, queue age (AWS)
- [ ] Run the test set against the live app and compare with local (RAG)
- [ ] Destroy everything and bring it back with one command (AWS)

Finished when: You ask a question at a public HTTPS address, and an alarm reaches you when you break something.

## Session 10: Automatic releases

Every change is tested, scored and shipped the same way.

- [ ] Add Ruff, a type checker and pytest to GitHub Actions (Python)
- [ ] Build, check and deploy the React app in the same pipeline (React)
- [ ] Let GitHub assume a narrow IAM role through OIDC (AWS)
- [ ] Run a small, fast test set on every pull request (RAG)
- [ ] Set score limits that allow for normal variation (RAG)
- [ ] Open a PR with a worse prompt and watch it get blocked (RAG)
- [ ] Deploy on merge, and roll back automatically on failure (AWS)

Finished when: A bad prompt is blocked by its score, and a good change reaches AWS with no manual steps.

## Session 11: Scale it and break it

Find the limits, fix the worst one, and practice handling failures.

- [ ] Load-test the API and find the first thing that breaks (Python)
- [ ] Grow the index with synthetic chunks and tune the HNSW index (RAG)
- [ ] Cache safely, without sharing answers across permissions (RAG)
- [ ] Add auto scaling and repeat the load test (AWS)
- [ ] Score a sample of live answers automatically (RAG)
- [ ] Solve three planted failures using only the dashboards (AWS)
- [ ] Work out the cost per 1,000 questions and tear everything down (AWS)

Finished when: You can state your limits, cost per question and slowest step, with evidence for each.

## My notes

None yet.

## Parked for later

Nothing yet.
