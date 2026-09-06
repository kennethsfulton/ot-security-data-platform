# Data

This directory contains local datasets used by the OT Cybersecurity Platform.

## Directory Structure

- `raw/` - Original source data. Never modify raw data.
- `processed/` - Data transformed from raw sources.
- `parquet/` - Analytical Parquet datasets.
- `pcap/` - Network packet captures.
- `archive/` - Archived datasets and historical processing outputs.
- `sample/` - Small samples suitable for development and testing.

## Cyber4OT

Cyber4OT is an industrial control system cybersecurity dataset 
containing routine and malicious OT network traffic.

The research data is available in the GitHub - https://github.com/krzysztof-cabaj/Cyber4OT. 
The provided Cyber4OT dataset contains 96 network traces using PCAP Next Generation file format (.pcapng)

After downloading the dataset, place the files under:

`/data/raw/cyber4ot/`
