## Day 03 – Database Migrations

### Migration 1
- Created `documents` table.
- Created `pages` table.
- Applied successfully to Neon PostgreSQL.

### Migration 2
- Added GIN index: `ix_documents_metadata_gin`.
- Index type: GIN.
- Operator class: `jsonb_path_ops`.

### Rollback Test
- Downgraded one migration successfully.
- Verified current migration using `alembic current`.
- Reapplied latest migration using `alembic upgrade head`.
- Verified migration history using `alembic history`.

### Result
Both migrations and rollback testing completed successfully.

## D03 – PostgreSQL and API Evidence

### 1. Database Connection
- Database: Neon PostgreSQL
- Connection: Successful
- Tables: documents and pages

### 2. GIN Index Verification

Tested metadata filtering using:

`law = Code on Social Security, 2020`

Normal query:
- PostgreSQL selected Sequential Scan.
- The table contained only 3 records.

Forced index test:
- PostgreSQL selected Bitmap Index Scan.
- Index used: `ix_documents_metadata_gin`.
- Matching records: 1.

This confirms that the GIN index is available and usable.

### 3. API Testing

| Endpoint | Result |
|---|---|
| GET /health | Passed |
| GET /ready | Passed |
| GET /v1/documents | Passed |
| GET /v1/documents?q=Social | Passed |
| GET /v1/documents?law=... | Passed |
| GET /v1/documents?Bad-Name=1 | Passed – HTTP 400 |

### 4. Invalid Filter Validation

The API correctly rejects invalid filter names with HTTP 400.

Example:
`/v1/documents?Bad-Name=1`

Response:
`Invalid filter name: 'Bad-Name'.`


## D05 · CI/CD and going live

- Live URL: (paste)
- CI run for pull request 1: https://github.com/saran277333-crypto/prince28-law07-codeshift-hr/actions (paste the run link)
- First deploy that ran by itself: (paste the CD run link)
- Merge clicked at __:__ → "Smoke test passed" at __:__ → lead time: ___ min

### Smoke test output from that CD run

```text
paste the last 4 lines of the "Smoke test the live URL" step
```


## Rollback Drill – D05

### Deployment Information

- Application: CodeShift HR
- Platform: Render
- Production URL: https://codeshift-hr.onrender.com
- Previous deployment SHA: d7111e52e8149cb6f3df128607899d877c722d3e
- Rollback target SHA: 151fc3dbab27fd545117fcd709166f3821cf10c7

### Rollback Procedure

1. Open Render Dashboard.
2. Select the CodeShift HR web service.
3. Navigate to the Deploys page.
4. Identify the previous successful deployment.
5. Select the deployment corresponding to the rollback target SHA.
6. Click Rollback.
7. Wait until the rollback deployment becomes live.
8. Verify the application health endpoint.
9. Verify application logs.
10. Confirm that the previous version is serving requests.

### Verification

Production health endpoint:

https://codeshift-hr.onrender.com/health

Production readiness endpoint:

https://codeshift-hr.onrender.com/ready

### Expected Results

- Rollback deployment completes successfully.
- Health endpoint returns HTTP 200.
- Application reports status: ok.
- Application is accessible after rollback.

### Recovery

After completing the rollback drill:

1. Redeploy the original known-good deployment.
2. Verify the health endpoint again.
3. Re-enable automatic deployments in Render if necessary.

### Result

Status: Pending execution.
### Where my secrets live

- Neon string: GitHub Secret DATABASE_URL + Render environment. Not in Git, not in the image.
- Render deploy hook: GitHub Secret RENDER_DEPLOY_HOOK only.

### Monitoring

- UptimeRobot checks /health every 5 minutes; alerts go to my email.
- One thing that would make my live app faster on its first request: (1 line)

## D06 · Collecting the corpus

- Start target: Four codes + central rules + FAQs
- Collected today: ___ files, ___ pages, ___ MB (from DATASET.md)
- Doors used: URL list / Git repository / sitemap / by hand (keep the ones I used)

### Licence check

