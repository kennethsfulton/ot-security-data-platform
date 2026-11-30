# OT Security Data Platform

A data engineering platform for ingesting, processing, storing, and analyzing operational technology (OT) and industrial control system (ICS) cybersecurity telemetry.

## Objective

Develop a scalable and reliable data platform that supports industrial asset intelligence, historical network analytics, security event investigation, and threat detection.

The project emphasizes:

- Distributed telemetry ingestion
- Event normalization and validation
- Streaming data processing
- Datastore modernization
- Data integrity and replay deduplication
- Infrastructure reliability
- Security analytics
- Automated testing and deployment
- Performance benchmarking

## Architecture

### Current Implementation

```mermaid
flowchart TD
    A[Cyber4OT PCAP] --> B[Zeek Telemetry]
    B --> C[Python Parser and Normalizer]
    C --> D[Apache Kafka]
    D --> E[Python Consumer]
    E --> F{Pydantic Validation}
    F -->|Valid| G[ClickHouse]
    F -->|Invalid| H[Kafka Dead-Letter Topic]
    G --> I[SQL Telemetry Analytics]
    J[PostgreSQL] --> K[Asset Inventory]
```

### Target Architecture

```mermaid
flowchart TD
    A[OT/ICS Network Telemetry] --> B[Zeek]
    B --> C[Python Ingestion]
    C --> D[Apache Kafka]
    D --> E[Validation and Processing]
    E --> F[ClickHouse]
    E --> G[Elasticsearch]
    E --> H[Dead-Letter Topic]
    I[PostgreSQL Asset Inventory] --> E
    F --> J[Historical Analytics]
    G --> K[Kibana Security Analytics]
    L[Apache Airflow] -.-> I
    L -.-> F
    L -.-> G
    M[Prometheus] --> N[Grafana]
    O[Docker and Kubernetes] -.-> E
```

## Technology Stack

| Technology | Responsibility | Status |
|---|---|---|
| Zeek | Network telemetry extraction | Implemented |
| Python | Ingestion and processing | Implemented |
| Pydantic | Event validation | Implemented |
| Apache Kafka | Distributed event streaming | Implemented |
| PostgreSQL | Relational asset inventory | Implemented |
| ClickHouse | Historical telemetry analytics | Implemented |
| Docker Compose | Infrastructure deployment | Implemented |
| pytest | Automated testing | Implemented |
| Elasticsearch | Security event indexing | Planned |
| Kibana | Security analytics and investigation | Planned |
| Apache Airflow | Workflow orchestration | Planned |
| Prometheus | Operational metrics | Planned |
| Grafana | Operational dashboards | Planned |
| Kubernetes | Container orchestration | Planned |
| GitHub Actions | Automated CI/CD | Planned |

## Engineering Results

### Performance

| Metric | Measured Result |
|---|---:|
| Benchmark events | 105,990 |
| Producer throughput | 86,
