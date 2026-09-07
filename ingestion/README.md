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

## Example

```bash
zeek -r example.pcap
