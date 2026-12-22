# LL-PLT-001: Repo skeleton, tooling and /health

Status: Draft
Level: Basic
Release: v0.1
Depends on: none
Estimate: 1 hour

## 1. Why
The smallest end-to-end slice. It sets up the Python project and quality tools, and lets me practise the full loop (spec, review, tests first, implement, ship) on something tiny before the real work starts.

## 2. Concepts to learn first
- What an ASGI app is, and what FastAPI and uvicorn each do.
- What a Pydantic model does for a response (shape and validation).
- Why tests are written before code (red, then green).
- What a linter (`ruff check`) vs a formatter (`ruff format`) does.
- `/teach` topics: "red green refactor", "src layout in Python".

## 3. Scope
- `pyproject.toml` with project `ledgerlens`, Python >= 3.11. Runtime deps: fastapi, uvicorn[standard], pydantic>=2, pydantic-settings. Dev deps: pytest, httpx, ruff.
- Package `src/ledgerlens/` with `__init__.py` exposing `__version__`.
- `src/ledgerlens/main.py` with `create_app()` and a module-level `app`.
- `GET /health`.
- `tests/test_health.py`.
- `Makefile` with the targets listed in Interfaces.
- Ruff configuration inside `pyproject.toml` (line length 100; rule sets E, F, I, UP, B).

## 4. Non-goals
Docker, databases, LLM calls, CI (that is LL-CI-001), logging and telemetry (LL-OBS-001).

## 5. Behavior
- B1. Given the app is running, when a client sends `GET /health`, then it returns HTTP 200 with JSON `{"status": "ok", "service": "ledgerlens", "version": "<__version__>"}`.
- B2. Given a clean checkout, when I run `make check`, then it runs lint, format check and tests, and exits 0.
- B3. Given a file with an unused import, when I run `make lint`, then it exits non-zero and reports rule F401.

## 6. Interfaces
Makefile targets:
| Target | Does |
|---|---|
| `make install` | `uv sync` (installs runtime and dev deps) |
| `make run` | `uv run uvicorn ledgerlens.main:app --reload --port 8000` |
| `make test` | `uv run pytest -q` |
| `make lint` | `uv run ruff check .` |
| `make format` | `uv run ruff format .` |
| `make check` | lint, then `uv run ruff format --check .`, then test |

Response model: a Pydantic class `HealthResponse` with fields `status`, `service`, `version`.

## 7. Acceptance tests
| ID | Test | Verified by |
|---|---|---|
| AT-1 | `GET /health` returns 200 and exactly the keys `status`, `service`, `version` | unit |
| AT-2 | `version` equals `ledgerlens.__version__` | unit |
| AT-3 | `make check` exits 0 on a clean checkout | manual |
| AT-4 | Adding `import os` (unused) makes `make lint` fail with F401; removing it makes it pass | manual |
| AT-5 | `make run`, then `curl localhost:8000/health` returns the JSON, and `localhost:8000/docs` loads | manual |

## 8. Failure modes and pitfalls
| Failure | Expected behavior |
|---|---|
| Package not importable in tests (src layout not installed) | Fix by installing the project in editable mode via `uv sync`; do not hack `sys.path` |
| Version defined in two places | One source of truth for the version string |
| Port 8000 in use | `make run` fails loudly; document the `--port` override |

## 9. Telemetry and alerts
n/a: telemetry arrives in LL-OBS-001.

## 10. Break-it exercise
Rename the response key `status` to `state` in the code only. Watch AT-1 fail (red). Revert it. Then rename it in the test too and note why changing behavior needs a spec change first.

## 11. Teach-back questions
1. What is the difference between a linter and a formatter, and why run both in CI?
2. Why did we write the failing test before the endpoint?
3. What would break for clients if `version` were missing, and which test catches it?

## 12. Open questions
None.

## 13. Change log
| Date | Change | Reason |
|---|---|---|
| (initial) | Draft | scaffold |
