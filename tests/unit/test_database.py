from ingestion.src.database import Database


def test_database_returns_assets():
    database = Database()

    assets = database.get_assets()

    assert len(assets) >= 4

    names = {
        asset["asset_name"]
        for asset in assets
    }

    assert "PLC-001" in names
    assert "PLC-002" in names
    assert "SCADA-001" in names
    assert "HMI-001" in names
