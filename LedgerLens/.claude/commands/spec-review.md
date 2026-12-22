---
description: Critique a spec for ambiguity, gaps and scope creep, then help me approve it
argument-hint: <ID>   e.g. LL-PLT-001
---

Review the spec for: $ARGUMENTS

1. Read the constitution, the architecture plan and `specs/features/$ARGUMENTS-*.md`.
2. Produce a findings table with columns: # | Severity (blocker / should-fix / nit) | Section | Finding | Suggested fix. Check each of these:
   - Can every Given/When/Then sentence be turned into a test? Flag vague words (fast, robust, secure, scalable) with no number.
   - Is each acceptance test verifiable, and does it say how?
   - Are failure modes covered (timeouts, bad input, dependency down)?
   - Does it emit telemetry, and could I see the behavior on a dashboard or in logs?
   - Is anything out of scope sneaking in? Are non-goals explicit?
   - Do dependencies exist and are they Shipped?
   - Does it conflict with any constitution principle (P1..P14)?
   - Is it small enough (about half a day or less)?
3. Ask me the open questions, at most 5 at a time.
4. Propose concrete edits to the spec. Apply them only after I agree.
5. When I say "approve", set `Status: Approved`, add a line to the spec's change log with today's date, and update `specs/BACKLOG.md`.
6. Do NOT write implementation code.
