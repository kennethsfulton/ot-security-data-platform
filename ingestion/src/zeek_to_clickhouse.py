import argparse

from ingestion.src.clickhouse_repository import ClickHouseRepository
from ingestion.src.normalizer import normalize_zeek_connection
from ingestion.src.zeek_parser import parse_zeek_log


def main() -> None:

    parser = argparse.ArgumentParser(
        description="Load Zeek connection events into ClickHouse"
    )

    parser.add_argument(
        "input",
        help="Path to Zeek conn.log",
    )

    args = parser.parse_args()

    records = parse_zeek_log(args.input)

    events = [
        normalize_zeek_connection(record)
        for record in records
    ]

    repository = ClickHouseRepository()

    repository.insert_connections(events)

    print(
        f"Inserted {len(events)} network connections "
        f"into ClickHouse"
    )


if __name__ == "__main__":
    main()
