import argparse
import json

from confluent_kafka import Producer

from ingestion.src.normalizer import normalize_zeek_connection
from ingestion.src.zeek_parser import parse_zeek_log


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Publish normalized Zeek events to Kafka"
    )

    parser.add_argument("input", help="Path to Zeek conn.log")

    args = parser.parse_args()

    records = parse_zeek_log(args.input)

    producer = Producer({
        "bootstrap.servers": "localhost:9092",
        "client.id": "ot-network-ingestion",
        "enable.idempotence": True,
        "acks": "all",
    })

    delivered = 0
    failed = 0

    def delivery_callback(error, message):
        nonlocal delivered, failed

        if error:
            failed += 1
            print(f"Delivery failed: {error}")
        else:
            delivered += 1

    for record in records:
        try:
            event = normalize_zeek_connection(record)

            payload = json.dumps(
                event,
                default=lambda value: value.isoformat()
            )

            producer.produce(
                topic="ot.network.connections",
                key=event.get("uid"),
                value=payload,
                on_delivery=delivery_callback,
            )

            producer.poll(0)

        except BufferError:
            while True:
                producer.poll(1)

                try:
                    producer.produce(
                        topic="ot.network.connections",
                        key=event.get("uid"),
                        value=payload,
                        on_delivery=delivery_callback,
                    )
                    break
                except BufferError:
                    continue

    outstanding = producer.flush(30)

    if outstanding:
        raise RuntimeError(
            f"{outstanding} Kafka messages were not delivered"
        )

    print(f"Delivered: {delivered}")
    print(f"Failed: {failed}")

    if failed:
        raise RuntimeError(
            f"{failed} Kafka messages failed delivery"
        )

if __name__ == "__main__":
    main()
