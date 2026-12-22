# How spec-driven development (SDD) works

## In one sentence
You write down **what** the software must do, and **how you will know it works**, before anyone (you or an AI) writes code. The spec is the source of truth. Code is its output.

## Why it matters with an AI coding assistant
An AI assistant is excellent at executing clear instructions and poor at guessing intent. A vague request ("add rate limiting") gets you plausible code that does the wrong thing. A spec with Given/When/Then behavior and acceptance tests gives it a target it can hit and you can verify.

## Your role and Claude Code's role
| | You | Claude Code |
|---|---|---|
| Decide what to build and why | Yes | Interviews you, drafts the spec |
| Approve the spec | Yes | Reviews it, finds gaps |
| Learn the concept | Yes | Gives a concept brief first |
| Write tests and code | Review | Writes tests first, then code |
| Say "go" on the plan | Yes | Waits for it |
| Decide it is shipped | Yes | Runs the checklist |

## The loop (one slice, half a day or less)
| Step | Command | Output | Your job |
|---|---|---|---|
| 1. Specify | `/spec-new` | Draft spec in `specs/features/` | Answer intent questions (what and why, not how) |
| 2. Review | `/spec-review` | Findings table, edits | Resolve blockers, then say "approve" |
| 3. Plan | `/implement` | Restatement, concept brief, short plan | Read the brief, check the plan, say "go" |
| 4. Red | (inside `/implement`) | Failing acceptance tests | Confirm they match the spec |
| 5. Green | (inside `/implement`) | Minimal code that passes | Ask about anything you cannot explain |
| 6. Verify | (inside `/implement`) | `make check` output, manual tests | Run the manual tests yourself |
| 7. Ship | `/ship` | Checklist, commit message, changelog, demo script | Merge the PR, confirm CI is green |
| 8. Learn | `/teach` and the learning log | Prediction vs result, teach-back | Explain it aloud in 2 minutes |

## Anatomy of a good spec
Compare these two:

| Vague | Testable |
|---|---|
| "Add rate limiting so the API is not abused." | "Given tenant `acme` has a 10,000 tokens-per-minute limit and 1,500 tokens left, when a request estimated at 2,000 tokens arrives, then respond 429 with a `Retry-After` header and increment `gateway_rejections_total{reason="tpm"}`." |

Check every sentence by asking: **can I write a test from this?** If not, it is not ready.

## Statuses
Draft, Approved, Implemented, Shipped. A spec is Approved only when it has no blockers. It is Shipped only when merged with CI green and the demo script has run.

## Changing a spec
If you learn something during implementation, change the spec first (add a row to its change log with the date and reason), then change the code. Never let code quietly drift from the spec.

## Five questions to ask when reviewing any spec
1. Can I write a test from each sentence?
2. What happens when it fails (timeout, bad input, dependency down)?
3. How would I see it working on a dashboard or in a log?
4. What is explicitly out of scope?
5. What must already exist before this can be built?

## Common pitfalls
| Pitfall | Symptom | Fix |
|---|---|---|
| Spec describes implementation, not behavior | Spec reads like code; changing a library breaks it | Describe observable behavior; put design choices in the architecture plan |
| Spec too big | Takes days; PR is huge | Split until each slice is about half a day |
| No acceptance tests | "Done" is a feeling | Every behavior maps to an AT with a verification method |
| Tests written after code | Tests merely mirror the code | Red before green, always |
| Silent scope growth | The AI "helped" with extra features | Extra ideas go to Proposed follow-ups, not into the diff |
| Spec drift | Spec says one thing, code does another | Spec wins; update spec first, then code |
| Approving without reading | Surprises at the end | Use `/spec-review` and answer the questions |

## Related ideas
Test-driven development (tests first), behavior-driven development (Given/When/Then), and architecture decision records (short notes on why you chose X). Public tooling exists for spec-driven workflows with AI assistants (GitHub's open-source Spec Kit is one example; check its current docs if you want to compare). This repo uses a deliberately lightweight, hand-rolled version so you learn the mechanics.
