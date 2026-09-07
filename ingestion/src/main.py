import argparse

from zeek_parser import parse_zeek_log, write_json


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert Zeek logs into JSON Lines"
    )

    parser.add_argument(
        "input",
        help="Path to Zeek log"
    )

    parser.add_argument(
        "output",
        help="Output JSON Lines file"
    )

    args = parser.parse_args()

    records = parse_zeek_log(args.input)

    write_json(records, args.output)

    print(f"Processed {len(records)} records")


if __name__ == "__main__":
    main()
