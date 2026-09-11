import os

import psycopg


class Database:
    """PostgreSQL connection manager."""

    def __init__(
        self,
        host: str = "localhost",
        port: int = 5432,
        database: str = "ot_security",
        user: str = "ot_platform",
        password: str = "ot_platform_dev",
    ) -> None:
        self.connection_string = (
            f"host={host} "
            f"port={port} "
            f"dbname={database} "
            f"user={user} "
            f"password={password}"
        )

    def connect(self):
        return psycopg.connect(self.connection_string)

    def get_assets(self) -> list[dict]:
        with self.connect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT
                        id,
                        asset_name,
                        asset_type,
                        vendor,
                        model,
                        criticality
                    FROM assets
                    ORDER BY asset_name
                    """
                )

                columns = [
                    description.name
                    for description in cursor.description
                ]

                return [
                    dict(zip(columns, row))
                    for row in cursor.fetchall()
                ]
