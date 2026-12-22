# LL-OBS-001: Traces (OpenTelemetry to Jaeger)

Status: Draft
Level: Medium
Release: v0.1
Depends on: LL-PLT-002 (Shipped), LL-GW-002 (Shipped)
Estimate: 1.5 hours

## 1. Why
A trace shows where one request spent its time and which provider attempts happened. It is the first thing to open when something is slow or wrong.

## 2. Concepts to learn first
- Trace, span, parent/child, attributes, status.
- OTLP and the OTel Collector as a hub between app and backends.
- Why prompt text must not be recorded by default.
- `/teach` topics: "traces vs metrics vs logs", "OpenTelemetry basics".

## 3. Scope
- Add Jaeger (all-in-one) to the compose file with a `mem_limit` (suggested 256m), UI on 16686.
- Collector pipeline: traces from the OTLP receiver to Jaeger (OTLP) and to the `debug` exporter (use the current exporter name; verify in docs).
- App instrumentation: OTel SDK with OTLP exporter, FastAPI and httpx instrumentation. Service name `ledgerlens-api`.
- Spans: `gateway.request` (server span) and one child `provider.call` per attempt, with attributes `ll.route`, `ll.provider`, `ll.attempt`, `ll.outcome`, `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`. A failed attempt has error status.
- Response header `X-LL-Trace-Id`; trace id also added to the structured log line.
- Env switch `LL_TRACE_PROMPTS` (default false). When false, no message content appears in any span.

## 4. Non-goals
Metrics (LL-OBS-002), alerts (LL-OBS-003), sampling strategy, Langfuse.

## 5. Behavior
- B1. Given a successful gateway call, then Jaeger shows a trace with `gateway.request` and one `provider.call` child.
- B2. Given a fallback (primary fails, secondary serves), then the trace has two `provider.call` spans, the first with error status and `ll.outcome=error`, the second `ok`.
- B3. Given `LL_TRACE_PROMPTS=false`, then no span attribute contains message text.
- B4. The `X-LL-Trace-Id` header matches the trace in Jaeger.

## 6. Interfaces
Env: `OTEL_EXPORTER_OTLP_ENDPOINT`, `OTEL_SERVICE_NAME`, `LL_TRACE_PROMPTS`. Jaeger UI: `localhost:16686`. New deps: `opentelemetry-sdk`, `opentelemetry-exporter-otlp`, `opentelemetry-instrumentation-fastapi`, `opentelemetry-instrumentation-httpx`.

## 7. Acceptance tests
| ID | Test | Verified by |
|---|---|---|
| AT-1 | With an in-memory span exporter, one call yields the expected span names, parent/child links and attributes | unit |
| AT-2 | A fallback scenario yields two `provider.call` spans with the right statuses | unit |
| AT-3 | With a distinctive string in the prompt and `LL_TRACE_PROMPTS=false`, no span attribute contains it | unit |
| AT-4 | Jaeger API `GET /api/traces?service=ledgerlens-api` returns the trace after a real call | integration |
| AT-5 | `X-LL-Trace-Id` equals the trace id found in Jaeger | integration |
| AT-6 | Trace screenshot saved to `docs/learning/` showing a fallback with both attempts | manual |

## 8. Failure modes and pitfalls
| Failure | Expected behavior |
|---|---|
| Collector or Jaeger down | The app keeps serving; exporter failures must never break requests |
| High-cardinality or sensitive attributes | Only the allowlisted attributes from the architecture plan |
| Prompts captured by accident | AT-3 guards this |

## 9. Telemetry and alerts
This slice is the telemetry. No alerts yet.

## 10. Break-it exercise
Stop the Collector container and send requests. Confirm the API still answers normally. Restart it and confirm new traces appear. Explain what happened to the spans created while it was down.

## 11. Teach-back questions
1. What is the difference between a trace and a span?
2. Why does the Collector sit between the app and Jaeger?
3. Why is prompt text off by default in traces?

## 12. Open questions
- OQ-1: Confirm current OTel GenAI semantic-convention attribute names before finalizing (they are experimental). Record changes in the change log.

## 13. Change log
| Date | Change | Reason |
|---|---|---|
| (initial) | Draft | scaffold |
