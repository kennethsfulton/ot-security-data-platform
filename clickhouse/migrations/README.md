# ClickHouse Database Migrations

## Migration 002 — Replay Deduplication

### Objective

Modernize the network telemetry datastore from MergeTree to ReplacingMergeTree to prevent repeated ingestion of historical telemetry from inflating analytical results.

### Migration strategy

1. Stop all telemetry writers.
2. Verify the database uses the Atomic engine.
3. Verify the source table uses MergeTree.
4. Verify staging and legacy tables do not exist.
5. Create a recoverable backup.
6. Execute the preparation script.
7. Execute the validation script.
8. Review logical record counts, conflicting payloads, and data integrity.
9. Approve and execute the cutover script.
10. Verify the modernized table and analytical queries.
11. Resume telemetry ingestion.

### Migration files

| File | Purpose |
|---|---|
| 002_prepare_replacing_merge_tree.sql | Create and populate staging table |
| 002_validate_replacing_merge_tree.sql | Validate logical counts and payload conflicts |
| 002_cutover_replacing_merge_tree.sql | Exchange active and staging tables |
| 002_rollback_replacing_merge_tree.sql | Restore legacy table when safe |

### Deduplication behavior

ReplacingMergeTree uses ingestion_time as the version column. Records sharing the same sorting key are eligible for replacement during background merges.

Analytical queries use FINAL to obtain logically deduplicated results before physical consolidation completes.

### Rollback

The original MergeTree table is retained as network_connections_legacy.

Direct rollback is appropriate only when no new writes have occurred after cutover. Otherwise, post-migration records must be reconciled before restoring the legacy table.

### Known limitations

- Physical duplicates may remain until background merges occur.
- The sorting key is not a globally unique, source-aware event identifier.
- Conflicting payloads sharing a sorting key require investigation.
- Equal version timestamps do not establish a deterministic business-level conflict resolution policy.
- Logical deduplication does not provide strict exactly-once processing.
- The migration requires a controlled maintenance window.
- Migration scripts require operator validation and are not automatically rerunnable.

### Validation history

The manual migration was successfully performed on November 29, 2026. Subsequent replay and outage recovery tests preserved logical analytical results.

The version-controlled migration scripts document that procedure but require independent execution testing in a disposable environment before use in production.
