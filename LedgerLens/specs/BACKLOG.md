# Backlog

Statuses: Idea, Draft, Approved, Implemented, Shipped. "Spec" means a file exists in `specs/features/`.
Each release must be demoable on its own (see the Demo column). Must-ship slices come before bonus slices. If a day overruns, drop the bonus.

| ID | Title | Release | Level | Status | Spec |
|---|---|---|---|---|---|
| LL-PLT-001 | Repo skeleton, tooling, /health | v0.1 | Basic | Draft | yes |
| LL-CI-001 | CI: lint, format, test, lint artifact | v0.1 | Basic | Draft | yes |
| LL-PLT-002 | Compose spine (Postgres, Redis, OTel, Prometheus, Grafana) | v0.1 | Basic | Draft | yes |
| LL-GW-001 | Gateway proxy, single provider (Ollama adapter) | v0.1 | Basic | Draft | yes |
| LL-GW-002 | Fallback chain and mock provider with fault injection | v0.1 | Medium | Draft | yes |
| LL-OBS-001 | Traces (OTel to Jaeger) | v0.1 | Medium | Draft | yes |
| LL-OBS-002 | Metrics and Grafana dashboard | v0.1 | Medium | Draft | yes |
| LL-PLT-003 | Lab console shell and page template (bonus) | v0.1 | Basic | Idea | no |
| LL-ING-001 | Statement generator (CSV to PDF layouts A/B/C) | v0.2 | Basic | Idea | no |
| LL-ING-002 | PDF parser, layout A | v0.2 | Basic | Idea | no |
| LL-ING-003 | Parsers for layouts B and C | v0.2 | Medium | Idea | no |
| LL-ING-004 | Reconciliation and quarantine | v0.2 | Medium | Idea | no |
| LL-CAT-001 | Categorization baseline | v0.2 | Basic | Idea | no |
| LL-CAT-002 | Few-shot categorization with merchant cache | v0.2 | Medium | Idea | no |
| LL-CAT-003 | Categorization golden set and metrics | v0.2 | Medium | Idea | no |
| LL-RAG-001 | Dense retrieval (Chroma) | v0.3 | Basic | Idea | no |
| LL-RAG-002 | BM25 and RRF fusion | v0.3 | Medium | Idea | no |
| LL-RAG-003 | Cross-encoder reranker | v0.3 | Medium | Idea | no |
| LL-RAG-004 | Source grounding: verified citations | v0.3 | Production | Idea | no |
| LL-RAG-005 | Abstention when evidence is weak | v0.3 | Production | Idea | no |
| LL-TAG-001 | NL to SQL on transactions | v0.4 | Basic | Idea | no |
| LL-TAG-002 | Read-only role, row and time limits | v0.4 | Production | Idea | no |
| LL-TAG-003 | Number validator | v0.4 | Production | Idea | no |
| LL-SEC-001 | PII redaction | v0.4 | Medium | Idea | no |
| LL-SEC-002 | Injection test suite | v0.4 | Production | Idea | no |
| LL-SEC-003 | Advice-boundary tests | v0.4 | Production | Idea | no |
| LL-GW-003 | Per-tenant token bucket (Redis Lua) | v0.4 | Production | Idea | no |
| LL-GW-004 | Circuit breaker | v0.4 | Production | Idea | no |
| LL-GW-005 | Privacy-tiered routing | v0.4 | Production | Idea | no |
| LL-GW-006 | Exact-match cache (bonus) | v0.4 | Medium | Idea | no |
| LL-AGT-001 | Tools (KB search, SQL, calculator) | v0.5 | Medium | Idea | no |
| LL-AGT-002 | LangGraph agent | v0.5 | Medium | Idea | no |
| LL-AGT-003 | Checkpoint and resume | v0.5 | Production | Idea | no |
| LL-ING-005 | Celery async ingestion with idempotency keys | v0.5 | Production | Idea | no |
| LL-OBS-003 | Alert rules and Alertmanager | v0.5 | Production | Idea | no |
| LL-EVAL-001 | Eval runner, versioned golden sets | v0.6 | Medium | Idea | no |
| LL-EVAL-002 | Baseline compare, paired comparison, noise floor | v0.6 | Production | Idea | no |
| LL-EVAL-003 | CI regression gate | v0.6 | Production | Idea | no |
| LL-EVAL-004 | Nightly drift run | v0.6 | Production | Idea | no |
| LL-FB-001 | Thumbs and reason codes | v0.6 | Medium | Idea | no |
| LL-FB-002 | Feedback feeds the golden set | v0.6 | Production | Idea | no |
| LL-MCP-001 | MCP server (stdio): read lint report | v0.7 | Basic | Idea | no |
| LL-MCP-002 | PR comment upsert and inline review comments | v0.7 | Medium | Idea | no |
| LL-MCP-003 | Post eval report to PR | v0.7 | Medium | Idea | no |
| LL-MCP-004 | MCP hardening: scoping, injection handling, audit | v0.7 | Production | Idea | no |
| LL-DOC-001 | RFC.md and FIELD_TO_CORE.md | v0.7 | n/a | Idea | no |
| LL-REC-001 | Content-based recommender | stretch | Medium | Idea | no |
| LL-GW-007 | Semantic cache | stretch | Production | Idea | no |
| LL-AGT-004 | Multi-agent split | stretch | Medium | Idea | no |
| LL-FT-001 | MLX LoRA categorizer | stretch | Medium | Idea | no |

## Release demos
| Release | Demo |
|---|---|
| v0.1 | Kill provider A and watch the fallback on the Grafana dashboard |
| v0.2 | Three PDF layouts yield identical tables, with an F1 table for categorization |
| v0.3 | Dense vs hybrid vs reranked table, plus a verified citation |
| v0.4 | Destructive SQL blocked, poisoned PDF fails to hijack, burst throttled |
| v0.5 | Kill a worker mid-run and the run resumes; an alert fires |
| v0.6 | A deliberately worse prompt fails the regression gate |
| v0.7 | A PR gets one bot comment with lint findings and the eval diff |
