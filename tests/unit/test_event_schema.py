import pytest
from pydantic import ValidationError

from ingestion.src.event_schema import NetworkConnectionEvent


def valid_event():
    return {
        "event_time": "2026-09-07T12:00:00+00:00",
        "uid": "C123",
        "source_ip": "10.10.20.10",
        "source_port": 49152,
        "destination_ip": "10.10.20.20",
        "destination_port": 502,
        "protocol": "tcp",
        "service": "modbus",
        "duration": 1.25,
        "source_bytes": 500,
        "destination_bytes": 750,
        "source_packets": 10,
        "destination_packets": 12,
        "connection_state": "SF",
    }


def test_valid_event():
    event = NetworkConnectionEvent(**valid_event())

    assert event.uid == "C123"
    assert event.destination_port == 502


def test_invalid_ip_rejected():
    event = valid_event()
    event["source_ip"] = "not-an-ip"

    with pytest.raises(ValidationError):
        NetworkConnectionEvent(**event)


def test_invalid_port_rejected():
    event = valid_event()
    event["destination_port"] = 70000

    with pytest.raises(ValidationError):
        NetworkConnectionEvent(**event)


def test_negative_bytes_rejected():
    event = valid_event()
    event["source_bytes"] = -100

    with pytest.raises(ValidationError):
        NetworkConnectionEvent(**event)


def test_unexpected_field_rejected():
    event = valid_event()
    event["unexpected_field"] = "unexpected"

    with pytest.raises(ValidationError):
        NetworkConnectionEvent(**event)

def test_naive_timestamp_rejected():
    event = valid_event()
    event["event_time"] = "2026-09-07T12:00:00"

    with pytest.raises(ValidationError):
        NetworkConnectionEvent(**event)
