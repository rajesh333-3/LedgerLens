# LL-OBS-002: Metrics and Grafana dashboard

Status: Draft
Level: Medium
Release: v0.1
Depends on: LL-OBS-001 (Shipped)
Estimate: 2 hours

## 1. Why
Traces explain one request. Metrics show the whole system over time: rate, errors, latency percentiles, fallbacks, tokens. This dashboard is the demo surface for the rest of the project.

## 2. Concepts to learn first
- Counter vs histogram; what a bucket is; how `histogram_quantile` estimates P50/P95/P99.
- Why averages hide tails (see `docs/learning/DAY0_PRIMER.md`).
- Label cardinality: why user IDs or prompts as labels can crash Prometheus.
- `/teach` topics: "percentiles and histograms", "metric cardinality".

## 3. Scope
- App metrics via the OTel SDK, exported over OTLP to the Collector, exposed by the Collector's Prometheus exporter (port 8889), scraped by Prometheus.
- Metrics (names as Prometheus will show them; verify the OTel-to-Prometheus name translation and adjust, recording the real names in the change log):
  - `ll_gateway_requests_total{route, provider, outcome}`
  - `ll_gateway_request_duration_seconds` histogram `{route, provider}` with buckets 0.1, 0.25, 0.5, 1, 2.5, 5, 10, 20, 40, 60
  - `ll_gateway_tokens_total{provider, direction}` (direction: input or output)
  - `ll_gateway_fallback_total{from_provider, to_provider, reason}`
- Prometheus scrape config for the Collector.
- Grafana dashboard provisioned from a JSON file in `infra/grafana/dashboards/` (no manual import), with panels: request rate by provider; error ratio; latency P50, P95 and P99 together on one panel; fallback rate; tokens per second.
- Starter PromQL (adjust to real names):
  - rate: `sum by (provider) (rate(ll_gateway_requests_total[1m]))`
  - error ratio: `sum(rate(ll_gateway_requests_total{outcome!="ok"}[5m])) / sum(rate(ll_gateway_requests_total[5m]))`
  - P95: `histogram_quantile(0.95, sum by (le) (rate(ll_gateway_request_duration_seconds_bucket[5m])))`

## 4. Non-goals
Alert rules (LL-OBS-003), RAG or agent metrics, per-tenant labels.

## 5. Behavior
- B1. Given N gateway calls, then `ll_gateway_requests_total` in Prometheus reflects N (summed across labels).
- B2. Given a fallback, then `ll_gateway_fallback_total` increments with the correct from, to and reason labels.
- B3. Given a fresh `docker compose up`, then the dashboard exists in Grafana without manual steps.
- B4. Metric labels are limited to the allowlist in the architecture plan.

## 6. Interfaces
Collector Prometheus exporter on `:8889`. Dashboard UID `ll-gateway`. Env unchanged from OBS-001.

## 7. Acceptance tests
| ID | Test | Verified by |
|---|---|---|
| AT-1 | After N calls, the counter value matches N in a Prometheus query | integration |
| AT-2 | Histogram has the specified bucket boundaries | unit |
| AT-3 | A test enumerates all emitted label names and asserts they are a subset of the allowlist | unit |
| AT-4 | Dashboard is present after a clean `make infra-up` with no manual import | manual |
| AT-5 | With the mock at 50% `error_500` as primary, the fallback panel rises within 30 seconds | manual |
| AT-6 | P50, P95 and P99 are shown on the same panel | manual |
| AT-7 | Screenshot of the dashboard during the fault saved to `docs/learning/` | manual |

## 8. Failure modes and pitfalls
| Failure | Expected behavior |
|---|---|
| Default histogram buckets (built for milliseconds) | Custom buckets from 0.1 s to 60 s |
| High-cardinality labels | AT-3 guards the allowlist |
| Dashboard drift from manual edits | The JSON in git is the source of truth; edit, export, commit |
| PromQL written against names that do not exist | Verify actual names in Prometheus first, then write panels |

## 9. Telemetry and alerts
This is the telemetry. The alert rules that read these metrics are LL-OBS-003.

## 10. Break-it exercise
Add `request_id` as a label in a scratch branch, send 500 requests, and watch the number of Prometheus series grow. Remove it. Explain in one sentence why that label is forbidden.

## 11. Teach-back questions
1. Why do we report P50, P95 and P99 instead of the average?
2. What is a histogram bucket, and why did we change the default buckets?
3. Why must `request_id` never be a metric label?

## 12. Open questions
- OQ-1: Record the final Prometheus metric names after checking OTel-to-Prometheus translation.

## 13. Change log
| Date | Change | Reason |
|---|---|---|
| (initial) | Draft | scaffold |
