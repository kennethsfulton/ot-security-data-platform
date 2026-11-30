# ClickHouse Telemetry Store

ClickHouse provides the historical analytical telemetry store for the OT Security Data Platform.

## Responsibilities

PostgreSQL stores relational asset intelligence and current asset state.

ClickHouse stores historical telemetry used for:

- Network analytics
- Communication baselining
- Protocol analysis
- Security detections
- Historical investigation
- Trend analysis

## Data Flow

```mermaid
flowchart LR
    A[Zeek] --> B[Python]
    B --> C[Kafka]
    C --> D[Consumer]
    D --> E[ClickHouse]
```

## Primary Table

`ot_security.network_connections`

| Property | Configuration |
|---|---|
| Engine | ReplacingMergeTree |
| Version column | ingestion_time |
| Partitioning | Monthly by event time |
| Index granularity | 8192 |

The sorting key consists of:

- Event date
- Source IP
- Destination IP
- Event timestamp
- Event UID

Records sharing the same sorting key are eligible for replacement during background merges.

Analytical queries use FINAL to obtain logically deduplicated results before physical consolidation completes.

## Development

Start ClickHouse:

```bash
docker compose -f clickhouse/docker-compose.clickhouse.yml up -d
```

Stop ClickHouse:

```bash
docker compose -f clickhouse/docker-compose.clickhouse.yml down
```

## Analytical Queries

The queries directory contains SQL for:

- Ingestion metrics
- OT protocol activity
- Top network services
- Top network talkers

## Database Migrations

The original MergeTree datastore was migrated to ReplacingMergeTree to mitigate duplicate telemetry resulting from historical replay.

See [Database Migrations](migrations/README.md) for preparation, validation, cutover, and rollback procedures.

## Reliability

The Kafka consumer commits offsets after successful downstream processing.

Controlled outage testing demonstrated that pending events remained available in Kafka while ClickHouse was unavailable and were successfully processed following service restoration.

## Limitations

- Physical duplicates may temporarily remain.
- FINAL introduces query-time processing overhead.
- Event identity is not yet source-aware.
- Logical deduplication does not establish strict exactly-once delivery.
- Migration scripts require independent execution testing.
