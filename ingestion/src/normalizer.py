from datetime import datetime, timezone


def safe_int(value, default=0):
    if value in (None, "", "-"):
        return default

    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def safe_float(value, default=0.0):
    if value in (None, "", "-"):
        return default

    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def normalize_zeek_connection(record: dict) -> dict:
    timestamp = float(record["ts"])

    event_time = datetime.fromtimestamp(
        timestamp,
        tz=timezone.utc,
    )

    return {
        "event_time": event_time,
        "uid": record.get("uid", ""),

        "source_ip": record.get("id.orig_h", "::"),
        "source_port": safe_int(record.get("id.orig_p")),

        "destination_ip": record.get("id.resp_h", "::"),
        "destination_port": safe_int(record.get("id.resp_p")),

        "protocol": record.get("proto", ""),
        "service": record.get("service", ""),

        "duration": safe_float(record.get("duration")),

        "source_bytes": safe_int(record.get("orig_bytes")),
        "destination_bytes": safe_int(record.get("resp_bytes")),

        "source_packets": safe_int(record.get("orig_pkts")),
        "destination_packets": safe_int(record.get("resp_pkts")),

        "connection_state": record.get("conn_state", ""),
    }

