# Ingestion report

<!-- generated:start -->
_Generated 22 Dec 2026 14:23 from the database._

| What | Count |
|---|---|
| Documents in the database | 18 |
| Pages | 405 |
| Tokens of text (characters ÷ 4) | 306,208 |
| Files the parser gave up on | 1 |
| Documents with an extracted record | 17 |
| Documents whose extraction failed | 0 |

| Queue | Count |
|---|---|
| Ingest jobs started | 5 |
| Items finished (done or skipped) | 51 |
| Items that needed more than one try | 30 |
| Items in the dead-letter list | 10 |

Model calls for extraction: 275 · tokens in 307,183 · tokens out 135,165 · cost at list price Rs 6.46

Last job `45b48e48224247cbb579ee866e7bbcf6`: 20 requested, 17 ok, 3 failed, 26.8 minutes.

Dead-letter list by stage: gave up after 3 tries 5, parse 2, downloaded by hand 2, gave up 1
<!-- generated:end -->

## What I learnt

- Separating the API (202 Accepted) from the rq worker kept HTTP responses instant while INGEST_RPM=12 and INGEST_CONCURRENCY=2 controlled free-tier LLM rate limits.
- Killing the worker mid-batch proved crash recovery: startup() re-queued the 2 in-flight items from Postgres and content-hash upserts prevented any duplicate documents (8 documents, 8 distinct IDs).
- Moving HTTP 429 rate-limit exhaustions into /v1/ingest/dead-letter keeps bad or throttled items isolated without blocking the rest of the queue.
