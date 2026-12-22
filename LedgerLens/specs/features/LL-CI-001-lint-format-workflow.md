# LL-CI-001: CI workflow (lint, format, test, lint artifact)

Status: Draft
Level: Basic
Release: v0.1
Depends on: LL-PLT-001 (Shipped)
Estimate: 45 minutes

## 1. Why
Every later spec relies on a green pipeline. This also produces a machine-readable lint report that the MCP server will read in LL-MCP-001.

## 2. Concepts to learn first
- GitHub Actions: workflow, job, step, runner, artifact.
- `pull_request` vs `pull_request_target` (the second runs with repository secrets and is dangerous with untrusted code).
- Least-privilege `permissions:` for the workflow token.

## 3. Scope
`.github/workflows/ci.yml` that, on every pull request and on pushes to `main`:
1. checks out the code, installs uv and the project;
2. runs `ruff check . --output-format=json` into `ruff-report.json` (this step must not fail the job on its own);
3. uploads `ruff-report.json` as an artifact, always (even when later steps fail);
4. runs `ruff check .`, `ruff format --check .` and `pytest -q`, failing the job on any problem.

Also: workflow-level `permissions: contents: read`; a `concurrency` group that cancels superseded runs; use the current major versions of official actions (verify) .

## 4. Non-goals
Eval jobs (LL-EVAL-003), deploys, caching tuning, matrix builds, PR comments (LL-MCP-002).

## 5. Behavior
- B1. Given a PR with clean code, when CI runs, then the job is green and the artifact exists with an empty findings list.
- B2. Given a PR with an unused import, when CI runs, then the job fails, and the artifact contains a finding for rule F401 with file and line.
- B3. Given the workflow file, then it declares only `contents: read` and uses the `pull_request` trigger, never `pull_request_target`.

## 6. Interfaces
Artifact name: `ruff-report`. File: `ruff-report.json` (ruff JSON output: a list of findings with `code`, `message`, `filename`, `location.row`).

## 7. Acceptance tests
| ID | Test | Verified by |
|---|---|---|
| AT-1 | Clean PR is green and the artifact is present | manual (GitHub UI) |
| AT-2 | PR with `import os` unused fails CI, artifact lists F401 with correct file and line | manual |
| AT-3 | Workflow permissions are `contents: read` only | manual review |
| AT-4 | A formatting-only violation (`ruff format --check`) fails CI | manual |
| AT-5 | Branch protection requires the CI check before merge (GitHub settings) | manual |

## 8. Failure modes and pitfalls
| Failure | Expected behavior |
|---|---|
| Lint step fails before artifact upload | Upload step uses `if: always()` so the report still exists |
| Using `pull_request_target` with a checkout of PR code | Forbidden by B3 |
| Unpinned third-party actions | Using official major-version tags is acceptable for now; pinning by commit SHA is a later hardening note |

## 9. Telemetry and alerts
n/a: CI status is the signal.

## 10. Break-it exercise
Open a PR that adds both an unused import and a badly formatted line. Confirm both checks fail and that the artifact still uploads.

## 11. Teach-back questions
1. Why is `pull_request_target` risky, and what does `contents: read` protect against?
2. Why do we upload the lint report even when the job fails?
3. What is the difference between a CI check passing and a branch being protected?

## 12. Open questions
- OQ-1: Confirm the personal GitHub repository exists and is private (needed for later self-hosted runner use).

## 13. Change log
| Date | Change | Reason |
|---|---|---|
| (initial) | Draft | scaffold |
