---
description: Implement an Approved spec test-first, with a concept brief and a plan I approve
argument-hint: <ID>   e.g. LL-PLT-001
---

Implement: $ARGUMENTS

Preconditions (stop and tell me if any fail): the spec exists with `Status: Approved`; every spec listed under "Depends on" is Shipped; I am on a branch named `feat/<ID>-<name>` (create it if not).

Steps, in order. Do not skip ahead:
1. **Restate** the spec in at most 5 lines. List assumptions and open questions. Wait for my answers.
2. **Concept brief** (about 10 lines) covering the spec's "Concepts to learn first". Define terms in plain words. Point to any kata or doc I should read.
3. **Plan**: files to create or change (max 10 bullets), the test plan, and anything risky. **Stop and wait for me to say "go".**
4. **Red**: write the acceptance tests from the spec. Run them. Show the failures.
5. **Green**: implement the minimum to pass. Explain each non-obvious piece in one sentence.
6. **Refactor** lightly. Run `make check` and show the output (if the Makefile exists yet).
7. Run any manual acceptance tests with me and record the results.
8. Set the spec `Status: Implemented`, tick the passed ATs, update `specs/BACKLOG.md`.
9. Give me: the break-it exercise from the spec, one extra experiment to learn more, and the 3 teach-back questions.

Scope discipline: if you notice work outside this spec, list it under "Proposed follow-ups" at the end. Do not do it.
