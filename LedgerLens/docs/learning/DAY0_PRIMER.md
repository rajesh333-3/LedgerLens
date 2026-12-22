# Day 0 primer: concepts first

Read this, run the two katas, then write your first entry in `LEARNING_LOG.md`. Time: about 2 hours.

## 1. Tokens
**What:** models read text as chunks called tokens (roughly 3/4 of a word in English). **Why it matters:** the context window, speed and cost are all counted in tokens. If your prompt plus the retrieved text exceeds the window, text is cut off, and the model answers without telling you.
**Teach-back:** why can a longer prompt make an answer worse even when nothing errors?

## 2. Embeddings and cosine similarity
**What:** an embedding is a list of numbers that represents meaning, so similar texts end up close together. Cosine similarity scores how closely two lists point the same way (1 means same direction, near 0 means unrelated).
**Example:** "What is the overdraft fee?" and "How much am I charged when my account goes negative?" share almost no words, but their embeddings are close. Keyword search would miss that match. Meanwhile an exact error code like "E-4417" is poorly captured by embeddings, but keyword search finds it instantly. That gap is why we build **hybrid** search later.
**Kata:** run `python3 labs/day0/kata_cosine.py`.
**Teach-back:** give one query where dense search wins and one where keyword search wins.

## 3. Percentiles (P50, P95, P99)
**What:** sort all request times, fastest to slowest. P50 is the middle value, P95 is the time that 95% of requests beat. **Why:** averages hide slow requests.

Ten requests in seconds: 0.8, 0.9, 0.9, 1.0, 1.0, 1.1, 1.2, 1.3, 4.0, 9.0.
| Measure | Value |
|---|---|
| Average | 2.12 |
| P50 (median) | 1.05 by interpolation (nearest-rank gives 1.0) |
| P90 | 4.0 (nearest-rank) to 4.5 (interpolated) |
| Worst | 9.0 |

Different tools use slightly different percentile definitions, and with few samples they disagree. That is one more reason to collect many samples before quoting P95 or P99.

**Tail effect:** if 1% of calls are slow and one page makes 10 calls, the chance that a page hits at least one slow call is 1 minus 0.99 to the power 10, about 9.6%.
**Kata:** run `python3 labs/day0/kata_percentiles.py`.
**Teach-back:** why is P99 from 10 samples meaningless?

## 4. Retrieval metrics: precision and recall
Question: "What is the overdraft fee?" The right answer needs two facts: the fee is $35, and it is capped at 3 per day. The retriever returns 4 chunks:
| Chunk | Content | Relevant |
|---|---|---|
| A | Fee is $35 | yes |
| B | ATM fee table | no |
| C | Max 3 per day | yes |
| D | Branch hours | no |

- **Recall:** is everything needed present in what was retrieved? Both facts are, so 2/2 = 1.0. If only A and B were retrieved, recall is 1/2 = 0.5.
- **Precision:** how much of what was retrieved is useful? 2/4 = 0.5.
- **Rank-aware precision** (what RAGAS reports) rewards putting relevant chunks first. The order [relevant, relevant, junk, junk] scores (1/1 + 2/2) / 2 = 1.0. The order [junk, junk, relevant, relevant] scores (1/3 + 2/4) / 2, about 0.42, although plain precision is the same.
- **Cautions:** recall can reach 1.0 trivially when the corpus is tiny or k is large. "Relevant" is often judged by an LLM, so scores carry judge noise. Always report n (how many questions).
- Do not confuse these with classification precision and recall (used for categorization). Same names, different counting.

## 5. Why local models are not fully deterministic
Even at temperature 0, different hardware, batching or software versions can change outputs slightly. Use a fixed seed where supported, and treat small score differences as possible noise. Measure your noise floor by running an unchanged system several times before trusting any difference.

## 6. Vocabulary you will meet (and when)
| Term | Plain meaning | Where |
|---|---|---|
| Token bucket | Bucket that refills over time; requests spend tokens; empty means throttle | GW-003 |
| Circuit breaker | Stop calling a failing provider for a cool-off period | GW-004 |
| Golden set | Hand-labeled test cases you trust | CAT-003, EVAL-001 |
| BM25 | Keyword scoring that rewards rare matching words | RAG-002 |
| RRF | Merge ranked lists by position, not by raw score | RAG-002 |
| Cross-encoder reranker | Slow, accurate re-scoring of a short candidate list | RAG-003 |
| Schema linking | Telling the model which tables and columns matter | TAG-001 |
| Prompt injection (direct, indirect) | Instructions smuggled in through user input or a document | SEC-002 |
| Idempotency | Running a task twice has the same effect as once | ING-005 |
| Checkpoint | Saved agent state so a crashed run can resume | AGT-003 |
| Faithfulness | Whether an answer is supported by the retrieved evidence | EVAL-001 |
| LLM-as-judge, calibration | A model grades answers; you check it against human grades | EVAL-002 |

## 7. Day 0 checklist
- [ ] Read this primer
- [ ] Ran `kata_percentiles.py` and understood each printed line
- [ ] Ran `kata_cosine.py` and added 3 sentences of your own
- [ ] Wrote the first entry in `LEARNING_LOG.md`
- [ ] Can explain P50 vs P95 and precision vs recall aloud in 2 minutes