| Source | Licence or terms, in my words | May I show full text in answers? |
|---|---|---|
| | | |

### robots.txt

- Site: ________ . Its robots.txt says (2 lines): ________
- Was anything blocked for my bot? What did I do about it?

### Kill and resume

- Run 1: I pressed Ctrl+C after ___ files
- Run 2: downloaded=___ skipped=___
- Run 3: downloaded=0 skipped=___

### Capacity (from docs/CAPACITY.md)

- Tokens per page, measured: ___
- Full corpus: ___ M tokens, ___ chunks, embedding about Rs ___, vectors ___ MB
- The number that surprised me most, and why (2 lines):

### One thing that went wrong today, and how I fixed it

## D07 · Parser comparison

<!-- parsers:start -->
| File | Parsers (A / B) | Pages | A found | B found | Time (A / B) | Better, why |
|---|---|---|---|---|---|---|
| 49aa9b62c2125499c37399b90e969d67-76198035.pdf | PyMuPDF / pypdf | 259 | 700,947 chars, 36 headings, 133 tables | 635,542 chars, 2 headings, 0 tables | 37.82 s / 22.37 s | |
| ee246f790cad0b8e99c3828f34fa09a6-5a698461.pdf | PyMuPDF / pypdf | 318 | 729,348 chars, 810 headings, 148 tables | 650,719 chars, 0 headings, 0 tables | 33.11 s / 31.00 s | |
| 0ea4e7d1b8f264a8cd27bb4560e9202c-69779c62.pdf | PyMuPDF / pypdf | 161 | 502,546 chars, 303 headings, 22 tables | 489,870 chars, 0 headings, 0 tables | 10.73 s / 20.49 s | |
| 6eb0c35ba63b776487a025e5123b6b12-52f1ab14.pdf | PyMuPDF / pypdf | 69 | 159,797 chars, 43 headings, 47 tables | 144,488 chars, 0 headings, 0 tables | 13.19 s / 8.32 s | |
| Code-on-Social-Security-2020.pdf | PyMuPDF / pypdf | 113 | 389,281 chars, 7 headings, 0 tables | 387,568 chars, 0 headings, 0 tables | 3.06 s / 12.15 s | |
| Code-on-Wages-2019.pdf | PyMuPDF / pypdf | 32 | 104,135 chars, 1 headings, 0 tables | 103,615 chars, 0 headings, 0 tables | 0.52 s / 4.61 s | |
| de4758d5bfeffc456d7de97a801891b0-37e5bc78.pdf | PyMuPDF / pypdf | - | FAILED: no_text_layer | 5,967 chars, 0 headings, 0 tables | 1.21 s / 0.37 s | |
<!-- parsers:end -->

### D07 · Parsing my corpus

- Files in the manifest: ___ · parsed: ___ · failed: ___ · pages in Postgres: ___
- Parsing coverage: ___ % of files

### Failures by reason

| Reason | Files | What I did |
|---|---|---|
| | | |

- The one I fixed: file ________ , reason ________ , fix: ________

### What I saw when I read my parsed pages

- A page where the heading path is right (document, page, path):
- Something that came out wrong (document, page, what):
- A table: Markdown grid or loose text? (document, page):

### My parser choice

- For PDFs I use ________ because (2 lines, with numbers from the table above):
- A kind of document in my corpus that neither parser handles well:

### One thing that went wrong today, and how I fixed it


### D08 · LLM gateway

- Primary: gemini-3.8-flash (Gemini) · fallback: openai/gpt-oss-20b (Groq)
- First question on my laptop: first words after ___ s, total ___ s, tokens in ___ / out ___, cost Rs ___
- Same question on my live URL (second, awake request): first words after ___ s. Day 1 target: under 1.5 s

### Tokens: English against Tamil

| Message | tokens in |
|---|---|
| "Hi" (baseline: mostly my system prompt) | |
| The English sentence | |
| The same sentence in Tamil | |

- The Tamil message needs about ___ times the tokens of the English one.

### What the model does without my documents

