# LL-GW-002: Fallback chain and mock provider with fault injection

Status: Draft
Level: Medium
Release: v0.1
Depends on: LL-GW-001 (Shipped)
Estimate: 2 hours

## 1. Why
Providers fail: timeouts, 429s, 5xx errors. A gateway that falls back keeps the product up, but silent fallback can hide a quality drop, so every response says who served it. A mock provider lets me cause failures on demand and watch the system cope.

## 2. Concepts to learn first
- Which errors deserve a fallback (timeout, connection error, 5xx, 429) and which do not (4xx client errors).
- Per-provider timeout vs total deadline.
- Why fallback must be visible (headers, logs, later metrics).
- Fault injection: failing on purpose to prove resilience.
- `/teach` topics: "fallback vs retry", "retry storms".

## 3. Scope
- `config/routes.yaml`: a route `default` with an ordered provider list (example: `ollama-qwen3-8b`, `ollama-llama3-3b`, `mock-cloud`) and `total_deadline_s` (default 60).
- Gateway tries providers in order, applying the failure rules below.
- `tools/mock_provider.py`: a small FastAPI app on port 9100 that imitates Ollama's `/api/chat` response shape, plus `POST /admin/fault` with body `{"mode": "ok|error_500|rate_limit_429|slow|drop", "probability": 0..1, "delay_s": number}`.
- A provider entry of type `ollama` pointing at the mock (base_url `http://localhost:9100`, `locality: cloud` to rehearse privacy routing later).
- Response headers added: `X-LL-Served-By`, `X-LL-Attempts`, `X-LL-Fallback-Count`.
- Structured log event `gateway.fallback` for each hop: from, to, reason.

## 4. Non-goals
Retries on the same provider, circuit breaker (GW-004), token bucket (GW-003), privacy routing (GW-005), streaming.

## 5. Behavior
- B1. Given the first provider is healthy, then it serves the request and `X-LL-Fallback-Count` is 0.
- B2. Given the first provider times out, returns 5xx, returns 429, or refuses the connection, then the next provider is tried, and `X-LL-Served-By` names the provider that answered.
- B3. Given a provider returns another 4xx (such as 400), then there is no fallback and the client gets the error.
- B4. Given every provider fails, then 503 with `{"error": {"type": "all_providers_failed", "attempts": [{"provider": "...", "error": "..."}], "request_id": "..."}}`. Attempts must not contain URLs, keys, or message text.
- B5. Given the total deadline is exceeded, then stop trying and return 504 `deadline_exceeded`.
- B6. The mock provider honors `/admin/fault` modes exactly as named.

## 6. Interfaces
Headers: `X-LL-Served-By`, `X-LL-Attempts`, `X-LL-Fallback-Count`, plus the GW-001 headers. Config: `config/routes.yaml`. Tool: `python tools/mock_provider.py` (or a Makefile target `mock-up`).

## 7. Acceptance tests
| ID | Test | Verified by |
|---|---|---|
| AT-1 | Primary OK gives fallback count 0 | unit |
| AT-2 | Primary 500 gives served-by secondary and fallback count 1 | unit |
| AT-3 | Primary 429 falls back | unit |
| AT-4 | Primary 400 does not fall back | unit |
| AT-5 | All fail gives 503 with an attempts list that leaks no URL or message text | unit |
| AT-6 | Slow primary beyond its read timeout falls back within the total deadline | unit |
| AT-7 | Total deadline exceeded gives 504 `deadline_exceeded` | unit |
| AT-8 | Mock provider fault modes behave as specified | unit |
| AT-9 | With real Ollama primary and the mock as fallback: stop Ollama and confirm the mock serves, with correct headers | manual |

## 8. Failure modes and pitfalls
| Failure | Expected behavior |
|---|---|
| Falling back on client errors | Prevented by B3; otherwise one bad request would hit every provider |
| Retry storms | No same-provider retries in this slice, and the deadline bounds total work |
| Silent quality drop | Always expose `X-LL-Served-By`; alerts on fallback rate come in LL-OBS-003 |
| Leaking internals in errors | AT-5 |

## 9. Telemetry and alerts
Log events now. Fallback counters and the "fallback overuse" alert arrive in LL-OBS-002 and LL-OBS-003.

## 10. Break-it exercise
Set the mock to `error_500` at probability 0.5 and make it the primary. Send 20 requests and count fallbacks. Does the count match your expectation of roughly 10? Explain any difference (sample size, randomness).

## 11. Teach-back questions
1. Why do we fall back on 429 and 5xx but not on 400?
2. What is the difference between a per-provider timeout and a total deadline, and why have both?
3. What is the risk of a fallback that nobody notices?

## 12. Open questions
None.

## 13. Change log
| Date | Change | Reason |
|---|---|---|
| (initial) | Draft | scaffold |
