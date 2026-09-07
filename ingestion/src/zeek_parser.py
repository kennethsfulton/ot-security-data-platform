from pathlib import Path
import json


def parse_zeek_log(path: str) -> list[dict]:
    """Parse a Zeek TSV log into a list of dictionaries."""

    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(path)

    fields = None
    records = []

    with file_path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.rstrip("\n")

            if line.startswith("#fields"):
                fields = line.split("\t")[1:]
                continue

            if line.startswith("#"):
                continue

            if not line:
                continue

            if fields is None:
                raise ValueError("Zeek log does not contain a #fields header")

            values = line.split("\t")

            if len(values) != len(fields):
                continue

            records.append(dict(zip(fields, values)))

    return records


def write_json(records: list[dict], output_path: str) -> None:
    """Write normalized records to JSON Lines."""

    output = Path(output_path)

    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open("w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record) + "\n")
