---
description: Run the definition-of-done checklist and prepare the slice for merge
argument-hint: <ID>   e.g. LL-PLT-001
---

Ship: $ARGUMENTS

Verify each item with evidence (command output or file reference), and show the result as a checklist table:

| Check | Evidence |
|---|---|
| Spec Approved, level declared | |
| Acceptance tests written first and all passing | |
| `make check` green | |
| Telemetry emitted (or spec says n/a with reason) | |
| Eval or golden-set cases added (or n/a with reason) | |
| Break-it exercise scripted and run | |
| Concept notes or console page updated (if it exists) | |
| `.env.example` updated if config changed; no secrets committed | |
| No scope beyond the spec | |

Then:
1. If anything fails, stop and list what is missing.
2. If all pass: show `git status` and `git diff --stat`, propose the commit message (`<type>(<ID>): summary`), and add a line to `CHANGELOG.md` (create it if missing).
3. Set the spec `Status: Shipped` only after I confirm the PR is merged and CI is green. Update `specs/BACKLOG.md`.
4. Write a 3-line demo script I can read aloud: what to run, what to look at, what it proves.
5. Remind me to add an entry to `docs/learning/LEARNING_LOG.md`: my prediction, the result, one surprise, and my 2-minute teach-back.
