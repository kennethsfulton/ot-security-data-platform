import argparse

from kafka_producer import KafkaEventProducer
from zeek_parser import parse_zeek_log


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Send Zeek connection events to Kafka"
    )

    parser.add_argument(
        "input",
        help="Path to Zeek conn.log",
    )

    args = parser.parse_args()

    records = parse_zeek_log(args.input)

    producer = KafkaEventProducer(
        bootstrap_servers="localhost:9092",
        topic="ot.network.connections",
    )

    for record in records:
        key = record.get("id.orig_h")

        producer.send(
            event=record,
            key=key,
        )

    producer.flush()

    print(f"Sent {len(records)} events to Kafka")


if __name__ == "__main__":
    main()
