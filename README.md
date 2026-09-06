# OT Security Data Platform

Data engineering platform for ETL and analysis of industrial OT/ICS cybersecurity telemetry.

## Objective

Build an end-to-end data platform capable of:

- Ingest industrial network telemetry
- Normalize and validate events
- Stream events through Apache Kafka
- Maintain OT asset metadata in PostgreSQL
- Perform high-volume telemetry analytics with ClickHouse
- Index security events in Elasticsearch
- Build analytical models with dbt
- Orchestrate workflows with Apache Airflow
- Deploy services with Docker and Kubernetes
- Provide OT security visibility through dashboards
- Implement basic OT security detections
- Measure platform performance and reliability

## Architecture

PCAP / OT Telemetry
        |
        v
      Zeek
        |
        v
 Python Ingestion
        |
        v
      Kafka
        |
   +----+----+-------------+
   |         |             |
   v         v             v
PostgreSQL ClickHouse Elasticsearch
   |         |             |
   +---------+-------------+
             |
             v
            dbt
             |
             v
        Analytics Layer

Airflow orchestrates batch processing and data-quality workflows.

Docker for containerization and Kubernetes for deployment
and orchestration.

## Dataset

Primary dataset: Cyber4OT

See `data/README.md` for dataset acquisition instructions.

## Technology

- Python
- Apache Kafka
- PostgreSQL
- ClickHouse
- Elasticsearch
- Kibana
- Apache Airflow
- dbt
- Docker
- Kubernetes
- Zeek
- FastAPI
- Neo4j
- Rust
- Prometheus
- Grafana

## Project Status

### Day 1
- [x] Ubuntu Server environment
- [x] Dedicated data storage
- [x] Git repository
- [x] Initial project structure

### Data Ingestion
- [ ] Cyber4OT dataset
- [ ] Zeek processing
- [ ] Python ingestion
- [ ] Kafka producer
- [ ] Data validation

### Data Platform
- [ ] PostgreSQL
- [ ] ClickHouse
- [ ] Elasticsearch
- [ ] dbt
- [ ] Airflow

### Platform
- [ ] Docker Compose
- [ ] Kubernetes
- [ ] Monitoring
- [ ] Performance testing

### Security Analytics
- [ ] Asset inventory
- [ ] OT detections
- [ ] Security alerts
- [ ] Kibana dashboards

### Advanced
- [ ] Rust parser
- [ ] AI-assisted engineering workflow
