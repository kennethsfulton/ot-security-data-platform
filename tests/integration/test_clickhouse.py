from ingestion.src.clickhouse_repository import ClickHouseRepository


def test_clickhouse_connection():

    repository = ClickHouseRepository()

    assert repository.ping() is True
