# Ingestion Pipeline

The ingestion pipeline converts OT network packet captures into structured
events suitable for downstream streaming and analytics.

## Current Pipeline

PCAP
  |
  v
Zeek
  |
  v
Zeek TSV Logs
  |
  v
Python Parser
  |
  v
JSON Lines

## Data Quality and Reliability

The ingestion pipeline uses Pydantic to validate network connection
events against a canonical event schema.

### Validation

Events are checked for:

- Required fields
- Valid IPv4 and IPv6 addresses
- Valid port ranges
- Non-negative byte and packet counts
- Valid timestamps with timezone information
- Unexpected fields

### Processing Flow

Kafka
  |
  v
Event Validation
  |
  +--> Valid Events --> ClickHouse
  |
  +--> Invalid Events --> Kafka DLQ

### Reliability

- Kafka automatic commits are disabled.
- Offsets are committed after successful processing.
- ClickHouse inserts are performed in batches.
- Invalid events preserve their original payload and source metadata.
- Failed database writes prevent offset commits.

### Delivery Semantics

The current pipeline provides at-least-once processing.

Duplicate handling and idempotent writes are future improvements.