- Question 6 ("Will our employees accept the new salary structure?"): did it admit it can't know? Its exact words:
- A detail it got wrong or invented (question → what it said → what is true):
- The off-topic question: did it decline in one sentence?

### Fallback and circuit breaker

- With the primary broken: provider ________ , fallback ____ , first words after ___ s
- The question at which "llm call gemini … error" stopped appearing in the log: number ___

### The bill

- /v1/usage today: calls ___ , errors ___ , fallbacks ___ , cost Rs ___
- Average per answered question: Rs ___ (my Day 1 target: under Rs 0.50)

### One thing that went wrong today, and how I fixed it
### Production Usage Verification

Production URL:
https://codeshift-hr.onrender.com

Verified on: 2026-11-27

Endpoint tested:
GET /v1/usage

#### Usage Statistics

| Metric | 2026-11-27 | 2026-11-26 |
|---|---:|---:|
| Calls | 2 | 149 |
| Errors | 2 | 46 |
| Fallbacks | 0 | 103 |
| Tokens In | 0 | 63,458 |
| Tokens Out | 0 | 34,135 |
| Cost (INR) | 0.00 | 1.425 |

#### Overall Statistics

- Total calls: 151
- Total cost: ₹1.425
- Total errors: 48
- Total fallbacks: 103

#### Production Failure Observation

A live POST request to `/v1/chat` returned HTTP 503.

- Gemini: ReadTimeout.
- Groq: HTTP 429 (rate limit exceeded).

The gateway correctly reported that no model could answer.

The usage endpoint confirmed that the latest day's two requests were recorded as errors, with zero tokens and zero cost.

## D09 · Prompt versions compared

<!-- prompts:start -->

