# Part C: Engineering exploration

These notes are a study outline. Read the linked primary documentation, verify the explanations, and add your own experiment outputs and wording before submission.

## C1. Optimized social-feed query system

A feed can be assembled by retrieving recent posts from accounts a user follows, sorting by creation time, and returning a page. A simple read-time join can become expensive when the user follows many accounts or when the post table is large. An index beginning with author and then creation time can help the database locate an author's newest posts without scanning every post. A feed cache or precomputed per-user feed can reduce repeated work, but increases write-time work and creates cache invalidation or freshness concerns.

Experiment result (run on 2026-11-26, 20 query runs):

- Without index: 2764.597 ms, Plan: SCAN p
- With index on (author_id, created_at): 2.117 ms, Plan: SEARCH p USING COVERING INDEX idx_posts_author_created

Conclusion: Index improved performance in this run, query went from full scan to index search.

Artifact: `src/feed_experiment.py`. Run it and paste the measured timings and `EXPLAIN QUERY PLAN` output into this section. Do not claim an index improved performance unless the measurements from your run support that conclusion.

## C2. GitHub Actions, PR rules and code review

A continuous-integration workflow can run automatically on pushes and pull requests. A useful minimum check is to install dependencies, run tests, and check formatting or lint rules. Branch protection can require the CI status and an approving review before merge. A pull request template helps authors explain the change and testing; CODEOWNERS can request review from people responsible for specific files.

Artifact: `.github/workflows/ci.yml`, `.github/pull_request_template.md`, `.github/CODEOWNERS`, and `.github/review_checklist.md`.

## C3. System design theory: ten terms

1. **Latency:** time taken to complete a request; example: feed response time.
2. **Throughput:** requests handled per unit time; example: API requests per second.
3. **Load balancing:** distributing traffic across servers; example: routing requests across three API instances.
4. **Caching:** storing reusable results closer to the caller; example: caching a user's first feed page.
5. **Replication:** keeping copies of data on multiple nodes; example: a read replica for reporting.
6. **Partitioning/sharding:** splitting data across storage units; example: partitioning posts by user ID.
7. **Queue:** a buffer for asynchronous work; example: processing image uploads in the background.
8. **Consistency:** how and when readers observe writes; example: a newly published post appearing in a feed.
9. **Availability:** whether a service responds when requested; example: feed reads continuing during a node failure.
10. **Database index:** an auxiliary structure that speeds up selected lookups; example: an index on `(author_id, created_at)`.

### Trade-off: relational database vs key-value store
A relational database is useful when the system needs structured records, joins, constraints, and transactions. A key-value store is useful for simple key-based access with high throughput and flexible value payloads. The choice depends on access patterns and consistency needs rather than a universal ranking.

## C4. A repeatable system-design workflow

Example system: a small social feed service.

1. Clarify users, core use cases, and what is out of scope.
2. Estimate active users, posts per day, read/write ratio, and peak traffic; label estimates as assumptions.
3. Define functional and non-functional requirements such as latency, availability, privacy, and retention.
4. Identify API operations and data entities.
5. Draw a high-level design: client, API, feed service, database, cache, and background queue.
6. Choose storage based on query patterns and consistency requirements.
7. Trace the write path and read path.
8. Identify bottlenecks, failure modes, abuse risks, and monitoring.
9. Compare alternatives and record trade-offs.
10. Review the design with stakeholders and update assumptions after feedback.

A design document should record requirements, assumptions, capacity estimates, diagrams, decisions, rejected alternatives, risks, and open questions.
