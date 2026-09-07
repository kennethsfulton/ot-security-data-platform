REQUIRED_FIELDS = {
    "ts",
    "uid",
    "id.orig_h",
    "id.resp_h",
    "proto",
}


def validate_connection(record: dict) -> list[str]:
    """Return validation errors for Zeek connection record."""

    errors = []

    missing = REQUIRED_FIELDS - record.keys()

    if missing:
        errors.append(
            f"Missing required fields: {sorted(missing)}"
        )

    if "id.orig_p" in record:
        try:
            port = int(record["id.orig_p"])

            if not 0 <= port <= 65535:
                errors.append("Invalid source port")

        except ValueError:
            errors.append("Source port is not an integer")

    return errors
