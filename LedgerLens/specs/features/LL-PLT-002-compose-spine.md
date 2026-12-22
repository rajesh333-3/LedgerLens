# LL-PLT-002: Compose spine (Postgres, Redis, OTel Collector, Prometheus, Grafana)

Status: Draft
Level: Basic
Release: v0.1
Depends on: LL-PLT-001 (Shipped)
Estimate: 1.5 hours

## 1. Why
Every later feature needs state, caching and telemetry infrastructure. Starting the spine first means every feature shows up on dashboards from day one.

## 2. Concepts to learn first
- Docker Compose services, volumes, healthchecks, memory limits.
- Why Ollama stays on the host (containers on macOS cannot use the Apple GPU).
- What each piece is for: Postgres (state), Redis (counters, cache, queue), OTel Collector (telemetry hub), Prometheus (metrics store), Grafana (dashboards).

## 3. Scope
- `infra/docker-compose.yml` with services: `postgres:16`, `redis:7`, OTel Collector (contrib image), `prometheus`, `grafana`.
- Config files: `infra/otel-collector.yaml` (OTLP receiver, `debug` exporter for now), `infra/prometheus.yml` (scrape Prometheus itself only), `infra/grafana/provisioning/datasources/prometheus.yml`.
- Credentials from `.env`, never inline.
- Named volumes for Postgres, Prometheus, Grafana.
- `mem_limit` per service. Suggested: postgres 256m, redis 128m, collector 256m, prometheus 512m, grafana 384m. Total must stay under 4 GB including the later additions.
- Healthchecks on postgres, redis, prometheus, grafana.
- API endpoint `GET /health/deps` that checks Postgres (`SELECT 1`) and Redis (`PING`), each with a 1 second timeout.
- Makefile targets `infra-up`, `infra-down`, `infra-ps`.

## 4. Non-goals
Jaeger (LL-OBS-001), Chroma (RAG specs), Alertmanager (LL-OBS-003), app containerization (the API runs on the host in dev), any schema or migrations.

## 5. Behavior
- B1. Given a fresh checkout and a populated `.env`, when I run `make infra-up`, then all services with healthchecks become healthy within 90 seconds.
- B2. Given infra is up, when I call `GET /health/deps`, then it returns 200 with `{"postgres": "ok", "redis": "ok"}`.
- B3. Given Redis is stopped, when I call `GET /health/deps`, then it returns 503 with `redis` marked `down` and `postgres` marked `ok`, within about 2 seconds.
- B4. Given infra is up, then Grafana at `localhost:3000` has a Prometheus datasource already provisioned and healthy.

## 6. Interfaces
Ports: 5432, 6379, 4317, 4318, 8889, 9090, 3000. Env vars: see `.env.example`. New runtime deps: `psycopg[binary]`, `redis`.

## 7. Acceptance tests
| ID | Test | Verified by |
|---|---|---|
| AT-1 | `docker compose ps` shows healthy for postgres, redis, prometheus, grafana | manual |
| AT-2 | `/health/deps` returns 200 and both dependencies ok | integration (marker `integration`) |
| AT-3 | Dependency checks are unit-tested with fakes: ok, down, and timeout cases | unit |
| AT-4 | Stopping Redis yields 503 with the right body (B3) | manual |
| AT-5 | Prometheus targets page shows Prometheus itself as UP | manual |
| AT-6 | Grafana "Connections > Data sources" shows Prometheus and "Test" succeeds | manual |
| AT-7 | `docker stats --no-stream` total at idle is under 2 GB | manual |
| AT-8 | No credentials appear in `docker-compose.yml`; `git grep` for the password value finds nothing | manual |

## 8. Failure modes and pitfalls
| Failure | Expected behavior |
|---|---|
| Docker Desktop memory cap too high or unset | Documented in `docs/DAY0_SETUP.md`; AT-7 reveals trouble |
| Port already in use | Compose fails loudly; document how to find the process |
| Dependency check hangs | The 1 second timeout guarantees a fast answer |
| Postgres data lost on `down` | Named volumes persist; `down -v` is documented as destructive |

## 9. Telemetry and alerts
n/a yet. Prometheus scraping of the app arrives in LL-OBS-002.

## 10. Break-it exercise
Set the Postgres password in `.env` to a different value than the one the volume was initialized with, and observe the failure. Explain why changing `.env` does not change an existing database.

## 11. Teach-back questions
1. Why does Ollama run on the host and not in Compose?
2. What does a healthcheck add over "the container is running"?
3. Why do we cap memory per service?

## 12. Open questions
- OQ-1: Pin image versions to specific tags (decide the tags when implementing, and record them in the change log).

## 13. Change log
| Date | Change | Reason |
|---|---|---|
| (initial) | Draft | scaffold |
