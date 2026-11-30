# Performance Benchmarks

## November 29, 2026 — Ingestion and Replay Benchmark

### Test Environment

| Component | Configuration |
|---|---|
| Processor | Intel Core i3-12100 |
| CPU | 4 cores / 8 threads |
| Memory | 32 GB DDR4 |
| Operating system | Ubuntu 22.04.5 LTS |
| ClickHouse | 25.8.33.6 |
| Kafka brokers | 1 |
| Kafka partitions | 3 |
| Consumer instances | 1 |
| Consumer batch size | 100 |
| Deployment | Docker |

### Ingestion Performance

| Metric | Initial replay | Large replay |
|---|---:|---:|
| Input events | 10,599 | 105,990 |
| Producer execution time | 1.101 s | 1.229 s |
| Producer throughput | 9,627 events/s | 86,267 events/s |
| End-to-end execution time | Not measured | 19.698 s |
| End-to-end throughput | Not measured | 5,381 events/s |
| Producer delivery failures | 0 | 0 |
| Invalid events | 0 | 0 |
| Final consumer lag | 0 | 0 |
| Additional logical records | 0 | 0 |

### Query Performance

Five executions of a protocol aggregation query were performed with and without FINAL.

| Metric | Without FINAL | With FINAL |
|---|---:|---:|
| Mean execution time | 2.0 ms | 2.4 ms |
| Median execution time | 2.0 ms | 2.0 ms |
| Maximum observed time | 2.0 ms | 3.0 ms |

FINAL produced accurate logical counts despite pending physical duplicates.

### Datastore Modernization

| Metric | Original table | Migrated table |
|---|---:|---:|
| Physical records after initial migration | 21,200 | 10,601 |
| Storage footprint | 383.72 KiB | 311.35 KiB |

The initial migration reduced physical records by approximately 50% and measured storage consumption by approximately 19%.

### Resource Utilization

| Service | Before benchmark | After benchmark |
|---|---:|---:|
| Kafka | 1.155 GiB | 1.164 GiB |
| ClickHouse | 1.114 GiB | 1.202 GiB |
| PostgreSQL | 44.19 MiB | 44.18 MiB |

### Failure and Recovery Testing

ClickHouse was deliberately stopped while the Kafka consumer was running.

- Published 250 events during the outage.
- Observed consumer failure during database insertion preparation.
- Verified that committed Kafka offsets remained unchanged.
- Verified that all 250 events remained pending in Kafka.
- Restarted ClickHouse and the consumer.
- Successfully processed all 250 pending events.
- Verified zero consumer lag.
- Confirmed unchanged logical analytical results.

### Conclusions

The platform demonstrated successful ingestion, replay deduplication, offset management, and recovery from temporary downstream service unavailability.

The consumer and persistence path represents the primary candidate for additional performance profiling.

### Benchmark Limitations

- The large dataset contains ten repetitions of the original dataset rather than 105,990 distinct events.
- Results represent short-duration tests, not maximum sustainable throughput.
- Resource measurements are snapshots rather than peak utilization.
- End-to-end timing was approximated using consumer batch completion logs.
- Initial producer timing included a transient Kafka coordinator retry.
- Query timings were measured on a small dataset.
- The deployment uses a single server and Kafka broker.
- Logical deduplication does not establish strict exactly-once processing.
