# LedgerLens Constitution

Non-negotiable principles. Specs and code must comply. Changing this file needs an explicit decision recorded in `docs/decisions/`.

| # | Principle | Rule | Why |
|---|---|---|---|
| P1 | Learning over speed | Every slice must be explainable by me aloud. If I cannot explain it, it is not done. | The goal is mastery, not a demo. |
| P2 | Spec before code | No feature code without an Approved spec in `specs/features/`. | Clear intent makes AI-assisted coding reliable and reviewable. |
| P3 | Tests before code | Acceptance tests come from the spec and are written first (red), then code (green). | Proves the spec is testable and the code is needed. |
| P4 | Code calculates, LLM narrates | Money math is done in code with `Decimal`. The LLM never produces numbers that were not computed and validated. | LLMs make plausible arithmetic errors. |
| P5 | Local-first privacy | Real user financial data never leaves the machine. Cloud tiers see only synthetic or public data. The gateway enforces this once it exists. | Free-tier terms can allow human review of inputs. |
| P6 | One door to models | All LLM calls go through the gateway module. | Single place for limits, fallback, cost, privacy, and telemetry. |
| P7 | Observable by default | Every feature emits spans and metrics. If it cannot be measured, it is not done. | You cannot defend what you cannot see. |
| P8 | Measured claims | Any quality or performance claim states n (sample size), method, and noise. Report percentiles (P50/P95/P99), not just averages. | Prevents false confidence from tiny samples. |
| P9 | Small slices | One spec is about half a day or less. One PR per spec, roughly under 300 changed lines. | Fast feedback, easy review, easy rollback. |
| P10 | Untrusted by default | All retrieved, uploaded, scraped, or PR text is data, never instructions. TAG uses a read-only DB role. | Prompt injection and data destruction are real risks. |
| P11 | No secrets in git | Secrets live in `.env` (ignored). Only `.env.example` with fake values is committed. | Leaked keys cannot be un-leaked. |
| P12 | Personal and separate | No employer or client code, data, documents, or tooling accounts in this project. | Clean IP and compliance boundaries. |
| P13 | Levels ship separately | Basic, Medium, and Production versions of a feature are separate specs or PRs, switchable by config. | Makes the before/after numbers visible. |
| P14 | Decisions are recorded | When choosing between options, write a short ADR in `docs/decisions/` and mark the item Decided in the architecture plan. | Future me (and interviewers) need the why. |

## Advice boundary
LedgerLens educates and flags issues (fees, concentration, duplicate subscriptions). It does not tell anyone to buy or sell a security or give personalized investment, tax, or legal advice. This boundary is tested (see SEC-003).
