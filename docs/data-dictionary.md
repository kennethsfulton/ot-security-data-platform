# OT Network Telemetry Data Dictionary

## Connection Event

| Field | Description | Type |
|---|---|---|
| ts | Event timestamp | timestamp |
| uid | Unique connection identifier | string |
| id.orig_h | Source IP address | IPv4/IPv6 |
| id.orig_p | Source port | integer |
| id.resp_h | Destination IP address | IPv4/IPv6 |
| id.resp_p | Destination port | integer |
| proto | Network protocol | string |
| service | Detected application service | string |
| duration | Connection duration | float |
| orig_bytes | Bytes sent by source | integer |
| resp_bytes | Bytes sent by destination | integer |

## Initial Security Relevance

Connection telemetry can support:

- Asset discovery
- Network communication baselining
- Unusual protocol detection
- Port scanning detection
- OT service identification
- Network segmentation analysis
- Threat detection