| Prompt version | Correct | Accuracy | Invalid replies | Avg tokens in |
|---|---|---|---|---|
| classify_v1 | 11/20 | 55% | 1 | 113 |
| classify_v2 | 18/20 | 90% | 1 | 301 |
| classify_v3 | 18/20 | 90% | 1 | 441 |
| classify_v4 | 18/20 | 90% | 0 | 459 |
### D09 · Prompts and structured output
- My best router prompt: classify_v4 with 18 / 20
- What I changed in v4, and what happened to the score: Clarified the boundary between `docs` (general labour code rules/calculations) and `personal` (company-specific employee adoption/live internal status); score reached 18/20.
- The question my best version still gets wrong (line, wanted, got), and why I think so: Borderline HR questions mentioning salary structures or employee impact (wanted `personal`, got `docs`) because the prompt strongly associates salary terms with the labour code documents.
- A label in my test set that I changed after seeing the results (or "none"): none
- Input tokens per question: see table above (`Avg tokens in`). Is the extra accuracy worth it? Yes—moving from the one-line baseline to structured definitions and few-shot examples prevents misrouting private HR questions into document search.
### My contract (DocMeta)
- Fields I kept from my project card: `law`, `section`, `old_law`, `old_section`, `topic`, `effective_from`
- Fields I deleted, and why they make no sense per document: `none` — all six project-card fields were kept as `list[Short]` (`Values`) because a single Gazette notification or code document covers multiple laws, sections, repealed acts, topics, and effective dates.
- The field I tightened, and how: `law` (and `doc_kind`) — constrained to normalized/allowed categories (`Literal[...]`) so different spellings of the four labour codes map to clean filter values instead of arbitrary free text.
### Extraction run
- Prompt version: extract_v1 · documents: 5 ok, 1 repaired, 0 failed (of 5 parsed)
- Not finished? Why, and how many are left: Finished — all 5 parsed documents in the database are extracted (0 left).
- Most common failure reason, and what I did about it: `the reply contains no JSON object` on 1 document (`xxxGIDHxxx`), which was automatically fixed on attempt 2 by the validation-retry repair loop.
- A record that was valid but wrong (document, field, what it said, what is true): Document `xxxGIDHxxx` (8 May 2026 Gazette notice), field `summary`: passed Pydantic validation, but the model misread/hallucinated the legislation title as `"Mishri Sanjita, 2026"` instead of the actual Labour Code / Gazette title.
- Cost at list price: Rs 5.3915 in total (Rs 0.1482 for the final extraction run; Rs ~0.15 per document)
### One thing that went wrong today, and how I fixed it
- A model reply returned prose instead of raw JSON on the first attempt (`the reply contains no JSON object`), and `extract.py`'s validation-retry loop fed the error back to the model and repaired it on attempt 2 without manual intervention.
### D09 · Prompts and structured output
- My best router prompt: classify_v4 with 18 / 20
- What I changed in v4, and what happened to the score: Tightened the `personal` vs `docs` distinction and moved/strengthened the output formatting rule so `invalid` replies dropped from 1 to 0; overall accuracy stayed at 18/20 (90%) because fixing line 13 caused line 9 to over-trigger as `off_topic`.
- The question my best version still gets wrong (line, wanted, got), and why I think so: Line 20 (`"Which sections of the new labour codes require us to update ..."` — wanted `personal`, got `docs`) and Line 9 (`"How can an HR executive check an employee's salary structure..."` — wanted `docs`, got `off_topic`). Line 20 sounds like a general legal lookup ("Which sections...") even though it depends on our company's private internal policies.
- A label in my test set that I changed after seeing the results (or "none"): none
- Input tokens per question: v1 ___ , best version ___ . Is the extra accuracy worth it? Yes—jumping from 55% (11/20) on `v1` to 90% (18/20) on `v2–v4` eliminates prompt-injection failures and empty/invalid replies for fractions of a rupee.
### My contract (DocMeta)
- Fields I kept from my project card: `law`, `section`, `old_law`, `old_section`, `effective_from`
- Fields I deleted, and why they make no sense per document: `topic` — `DocMeta` already includes the standard `topics` list (`list[Short]`), so keeping a second `topic` field was redundant.
- The field I tightened, and how: `law` (and `doc_kind`) — constrained to normalized/allowed categories (`Literal[...]`) so different spellings of the four labour codes map to clean filter values instead of arbitrary free text.
### Extraction run
- Prompt version: extract_v1 · documents: 5 ok, 1 repaired, 0 failed (of 5 parsed)
- Not finished? Why, and how many are left: Finished — all 5 parsed documents in the database are extracted (0 left).
- Most common failure reason, and what I did about it: `the reply contains no JSON object` on 1 document (`xxxGIDHxxx`), which was automatically fixed on attempt 2 by the validation-retry repair loop.
- A record that was valid but wrong (document, field, what it said, what is true): Document `xxxGIDHxxx` (8 May 2026 Gazette notice), field `summary`: passed Pydantic validation, but the model misread/hallucinated the legislation title as `"Mishri Sanjita, 2026"` instead of the actual Labour Code / Gazette title.
- Cost at list price: Rs 5.3915 in total (Rs 0.1482 for the final extraction run; Rs ~0.15 per document)
### One thing that went wrong today, and how I fixed it
- A model reply returned prose instead of raw JSON on the first attempt (`the reply contains no JSON object`), and `extract.py`'s validation-retry loop fed the error back to the model and repaired it on attempt 2 without manual intervention.


