-- Migration 002: Prepare replay-deduplicated telemetry table.
--
-- Prerequisites:
--   1. Stop all telemetry writers.
--   2. Verify the source table uses MergeTree.
--   3. Verify the database uses the Atomic engine.
--   4. Verify staging and legacy tables do not exist.
--   5. Ensure sufficient storage and a recoverable backup.
--
-- Do not execute against an already migrated deployment.

CREATE TABLE ot_security.network_connections_v2
AS ot_security.network_connections
ENGINE = ReplacingMergeTree(ingestion_time)
PARTITION BY toYYYYMM(event_time)
ORDER BY (
    toDate(event_time),
    source_ip,
    destination_ip,
    event_time,
    uid
)
SETTINGS index_granularity = 8192;

INSERT INTO ot_security.network_connections_v2
SELECT *
FROM ot_security.network_connections;
