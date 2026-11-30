# Engineering Lessons Learned

## Day 7 — Reliability, Data Integrity, and Performance

### 1. Historical Replay Can Inflate Analytical Results

**Finding:** The original ClickHouse table contained 21,200 physical records representing 10,601 distinct telemetry payloads.

**Root cause:** Evidence indicated that the same historical dataset had been ingested through multiple ingestion runs.

**Resolution:** Migrated the datastore from MergeTree to ReplacingMergeTree using ingestion_time as the version column and an expanded sorting key.

**Lesson:** Replay behavior must be considered when designing event identity and datastore architecture.

### 2. Event Identity Requires More Than a UID

**Finding:** Two records shared the UID TEST001 but represented distinct events.

**Resolution:** Included event timestamp, source IP, destination IP, and UID in the replacement key.

**Lesson:** Deduplication based solely on UID can discard legitimate records. A production implementation should incorporate source-aware event identity.

### 3. Physical and Logical Deduplication Are Different

**Finding:** ReplacingMergeTree can retain physical duplicates until background merges occur.

**Resolution:** Updated analytical queries to use FINAL.

**Lesson:** Storage-engine behavior must be understood when defining analytical correctness.

### 4. Kafka Retention Is Not Permanent Storage

**Finding:** Historical Kafka messages and consumer group offsets were no longer available following an extended period of inactivity.

**Likely cause:** Default seven-day message and offset retention settings.

**Resolution:** Retained the existing development retention configuration and preserved historical source files independently.

**Lesson:** Retention policies must align with recovery objectives and historical replay requirements.

### 5. Offset Commits Must Follow Successful Persistence

**Finding:** Committing offsets before successful downstream processing could result in unrecoverable skipped messages.

**Resolution:** Retained manual offset commits after successful database and dead-letter processing. Added validation of partition-level commit results.

**Lesson:** Consumer offset management is fundamental to at-least-once delivery architectures.

### 6. Producer Reliability Requires Explicit Configuration

**Resolution:** Enabled Kafka producer idempotence, configured acknowledgments, and added explicit delivery failure handling.

**Lesson:** Successful application execution does not necessarily imply successful message delivery.

### 7. Error Handling Must Preserve Message Context

**Finding:** Malformed UTF-8 and null Kafka payloads exposed weaknesses in error handling.

**Resolution:** Initialized payload state independently for each message and improved dead-letter routing.

**Lesson:** Error-handling paths require dedicated regression tests.

### 8. Test Coverage Should Prioritize Critical Paths

**Finding:** Initial statement coverage was 29%, with no coverage of the primary Kafka-to-ClickHouse consumer.

**Resolution:** Added 11 consumer unit tests.

**Results:**

- Automated tests increased from 11 to 22.
- Overall statement coverage increased from 29% to 52%.
- Consumer statement coverage increased from 0% to 85%.

**Lesson:** Coverage is most valuable when it targets failure-prone and business-critical behavior.

### 9. Benchmark the Complete Pipeline

**Finding:** Producer throughput substantially exceeded end-to-end processing throughput.

**Lesson:** Component-level performance measurements cannot substitute for end-to-end benchmarks. Additional profiling is required to identify specific bottlenecks.

### 10. Recovery Behavior Must Be Tested

**Finding:** During a simulated ClickHouse outage, the consumer exited without advancing offsets.

**Resolution:** Restored ClickHouse and restarted the consumer, recovering all 250 pending events.

**Lesson:** Controlled failure testing provides stronger evidence of recovery behavior than architectural assumptions alone.

### 11. Database Migrations Must Be Reproducible

**Resolution:** Created separate preparation, validation, cutover, and rollback scripts.

**Lesson:** Schema modernization requires validation, maintenance planning, and a recovery strategy. The scripts require independent execution testing.

### 12. Operational Metrics Must Reflect Actual Behavior

**Finding:** Consumer metrics reported zero received messages following a failed batch because metrics were updated only after successful processing.

**Lesson:** Received, attempted, validated, persisted, failed, and committed events should be measured independently.
