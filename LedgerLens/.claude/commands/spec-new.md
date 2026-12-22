---
description: Interview me, then draft a new feature spec from the template (no code)
argument-hint: <ID> <short title>   e.g. LL-GW-003 per-tenant token bucket
---

Create a new feature spec for: $ARGUMENTS

Rules:
1. Read `specs/00-constitution.md`, `specs/01-product-spec.md`, `specs/02-architecture-plan.md`, `specs/BACKLOG.md` and `specs/_TEMPLATE.md` first.
2. Check the ID follows `LL-<AREA>-<NNN>` and does not already exist.
3. Interview me: ask at most 5 questions at a time, only about intent and behavior (the WHAT and WHY), not implementation. Skip anything already answered in the existing docs.
4. Then write `specs/features/<ID>-<kebab-title>.md` using the template. Every section must be filled or marked "n/a: reason".
5. Behavior must be written as Given / When / Then. Every acceptance test (AT-n) must say how it is verified: unit, integration, or manual.
6. Include failure modes, telemetry, a break-it exercise and 3 teach-back questions.
7. Set `Status: Draft`. Add or update the row in `specs/BACKLOG.md`.
8. Do NOT write any implementation code. End by suggesting I run `/spec-review <ID>`.
