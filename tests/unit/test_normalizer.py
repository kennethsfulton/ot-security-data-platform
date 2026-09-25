from ingestion.src.normalizer import normalize_zeek_connection


def test_normalize_zeek_connection():

    raw = {
        "ts": "1725000000.123",
        "uid": "C123",
        "id.orig_h": "10.10.20.10",
        "id.orig_p": "49152",
        "id.resp_h": "10.10.20.20",
        "id.resp_p": "502",
        "proto": "tcp",
        "service": "modbus",
        "duration": "1.25",
        "orig_bytes": "500",
        "resp_bytes": "750",
        "orig_pkts": "10",
        "resp_pkts": "12",
        "conn_state": "SF",
    }

    event = normalize_zeek_connection(raw)

    assert event["uid"] == "C123"
    assert event["source_ip"] == "10.10.20.10"
    assert event["destination_port"] == 502
    assert event["service"] == "modbus"
    assert event["source_bytes"] == 500

