import clickhouse_connect


class ClickHouseRepository:
    """ClickHouse repository for OT network telemetry."""

    def __init__(
        self,
        host: str = "localhost",
        port: int = 8123,
        database: str = "ot_security",
        username: str = "ot_platform",
        password: str = "ot_platform_dev",
    ) -> None:

        self.client = clickhouse_connect.get_client(
            host=host,
            port=port,
            database=database,
            username=username,
            password=password,
        )

    def ping(self) -> bool:
        result = self.client.command("SELECT 1")
        return result == 1

    def count_connections(self) -> int:
        return self.client.command(
            "SELECT count() FROM network_connections FINAL"
        )

    def insert_connections(self, events: list[dict]) -> None:

        if not events:
            return

        columns = [
            "event_time",
            "uid",
            "source_ip",
            "source_port",
            "destination_ip",
            "destination_port",
            "protocol",
            "service",
            "duration",
            "source_bytes",
            "destination_bytes",
            "source_packets",
            "destination_packets",
            "connection_state",
        ]

        rows = [
            [event[column] for column in columns]
            for event in events
        ]

        self.client.insert(
            "network_connections",
            rows,
            column_names=columns,
        )
