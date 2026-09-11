# PostgreSQL Asset Database

PostgreSQL provides the relational asset intelligence layer for the OT Security
Data Platform.

## Core Entities

### Assets

Represents discovered or known OT/ICS systems.

Examples:

- PLC
- SCADA server
- HMI
- Engineering workstation
- Network appliance

### Network Interfaces

Associates assets with:

- IP addresses
- MAC addresses
- Hostnames
- Network interfaces

### Services

Represents network services observed on assets.

Examples:

- Modbus
- EtherNet/IP
- HTTPS
- SSH

### Asset Observations

Stores historical observations of asset state and telemetry.

## Architecture

```text
Zeek
  |
  v
Kafka
  |
  +--------------------+
  |                    |
  v                    v
Telemetry          Asset Context
                         |
                         v
                    PostgreSQL
