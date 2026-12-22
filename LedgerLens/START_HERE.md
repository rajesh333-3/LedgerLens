# START HERE:

You are building **LedgerLens** (see `specs/01-product-spec.md`) one small, specified slice at a time. Every slice is also a lesson: concept first, build second, measure third, explain last.

## What is in this folder
| Path | What it is |
|---|---|
| `CLAUDE.md` | Rules Claude Code reads automatically at the start of every session |
| `.claude/commands/` | Slash commands: `/spec-new`, `/spec-review`, `/implement`, `/ship`, `/teach` |
| `specs/` | Source of truth: constitution, product, architecture plan, backlog, template, and one spec per slice |
| `docs/HOW_SDD_WORKS.md` | 10-minute explainer of spec-driven development |
| `docs/DAY0_SETUP.md` | Install checklist for your Mac (Docker, Ollama, uv) |
| `docs/learning/` | Day 0 primer, learning log |
| `labs/day0/` | Two tiny practice scripts (katas) |
| `src/ tests/ evals/ infra/ config/ tools/` | Empty for now. Claude Code fills them as specs ship. |

## Part A: one-time setup (about 2 hours)
1. Terminal: `cd ~/Documents/RAJESH_FDE_2026_DEC` then `ls -a`. Dotfiles such as `.claude` are hidden in Finder (press Cmd+Shift+. to show them).
2. `git init && git add -A && git commit -m "chore: scaffold specs and Claude Code config"`
3. Read `docs/HOW_SDD_WORKS.md`.
4. Work through `docs/DAY0_SETUP.md` until every check passes.
5. Read `docs/learning/DAY0_PRIMER.md`, run both katas, write your first entry in `docs/learning/LEARNING_LOG.md`.

## Part B: Step 1, ship LL-PLT-001 (about 1 hour)
This slice is deliberately tiny (a `/health` endpoint plus tooling). Its real purpose is to teach you the loop.

Open the folder in VS Code, open a terminal, start Claude Code (`claude`), then:

| # | You type | What happens | Your job |
|---|---|---|---|
| 1 | `/spec-review LL-PLT-001` | Claude critiques the spec | Read the findings, answer questions, then say "approve" |
| 2 | `/implement LL-PLT-001` | Restatement, concept brief, plan | Read the brief. Check the plan. Say "go" |
| 3 | (same command continues) | Failing tests, then code, then `make check` | Run the manual tests (AT-3, AT-4, AT-5) yourself |
| 4 | `/ship LL-PLT-001` | Checklist, commit message, demo script | Merge, confirm green, write the log entry |

## Part C: the rest of v0.1, in this order
`LL-CI-001` then `LL-PLT-002` then `LL-GW-001` then `LL-GW-002` then `LL-OBS-001` then `LL-OBS-002`.
Same four commands for each. Realistic time for all of v0.1 is 1 to 1.5 days including learning, not 4 hours.

## When you want a new slice
`/spec-new LL-ING-001 statement generator`, then `/spec-review`, then `/implement`, then `/ship`. `specs/BACKLOG.md` lists every planned ID.

## Rules of the road
- No code without an Approved spec. Tests first.
- If Claude suggests extra work, it goes in "Proposed follow-ups", not in the diff.
- Real financial data never enters this project. Synthetic or public data only.
- This is a personal project: personal GitHub account, no employer or client material. Use whichever Claude Code access you are permitted to use for personal work; if in doubt, check your organization's policy. The Markdown files work with any AI assistant.

## Things to verify early (they change over time)
- Model tags in the Ollama library (`qwen3:8b`, `llama3.2:3b`, `nomic-embed-text`).
- Claude Code's current slash-command and memory file conventions (docs: Claude Code, "slash commands" and "memory").
- Docker image tags and current OTel Collector exporter names (the specs flag these as open questions).
