# LL-GW-001: Gateway proxy with a single provider (Ollama adapter)

Status: Draft
Level: Basic
Release: v0.1
Depends on: LL-PLT-001 (Shipped)
Estimate: 2 hours

## 1. Why
Constitution P6: all model calls go through one door. This slice creates the door, with one provider behind it, so later slices (fallback, limits, cache, privacy, telemetry) have a place to plug in.

## 2. Concepts to learn first
- Tokens and the context window; why a silently truncated prompt is dangerous (`num_ctx`).
- Adapter pattern: the gateway speaks an OpenAI-style API to clients, and an adapter translates to Ollama's native `/api/chat`.
- Async HTTP with timeouts (connect vs read), and one shared HTTP client for the app lifetime.
- `/teach` topics: "context window truncation", "timeouts: connect vs read".

## 3. Scope
- `POST /v1/chat/completions`, an OpenAI-style subset. Request fields: `model` (optional, defaults from config), `messages` (required list of `{role, content}`), `temperature`, `seed`, `max_tokens`, `stream` (must be false or absent).
- Provider abstraction with one implementation, `ollama`, calling `POST {base_url}/api/chat` with `stream: false` and `options` set from config and request: `num_ctx` (always set explicitly), `temperature`, `seed`, `num_predict`.
- Config file `config/providers.yaml`: name, type, base_url, model, `num_ctx`, timeouts (`connect_s`, `read_s`), `locality: local`.
- Response in OpenAI shape: `id`, `object: "chat.completion"`, `model`, `choices[0].message`, `finish_reason`, and `usage` (`prompt_tokens`, `completion_tokens`, `total_tokens`) mapped from Ollama's `prompt_eval_count` and `eval_count`.
- Response headers: `X-LL-Request-Id`, `X-LL-Provider`, `X-LL-Model`.
- Structured log line per request: request id, provider, model, status, duration, token counts. **Never log message content.**

## 4. Non-goals
Streaming, fallback, retries, rate limits, auth, caching, privacy routing, telemetry spans and metrics (LL-OBS-001/002), tool calling.

## 5. Behavior
- B1. Given a valid request and a healthy provider, when I POST, then I get 200 with an OpenAI-shaped body and the three `X-LL-*` headers.
- B2. Given the provider does not answer within `read_s`, then the gateway returns 504 with `{"error": {"type": "provider_timeout", "message": "...", "request_id": "..."}}`.
- B3. Given the provider returns a 5xx, then the gateway returns 502 with error type `provider_error`.
- B4. Given the provider is unreachable, then 502 with error type `provider_unreachable`.
- B5. Given a request without `messages`, or with `stream: true`, then 422 and the provider is never called.
- B6. Every outbound provider request includes `options.num_ctx` from config.

## 6. Interfaces
Error body shape (all errors): `{"error": {"type": str, "message": str, "request_id": str}}`. Config keys as in Scope. Suggested module layout (not binding): `ledgerlens/gateway/{schemas,config,router}.py` and `gateway/providers/{base,ollama}.py`.

## 7. Acceptance tests
| ID | Test | Verified by |
|---|---|---|
| AT-1 | Happy path with a fake provider transport returns the OpenAI shape and all three headers | unit |
| AT-2 | Provider read timeout gives 504 and the error body includes the request id | unit |
| AT-3 | Provider 500 gives 502 `provider_error` | unit |
| AT-4 | `usage` is mapped from `prompt_eval_count` and `eval_count` | unit |
| AT-5 | Outbound payload has `stream: false` and `options.num_ctx` equal to config | unit |
| AT-6 | Missing `messages` gives 422 and the fake provider records zero calls | unit |
| AT-7 | Log output for a request contains no message text (test with a distinctive secret string in the prompt) | unit |
| AT-8 | With real Ollama, `curl` a one-line question and get an answer; repeat 10 times and compute P50 and P95 with `labs/day0/kata_percentiles.py` (copy the timings in); record the result in the learning log | manual |

## 8. Failure modes and pitfalls
| Failure | Expected behavior |
|---|---|
| Prompt longer than `num_ctx` | Silent truncation is the danger. Log a warning when `prompt_tokens` is within 5% of `num_ctx`. Truncation handling proper arrives with RAG. |
| Blocking HTTP call in an async endpoint | Forbidden: use an async client |
| New HTTP client per request | Forbidden: one shared client, created and closed in the app lifespan |
| Prompts in logs | Forbidden (P10, privacy) |

## 9. Telemetry and alerts
Structured logs only in this slice. Spans arrive in LL-OBS-001 and metrics in LL-OBS-002; do not add them here.

## 10. Break-it exercise
Set `read_s` to 1 and ask a long question. Confirm the 504 and that the Ollama model keeps running in the background. Explain why the gateway cannot cancel work the provider has already started.

## 11. Teach-back questions
1. What does `num_ctx` control, and what goes wrong if it is too small?
2. Why return 504 for a timeout but 502 for a provider error?
3. Why must the gateway never log message content?

## 12. Open questions
- OQ-1: Qwen3 models can emit "thinking" text. Check the installed Ollama version's behavior and decide whether to pass `think: false` via config. Record the decision in the change log.
- OQ-2: Confirm the exact model tags available locally (`ollama list`).

## 13. Change log
| Date | Change | Reason |
|---|---|---|
| (initial) | Draft | scaffold |
