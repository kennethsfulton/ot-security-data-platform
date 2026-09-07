import json

from confluent_kafka import Consumer


class KafkaEventConsumer:
    """Kafka consumer for OT security telemetry."""

    def __init__(
        self,
        bootstrap_servers: str,
        topic: str,
        group_id: str,
    ) -> None:
        self.topic = topic

        self.consumer = Consumer(
            {
                "bootstrap.servers": bootstrap_servers,
                "group.id": group_id,
                "auto.offset.reset": "earliest",
            }
        )

        self.consumer.subscribe([topic])

    def consume(self) -> None:
        try:
            while True:
                message = self.consumer.poll(1.0)

                if message is None:
                    continue

                if message.error():
                    print(f"Kafka error: {message.error()}")
                    continue

                event = json.loads(
                    message.value().decode("utf-8")
                )

                print(
                    f"Received event: "
                    f"{event}"
                )

        except KeyboardInterrupt:
            pass

        finally:
            self.consumer.close()


if __name__ == "__main__":
    consumer = KafkaEventConsumer(
        bootstrap_servers="localhost:9092",
        topic="ot.network.connections",
        group_id="ot-security-consumer",
    )

    consumer.consume()
