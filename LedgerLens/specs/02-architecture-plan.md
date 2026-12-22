# LedgerLens: Architecture Plan

Legend: **Decided** = settled (change via ADR). **Proposed** = default to use unless I object. **Open** = must be resolved, usually by checking current docs, before the related spec is approved.

## Layers
```
Client (lab console, streaming chat UI, feedback)
   |
Feature modules: RAG | TAG | Insights | Agents (LangGraph + Celery) | Ingestion
   |
LLM Gateway (rate limit, fallback, cache, privacy routing, guardrails)
   |
Providers: Ollama (host) qwen3 8B | Ollama llama3.2 3B | mock provider (fault injection) | optional cloud (synthetic/public data only)

Cross-cutting: State and data (Postgres, Chroma, Redis, DuckDB)  |  Telemetry (OTel, Prometheus, Jaeger, Grafana, alerts)
```

## Components and ports (local)
| Component | Where | Port | Status |
|---|---|---|---|
| API (FastAPI) | host | 8000 | Decided |
| Ollama | host (native, uses Apple GPU) | 11434 | Decided |
| Mock provider | host | 9100 | Proposed |
| Postgres 16 | Docker | 5432 | Decided |
| Redis 7 | Docker | 6379 | Decided |
| OTel Collector | Docker | 4317 (gRPC), 4318 (HTTP), 8889 (Prometheus exporter) | Decided |
| Prometheus | Docker | 9090 | Decided |
| Jaeger | Docker | 16686 | Proposed |
| Grafana | Docker | 3000 | Decided |
| Chroma | Docker (added in RAG specs) | 8001 | Proposed |
| Alertmanager | Docker (added in OBS-003) | 9093 | Proposed |

Docker Desktop is capped at 4 GB. Per-service `mem_limit` is set so the total stays under that. Only one large model is loaded at a time (`OLLAMA_MAX_LOADED_MODELS=1`).

## Technology decisions
| Decision | Status | Choice | Alternatives / notes |
|---|---|---|---|
| Language and API | Decided | Python 3.11+, FastAPI, Pydantic v2 | |
| Package manager | Proposed | uv | pip + venv |
| Local model serving | Decided | Ollama native on host | vLLM is not supported well on Apple silicon; study it on paper |
| Primary model | Proposed | `qwen3:8b` | Verify tag and tool-calling support in the Ollama library. Qwen3 "thinking" output needs handling (see GW-001 open question). |
| Fallback model | Proposed | `llama3.2:3b` (different family) | Verify tag |
| Embedder | Proposed | `nomic-embed-text` | bge-m3 class |
| Reranker | Proposed | bge-reranker class cross-encoder via sentence-transformers (`mps`) | Not served through Ollama |
| Vector store | Decided direction | Chroma for Basic/Medium, pgvector for Production | Qdrant. Chroma hybrid and sparse support: **Open**, verify in current docs. |
| Keyword search | Open | `rank_bm25` or Postgres full-text search | Decide in RAG-002 via ADR |
| Rank fusion | Decided | Reciprocal rank fusion (RRF), implemented by hand first | |
| TAG | Decided | Postgres with a read-only role, row and time limits | DuckDB for ingestion scratch work |
| Agents | Decided | LangGraph with Postgres checkpointer | |
| Async jobs | Decided | Celery with Redis | On macOS use threads or solo pool in dev. Temporal is the durable-execution upgrade path to study. |
| Observability | Decided | OTel SDK, Collector, Prometheus (metrics), Jaeger (traces), Grafana | Langfuse optional later for prompt-level UI. Follow OTel GenAI semantic conventions where practical (they are experimental; verify). |
| Evals | Proposed | Own runner and comparator, Ragas or DeepEval for metric definitions | |
| CI | Decided | GitHub Actions on a personal repo | |
| Tier-2 evals | Proposed | Self-hosted runner on the Mac, private repo only | Or run locally and commit the results file |
| UI | Proposed | Streamlit multipage console over FastAPI | React if faster for me |
| MCP server | Proposed | Python MCP SDK, stdio first, remote transport later | GitHub also ships an official MCP server; compare |
| Cloud judge | Proposed | Free-tier cloud model for spot-check calibration only | Terms permit human review and training use on unpaid tiers and forbid building competing models. Synthetic/public data only. |

## Privacy routing (enforced in the gateway, from GW-005)
Data classes: `public`, `synthetic`, `user_private`. Providers declare `locality: local | cloud`. A request tagged `user_private` may only be served by `local` providers. If none are healthy, return an error, never fall through to cloud.

## Telemetry conventions
| Item | Convention |
|---|---|
| Service name | `ledgerlens-api` |
| Metric prefix | `ll_` (example: `ll_gateway_requests_total`) |
| Allowed metric labels | `route`, `provider`, `model`, `outcome`, `reason`, `direction`, `feature`, `level`. **Never** user IDs, request IDs, or prompt text. |
| Latency buckets (seconds) | 0.1, 0.25, 0.5, 1, 2.5, 5, 10, 20, 40, 60 |
| Span names | `gateway.request`, `provider.call`, `rag.retrieve`, `rag.rerank`, `tag.sql`, `agent.step` |
| Span attributes | `ll.route`, `ll.provider`, `ll.attempt`, `ll.outcome`, `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens` |
| Prompt capture | Off by default (`LL_TRACE_PROMPTS=false`) |
| Request correlation | `X-LL-Request-Id` and `X-LL-Trace-Id` response headers |

## Levels as configuration
`LL_LEVEL_<FEATURE>=basic|medium|production`. The same endpoint serves all levels so the console can compare them on the same query.

## Repo layout (target)
```
CLAUDE.md  START_HERE.md  Makefile  pyproject.toml  CHANGELOG.md
specs/ docs/ labs/ evals/ tests/
src/ledgerlens/{main.py, gateway/, rag/, tag/, agents/, ingestion/, console/}
tools/{mock_provider.py, ...}   config/{providers.yaml, routes.yaml}
infra/{docker-compose.yml, otel-collector.yaml, prometheus.yml, grafana/}
.github/workflows/ci.yml
```
