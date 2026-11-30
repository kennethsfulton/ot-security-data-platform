# Platform Architecture

## Objective

Ingest, validate, store, and analyze high-volume OT/ICS network telemetry while maintaining contextual information about industrial assets and security events.

## Current Architecture

```mermaid
flowchart TD
    A[Cyber4OT PCAP] --> B[Zeek]
    B --> C[Python Parser]
    C --> D[Event Normalization]
    D --> E[Kafka Network Connections Topic]
    E --> F[Python Consumer]
    F --> G{Pydantic Validation}
    G -->|Valid| H[ClickHouse]
    G -->|Invalid| I[Kafka Dead-Letter Topic]
    H --> J[SQL Analytics]
    K[PostgreSQL] --> L[Asset Inventory]
```

## Target Architecture

```mermaid
flowchart TD
    A[OT/ICS Telemetry] --> B[Zeek]
    B --> C[Python Ingestion]
    C --> D[Kafka]
    D --> E[Validation and Enrichment]
    F[PostgreSQL Asset Inventory] --> E
    E --> G[ClickHouse]
    E --> H[Elasticsearch]
    E --> I[Dead-Letter Topic]
    G --> J[Historical Analytics]
    H --> K[Kibana]
    L[Airflow] -.-> F
    L -.-> G
    L -.-> H
    M[Platform Metrics] --> N[Prometheus]
    N --> O[Grafana]
```

## Component Responsibilities

| Component | Responsibility | Status |
|---|---|---|
| Zeek | Network telemetry extraction | Implemented |
| Python | Parsing, normalization, and processing | Implemented |
| Pydantic | Event schema validation | Implemented |
| Kafka | Streaming and buffering | Implemented |
| PostgreSQL | Relational asset inventory | Implemented |
| ClickHouse | Historical telemetry analytics | Implemented |
| Elasticsearch | Security event indexing | Planned |
| Kibana | Security investigation and visualization | Planned |
| Airflow | Batch workflow orchestration | Planned |
| Prometheus | Operational metrics | Planned |
| Grafana | Operational monitoring | Planned |
| Docker Compose | Infrastructure deployment | Implemented |
| Kubernetes | Container orchestration | Planned |
| GitHub Actions | Automated CI/CD | Planned |

## Data Storage Strategy

Raw telemetry is retained independently of Kafka.

PostgreSQL maintains structured asset metadata and current asset state.

ClickHouse stores historical network telemetry using ReplacingMergeTree with ingestion_time as its version column.

Elasticsearch will provide searchable security events and support investigative workflows through Kibana.

## Reliability and Delivery Semantics

The platform implements an at-least-once processing strategy.

- Kafka producer idempotence is enabled.
- Consumer offsets are committed after successful downstream processing.
- Invalid events are routed to a dead-letter topic.
- ClickHouse provides logical replay deduplication.
- Analytical queries use FINAL to account for pending physical duplicates.
- Temporary downstream outages can be recovered through retained Kafka messages.

Strict exactly-once processing is not guaranteed.

## Design Principles

1. Preserve raw source data.
2. Separate streaming and batch workloads.
3. Separate relational asset metadata from historical telemetry.
4. Validate events before persistence.
5. Isolate malformed events.
6. Design for replay and recovery.
7. Containerize infrastructure and application services progressively.
8. Treat observability and security as architectural requirements.
9. Validate architectural decisions through automated tests and controlled experiments.
10. Document migrations, limitations, and technical debt.

## Supporting Documentation

- [Performance Benchmarks](benchmarks.md)
- [Engineering Lessons Learned](lessons-learned.md)
- [Technical Debt](technical-debt.md)
- [Data Dictionary](data-dictionary.md)
- [Database Migrations](../clickhouse/migrations/README.md)