<!-- prompts:end -->
### D10 · Queue and worker
- First run: 8 documents queued (from --limit 10), finished in 408 s. Done 5 , skipped 0 , failed 1 (plus 2 items recovered after worker restart)
- Pace: 51.0 s per document (INGEST_RPM = 12.0 , INGEST_CONCURRENCY = 2 )
### Kill test
- Queued: 20 (8 new documents queued after filtering already-ingested IDs). At the kill: queued 2 , running 2 , done 4 , failed 0
- After the new worker: done 7 + skipped 0 + failed 1 = 8 (plus 12 already ingested = 20 total)
- Documents in the database: 8 , different ids: 8 (must be equal)
- The interrupted items came back after ~0 s on worker restart (or 180 s visibility timeout if left unclaimed). Why that long: startup() queries ingest_items where status in ('queued', 'running') and immediately re-enqueues them into Redis when the new worker boots; otherwise rq waits for job_timeout (180 s) before reclaiming an unacknowledged job.
- Why nothing was doubled (one sentence, in my own words): Every document has a deterministic external_id (-<sha256[:20]>) enforced by a unique constraint and upsert logic, so re-running an interrupted item updates the same row rather than inserting a duplicate.
### Dead-letter list
| Stage (parse / extract / download / gave up) | Items | What I did |
|---|---|---|
| gave up | 3 (49aa9b62c2125499c37399b90e969d67.pdf x2,  ea4e7d1b8f24560e9202c.pdf x1) | Gemini daily quota returned HTTP 429 (opening the circuit breaker) and Groq fallback hit its 8,000 TPM limit across all 3 retry attempts; items landed in /v1/ingest/dead-letter for retry once quota resets. |
### Live ingestion
- CodeShift HR on Render: ___ of 5 documents done, ___ failed. The reasons:
- A request without the token gets status 401
### Week 2 against Monday's estimate
- docs/CAPACITY.md said: 957 pages, 599,536 tokens (start corpus of 9 files; 6,000+ pages / 3.76M tokens full target). docs/INGEST_REPORT.md says: 954 pages, 648,668 tokens (across 8 ingested documents)
- The difference, and why: Almost identical page count (954 vs 957, within 0.3%), while actual text tokens were ~8.2% higher (648,668 vs 599,536) because dense statutory PDF tables and schedules pack more characters per page than Monday's 3,000-char/page fallback estimate.
### One thing that went wrong today, and how I fixed it
- src/codeshift_hr/api/main.py imported
equest_context instead of RequestMiddleware and double-prefixed /v1 on the routers, while a duplicate empty Alembic migration failed
uff; updating main.py to use RequestMiddleware, deleting the duplicate migration, and running
uff format . fixed all tests and lint checks.
### Kill test

- Queued: 20 (job `45b48e48224247cbb579ee866e7bbcf6`). After restart/recovery: queued 0, running 3, done 16, failed 1
- After the new worker: done 17 + skipped 0 + failed 3 = 20 (must be 20)
- Documents in the database: 18 , different ids: 18 (must be equal)
- Pages ingested: 336. Time: 1611s.
- Retries observed: `most_tries` = 3 for both `done` and `failed` items. Two large PDFs (`49aa9b62...`, `ee246f79...`) timed out during `parse_file` after 180s (2 tries); 1 item (`6eb0c35b...`) hit Gemini 503 + Groq 429 TPM rate limits and failed after 3 tries.
- Why nothing was doubled: Every job checks the database by content hash (`sha256` / `external_id`) before inserting, so re-running or recovering an interrupted item skips duplicates.

## D11 · Chunking: two strategies

<!-- chunks:start -->
| | fixed | structure |
|---|---|---|
| Documents | 5 | 5 |
| Chunks | 1,010 | 1,044 |
| Parents (bigger context) | 0 | 326 |
| Tokens in all chunks | 401,109 | 342,227 |
| Smallest | 193 | 8 |
| 10% are below | 397 | 133 |
| Median | 399 | 368 |
| 90% are below | 399 | 410 |
| Largest | 400 | 1,158 |
| Tiny (under 20 tokens) | 0 | 32 |
| Over the limit | 0 | 209 |
| Exact duplicates | 1 | 4 |
| Document with most chunks | xxxGIDHxxx (51%) | xxxGIDHxxx (47%) |
| of kind `list` | 0 | 13 |
| of kind `table` | 0 | 66 |
| of kind `text` | 1,010 | 965 |

Chunk limit: 400 tokens. Histogram (tokens: chunks):

```
fixed
       0-49                                0
      50-99                                0
    100-199                                1
    200-299                                3
    300-399 ############################## 1004
    400-599                                2
    600-999                                0
      1000+                                0
structure
       0-49 ###                            47
      50-99 ##                             27
    100-199 ######                         100
    200-299 ######                         107
    300-399 ############################## 540
    400-599 ###########                    206
    600-999 #                              14
      1000+                                3
```

