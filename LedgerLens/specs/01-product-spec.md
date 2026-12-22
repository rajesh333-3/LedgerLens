# LedgerLens: Product Spec

Status: Approved (v1)

## One-liner
LedgerLens turns messy bank and brokerage statements into answers and prioritized money moves, where every number traces to a source line.

## Who and why
| | |
|---|---|
| Persona | Maya, a freelance designer with two bank accounts, one credit card and a small brokerage account. She receives PDFs monthly and cannot see what is happening with her money. |
| Job to be done | "Tell me where my money went, what looks wrong, and what to do first." |
| Trust rule | Calculations come from code. Claims come with citations. No investment advice. |

## Story (three acts)
| Act | Days | Beat |
|---|---|---|
| 1. Slice | 1 to 3 | Get messy PDFs to numbers the user can trust (ingestion, reconciliation, categorization) |
| 2. Understand | 4 to 5 | Ask questions and get grounded explanations and insights (hybrid RAG, TAG, agent) |
| 3. Harden | 6 to 7 | Make it safe to change (eval regression gate, alerts, security, PR bot via MCP) |

This mirrors the FDE lifecycle: Discover, Prototype, Prove value, Harden, Deploy, Ship.

## User stories
| ID | As Maya, I want to... | So that... |
|---|---|---|
| US-1 | upload statements (PDF or Excel) from different banks | I do not retype anything |
| US-2 | see every transaction categorized, and fix wrong ones | totals match reality |
| US-3 | ask "how much did I spend on dining last quarter vs the one before?" | I get a correct number, with the query shown |
| US-4 | ask "what is the overdraft fee and when is it charged?" | I get an answer with a verified citation, or "I do not know" |
| US-5 | see a ranked list of insights (duplicate subscriptions, fees paid, concentration risk) | I know what to look at first |
| US-6 | give thumbs up or down with a reason on any answer or insight | the product improves |
| US-7 | see my portfolio allocation and fees | I understand my investments, without being told what to buy |

## Scope
In: ingestion of synthetic or public statements, categorization, Q&A over a public finance knowledge base, text-to-SQL over transactions, insights, a lab console with a page per technology, eval regression gate, observability, alerts, GitHub PR bot (MCP).
Out: real bank connections, real user data, trading, tax advice, mobile app, multi-user auth (single local user for now).

## Data (public or synthetic only)
| Need | Source (verify the licence before use) |
|---|---|
| Transactions | MoneyData (Mendeley), PersonaLedger (Hugging Face), or a synthetic Kaggle banking dataset. Our own generator turns CSV into PDFs in three bank layouts. |
| Portfolio | Self-generated holdings CSV, joined with a public price history |
| Knowledge base | CFPB, IRS and SEC investor-education pages (US government content, generally public domain; check each page) |

## Success measures (targets are placeholders until measured, per P8)
| Measure | Target | How measured |
|---|---|---|
| Statement reconciliation pass rate | 100% of test statements, or quarantined | ING-004 |
| Categorization F1 vs baseline | Report all three approaches, n and noise | CAT-003 |
| Answer faithfulness | Report with n and judge calibration | EVAL-001..003 |
| Number-validator rejections reaching users | 0 | TAG-003 |
| P50/P95/P99 gateway latency | Recorded as local baseline | OBS-002 |
| Injection attacks blocked in CI | All in the suite | SEC-002 |

## The lab console
One app with a left pane of technologies. Each page has: concept card, use case, playground with a Basic/Medium/Production switch, evidence (metrics, traces, cost), break-it lab, teach-back card. Pages appear only when their feature ships.
