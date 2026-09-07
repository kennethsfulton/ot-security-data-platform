from pathlib import Path

from ingestion.src.zeek_parser import parse_zeek_log


def test_parse_zeek_log(tmp_path: Path):
    log = tmp_path / "conn.log"

    log.write_text(
        "#fields\tts\tuid\tid.orig_h\tid.resp_h\n"
        "#types\ttime\tstring\taddr\taddr\n"
        "123.45\tC123\t10.0.0.1\t10.0.0.2\n"
    )

    records = parse_zeek_log(str(log))

    assert len(records) == 1
    assert records[0]["uid"] == "C123"
    assert records[0]["id.orig_h"] == "10.0.0.1"
