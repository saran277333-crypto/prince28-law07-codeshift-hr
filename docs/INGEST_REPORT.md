# Ingestion report

<!-- generated:start -->
_Generated 01 Dec 2026 12:42 from the database._

| What | Count |
|---|---|
| Documents in the database | 8 |
| Pages | 954 |
| Tokens of text (characters ÷ 4) | 648,668 |
| Files the parser gave up on | 1 |
| Documents with an extracted record | 7 |
| Documents whose extraction failed | 0 |

| Queue | Count |
|---|---|
| Ingest jobs started | 2 |
| Items finished (done or skipped) | 13 |
| Items that needed more than one try | 8 |
| Items in the dead-letter list | 3 |

Model calls for extraction: 186 · tokens in 216,457 · tokens out 103,990 · cost at list price Rs 4.51

Last job `525f12505b1c47c3b0286f713436079b`: 8 requested, 7 ok, 1 failed, 9.6 minutes.

Dead-letter list by stage: gave up after 3 tries 3
<!-- generated:end -->

## What I learnt

- Separating the API (202 Accepted) from the rq worker kept HTTP responses instant while INGEST_RPM=12 and INGEST_CONCURRENCY=2 controlled free-tier LLM rate limits.
- Killing the worker mid-batch proved crash recovery: startup() re-queued the 2 in-flight items from Postgres and content-hash upserts prevented any duplicate documents (8 documents, 8 distinct IDs).
- Moving HTTP 429 rate-limit exhaustions into /v1/ingest/dead-letter keeps bad or throttled items isolated without blocking the rest of the queue.
