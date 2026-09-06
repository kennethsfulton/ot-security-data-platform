# Architecture

## Objective

The platform is designed to ingest and analyze high-volume OT/ICS
network telemetry while maintaining contextual information about
industrial assets and security events.

## High-Level Flow

PCAP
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
  +--> PostgreSQL
  |
  +--> ClickHouse
  |
  +--> Elasticsearch
  |
  v
dbt
  |
  v
Analytics

Airflow orchestrates batch processing and data-quality workflows.

## Design Principles

1. Raw data remains immutable.
2. Streaming and batch workloads are separated.
3. Structured asset metadata is separated from high-volume telemetry.
4. Data validation occurs before downstream processing.
5. Failed events are isolated through a dead-letter queue.
6. Services are containerized.
7. Production deployment is modeled using Kubernetes.
8. Observability is treated as part of the platform.
