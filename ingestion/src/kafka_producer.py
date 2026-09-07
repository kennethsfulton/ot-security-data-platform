import json
from typing import Callable, Optional

from confluent_kafka import Producer


class KafkaEventProducer:
    """Kafka producer for OT security telemetry."""

    def __init__(
        self,
        bootstrap_servers: str,
        topic: str,
    ) -> None:
        self.topic = topic

        self.producer = Producer(
            {
                "bootstrap.servers": bootstrap_servers,
                "client.id": "ot-security-ingestion",
            }
        )

    def _delivery_callback(self, error, message) -> None:
        if error is not None:
            print(f"Kafka delivery failed: {error}")
        else:
            print(
                f"Delivered event to "
                f"{message.topic()} [{message.partition()}]"
            )

    def send(
        self,
        event: dict,
        key: Optional[str] = None,
    ) -> None:
        payload = json.dumps(event).encode("utf-8")

        self.producer.produce(
            topic=self.topic,
            key=key,
            value=payload,
            on_delivery=self._delivery_callback,
        )

        self.producer.poll(0)

    def flush(self) -> None:
        self.producer.flush()
