# ClickHouse Telemetry Store

ClickHouse provides the analytical telemetry store for the OT Security
Data Platform.

## Responsibility

PostgreSQL stores relational asset intelligence and current asset state.

ClickHouse stores high-volume historical telemetry used for:

- Network analytics
- Communication baselining
- Protocol analysis
- Security detections
- Historical investigation
- Trend analysis

## Data Flow

PCAP
→ Zeek
→ Normalization
→ Kafka
→ ClickHouse

## Primary Table

`ot_security.network_connections`

The table uses the ClickHouse MergeTree engine and is partitioned monthly
by event time.

## Development

Start:

    docker compose -f clickhouse/docker-compose.clickhouse.yml up -d

Stop:

    docker compose -f clickhouse/docker-compose.clickhouse.yml down