Spot checks (5 per strategy, seed 11).

| # | Strategy | Document, page | Tokens | Makes sense alone? | Problem |
|---|---|---|---:|---|---|
| 1 | structure | xxxGIDHxxx, page 150 | 133 | Yes | Legal provision preserved |
| 2 | structure | xxxGIDHxxx, page 196 | 394 | Yes | Contains legal procedure |
| 3 | structure | xxxGIDHxxx, page 197 | 391 | Yes | Contains career-centre functions |
| 4 | structure | xxxGIDHxxx, page 211 | 324 | Yes | Employee nomination details |
| 5 | structure | xxxGIDHxxx, page 258 | 364 | Yes | Employee compensation details |
| 6 | fixed | xxxGIDHxxx, page 56 | 399 | Partially | Large table may be split |
| 7 | fixed | xxxGIDHxxx, page 38 | 399 | Yes | Hindi legal provision |
| 8 | fixed | xxxGIDHxxx, page 190 | 399 | Yes | Gig-worker provisions |
| 9 | fixed | xxxGIDHxxx, page 194 | 399 | Yes | Legal provision |
| 10 | fixed | xxxGIDHxxx, page 224 | 384 | Yes | Construction assessment form |

- The chunk that holds the answer to my question 1 ("When did the four labour codes come into force?"): structure chunk: verify; fixed chunk: verify. Which one would I rather show the model? Decide after checking both chunks.

- I chose the structure strategy because it preserves legal headings and tables, even though 209 chunks exceed the 400-token limit.

- Chunk size
<!-- chunks:end -->

## D12 · Embedding models compared

<!-- embeddings:start -->
| Model @ size | Hit@5 | MRR | Vectors | MB | ms per question | Best score: answerable (median) | unanswerable (max) |
|---|---|---|---|---|---|---|---|
| gemini-embedding-001 @ 768 | 56% | 0.35 | 895 | 2.7 | 204 | 0.71 | 0.65 |
| local:BAAI/bge-small-en-v1.5 @ 384 | 44% | 0.33 | 895 | 1.4 | 14 | 0.75 | 0.73 |

Rank of the first right chunk for every question (- = not in the top 20):

| # | Question | gemini-embedding-001 @ 768 | local:BAAI/bge-small-en-v1.5 @ 384 |
|---|---|---|---|
| 1 | What are the four new labour codes introduced in India? | 1 | 3 |
| 2 | Which old labour laws were replaced by the new labour codes? | 1 | 2 |
| 3 | How can an HR executive find the new section corresponding to an old l | 4 | - |
| 4 | What is the definition of wages under the Code on Wages? | 3 | 1 |
| 5 | How do the new labour codes affect employee PF and gratuity calculatio | 2 | 1 |
| 6 | When did the new labour codes come into force? | - | - |
| 7 | How can HR teams search for a particular labour law? | - | - |
| 8 | How can an HR executive check an employee's salary structure? | 10 | 7 |
| 9 | Where can HR teams find official government notifications about labour | - | - |
<!-- embeddings:end -->
### D12 · Embeddings

- First full run: 893 chunk texts cached. Second run: `embedded=0 tokens=0 requests=0 seconds=4 new_vectors_mb=0.0` (the cache hit)
- I chose `gemini-embedding-001` at `768` numbers because it shows a wider gap between answerable (median `0.71`) and unanswerable (max `0.65`) questions than `local:BAAI/bge-small-en-v1.5` @ `384` (median `0.75` vs unanswerable `0.73`), hit@5 ___ against ___ .
- A question both models got wrong: "How can an HR executive check an employee's salary structure?". Why (the chunk, the question, or the model?): The corpus contains legal acts and project docs rather than an HR salary-structure guide, so both models surface generic overview chunks.
- Best score of my unanswerable question 6: `0.65` (Gemini) / `0.73` (bge-small). Lowest best score of an answerable one: `0.631` (Q9, Gemini) / `0.658` (Q9, bge-small).
