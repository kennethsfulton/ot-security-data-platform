# Technical Debt and Engineering Backlog

## Reliability and Data Integrity

| ID | Issue | Priority | Status |
|---|---|---|---|
| TD-001 | Duplicate telemetry from historical replay | High | Mitigated |
| TD-002 | Consumer starts at latest offset when no committed offset exists | High | Resolved |
| TD-003 | Incorrect dead-letter payload attribution | High | Resolved |
| TD-004 | Unchecked partition-level offset commit errors | High | Resolved |
| TD-005 | Unintended batch retry during exception cleanup | High | Partially resolved |
| TD-006 | Source-aware event identity | High | Open |
| TD-007 | Silent normalization of malformed numeric values | High | Open |
| TD-008 | Bounded consumer retry and backoff | High | Open |
| TD-009 | Duplicate dead-letter records during replay | Medium | Open |
| TD-010 | Exact preservation of malformed binary payloads | Medium | Open |
| TD-011 | Consumer rebalance and fatal poll error handling | High | Open |

## Infrastructure and Security

| ID | Issue | Priority | Status |
|---|---|---|---|
| TD-012 | Single Kafka broker and replication factor of one | Medium | Accepted lab limitation |
| TD-013 | Database ports exposed on host interfaces | High | Open |
| TD-014 | Hardcoded development credentials | High | Open |
| TD-015 | Automated service recovery | High | Open |
| TD-016 | Backup and restore validation | High | Open |
| TD-017 | Configurable Kafka retention policies | Medium | Open |
| TD-018 | Independent migration script execution testing | High | Open |

## Performance and Observability

| ID | Issue | Priority | Status |
|---|---|---|---|
| TD-019 | Consumer batch size optimization | Medium | Open |
| TD-020 | Prometheus metrics integration | High | Planned |
| TD-021 | Grafana operational dashboards | High | Planned |
| TD-022 | Structured application logging | Medium | Open |
| TD-023 | Sustained ingestion benchmark | Medium | Open |
| TD-024 | Million-event distinct telemetry benchmark | Medium | Open |
| TD-025 | Multiple consumer instance evaluation | Medium | Open |
| TD-026 | Kafka compression evaluation | Low | Open |

## Testing and Deployment

| ID | Issue | Priority | Status |
|---|---|---|---|
| TD-027 | Overall statement coverage of 52% | Medium | In progress |
| TD-028 | Missing automated end-to-end integration tests | High | Open |
| TD-029 | Automated CI/CD pipeline | High | Planned |
| TD-030 | Kubernetes deployment | Medium | Planned |
| TD-031 | Failure after insertion but before offset commit | High | Open |
| TD-032 | Reproducible test dependency installation | Medium | Open |

## Planned Platform Capabilities

| ID | Capability | Status |
|---|---|---|
| FE-001 | Elasticsearch event indexing | Planned |
| FE-002 | Kibana security analytics | Planned |
| FE-003 | Airflow workflow orchestration | Planned |
| FE-004 | PostgreSQL asset enrichment | Planned |
| FE-005 | OT protocol detection rules | Planned |
| FE-006 | Security alert generation | Planned |
| FE-007 | Prometheus and Grafana monitoring | Planned |

## Prioritization

High-priority issues affect data integrity, security, recovery, or critical operational behavior.

Medium-priority issues improve scalability, maintainability, and operational maturity.

Low-priority issues represent optimizations that should follow establishment of reliable baseline functionality.
