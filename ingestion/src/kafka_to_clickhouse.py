import json
from datetime import datetime, timezone

from confluent_kafka import Consumer, Producer, TopicPartition

from ingestion.src.event_schema import NetworkConnectionEvent
from ingestion.src.clickhouse_repository import ClickHouseRepository


class KafkaToClickHouse:
    """Validate Kafka events and route them to ClickHouse or the DLQ."""

    def __init__(self, batch_size: int = 100):
        self.batch_size = batch_size

        self.consumer = Consumer({
            "bootstrap.servers": "localhost:9092",
            "group.id": "ot-clickhouse-writer",
            "auto.offset.reset": "earliest",
            "enable.auto.commit": False,
            "enable.auto.offset.store": False,
        })

        self.dlq_producer = Producer({
            "bootstrap.servers": "localhost:9092",
            "client.id": "ot-dead-letter-producer",
        })

        self.clickhouse = ClickHouseRepository()

        self.consumer.subscribe(["ot.network.connections"])

        self.metrics = {
            "received": 0,
            "valid": 0,
            "invalid": 0,
            "inserted": 0,
            "batches": 0,
        }

    def send_to_dlq(self, message, payload, error):
        dlq_event = {
            "original_payload": payload,
            "error": error,
            "source_topic": message.topic(),
            "source_partition": message.partition(),
            "source_offset": message.offset(),
            "failed_at": datetime.now(timezone.utc).isoformat(),
        }

        delivery_errors = []

        def callback(err, msg):
            if err:
                delivery_errors.append(str(err))

        self.dlq_producer.produce(
            topic="ot.dlq",
            key=f"{message.topic()}:{message.partition()}:{message.offset()}",
            value=json.dumps(dlq_event),
            on_delivery=callback,
        )

        outstanding = self.dlq_producer.flush(10)

        if outstanding or delivery_errors:
            raise RuntimeError(
                f"DLQ delivery failed: {delivery_errors}"
            )

    def process_batch(self, messages):
        valid_events = []
        valid_count = 0
        invalid_count = 0

        for message in messages:
            raw_bytes = message.value()
            payload = None

            try:
                if raw_bytes is None:
                    raise ValueError("Kafka message has no payload")

                payload = raw_bytes.decode("utf-8")
                raw_event = json.loads(payload)

                event = NetworkConnectionEvent.model_validate(raw_event)
                valid_events.append(event)

            except (ValueError, TypeError) as exc:
                if payload is None and raw_bytes is not None:
                    payload = raw_bytes.decode(
                        "utf-8",
                        errors="replace",
                    )

                self.send_to_dlq(message, payload, str(exc))
                invalid_count += 1

        # Persist valid events before acknowledging Kafka offsets.
        if valid_events:
            rows = []

            for event in valid_events:
                rows.append({
                    "event_time": event.event_time,
                    "uid": event.uid,
                    "source_ip": str(event.source_ip),
                    "source_port": event.source_port,
                    "destination_ip": str(event.destination_ip),
                    "destination_port": event.destination_port,
                    "protocol": event.protocol,
                    "service": event.service,
                    "duration": event.duration,
                    "source_bytes": event.source_bytes,
                    "destination_bytes": event.destination_bytes,
                    "source_packets": event.source_packets,
                    "destination_packets": event.destination_packets,
                    "connection_state": event.connection_state,
                })

            self.clickhouse.insert_connections(rows)
            valid_count = len(rows)

        # Commit only after valid inserts and DLQ writes succeed.
        offsets = {}

        for message in messages:
            key = (message.topic(), message.partition())
            next_offset = message.offset() + 1

            offsets[key] = max(
                offsets.get(key, 0),
                next_offset,
            )

        partitions = [
            TopicPartition(topic, partition, offset)
            for (topic, partition), offset in offsets.items()
        ]

        committed = self.consumer.commit(
            offsets=partitions,
            asynchronous=False,
        )

        for partition in committed:
            if partition.error is not None:
                raise RuntimeError(
                    f"Offset commit failed for "
                    f"{partition.topic}:{partition.partition}: "
                    f"{partition.error}"
                )

        self.metrics["received"] += len(messages)
        self.metrics["valid"] += valid_count
        self.metrics["invalid"] += invalid_count
        self.metrics["inserted"] += valid_count
        self.metrics["batches"] += 1

        print(
            f"Batch processed: {len(messages)} received, "
            f"{valid_count} valid, {invalid_count} invalid"
        )

    def run(self):
        batch = []

        print("Kafka-to-ClickHouse consumer started")

        try:
            while True:
                message = self.consumer.poll(1.0)

                if message is None:
                    if batch:
                        self.process_batch(batch)
                        batch = []
                    continue

                if message.error():
                    print(f"Kafka consumer error: {message.error()}")
                    continue

                batch.append(message)

                if len(batch) >= self.batch_size:
                    self.process_batch(batch)
                    batch = []

        except KeyboardInterrupt:
            print("Stopping consumer")

            if batch:
                self.process_batch(batch)
                batch = []

        finally:
            self.consumer.close()
            print("Final metrics:", self.metrics)


if __name__ == "__main__":
    KafkaToClickHouse(batch_size=100).run()
