CREATE TABLE IF NOT EXISTS ot_security.network_connections
(
    event_time DateTime64(3, 'UTC'),

    uid String,

    source_ip IPv6,
    source_port UInt16,

    destination_ip IPv6,
    destination_port UInt16,

    protocol LowCardinality(String),
    service LowCardinality(String),

    duration Float64,

    source_bytes UInt64,
    destination_bytes UInt64,

    source_packets UInt64,
    destination_packets UInt64,

    connection_state LowCardinality(String),

    source_asset_id Nullable(UUID),
    destination_asset_id Nullable(UUID),

    ingestion_time DateTime64(3, 'UTC')
        DEFAULT now64(3)
)
ENGINE = ReplacingMergeTree(ingestion_time)
PARTITION BY toYYYYMM(event_time)
ORDER BY (
    toDate(event_time),
    source_ip,
    destination_ip,
    event_time,
    uid
)
