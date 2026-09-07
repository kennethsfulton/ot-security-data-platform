# Kafka

Apache Kafka serves as the event streaming platform for the OT Security Data Platform.

## Topics

| Topic | Purpose |
|---|---|
| `ot.network.connections` | Zeek connection telemetry |
| `ot.network.dns` | DNS telemetry |
| `ot.assets` | OT asset events |
| `ot.security.alerts` | Security detection events |
| `ot.dlq` | Invalid or failed events |

## Architecture

```text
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
  +--> Detection Engine
