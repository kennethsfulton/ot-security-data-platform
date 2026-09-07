from kafka_producer import KafkaEventProducer


def main() -> None:
    producer = KafkaEventProducer(
        bootstrap_servers="localhost:9092",
        topic="ot.network.connections",
    )

    event = {
        "event_type": "test",
        "source_ip": "10.0.0.1",
        "destination_ip": "10.0.0.2",
        "protocol": "tcp",
    }

    producer.send(
        event,
        key="10.0.0.1",
    )

    producer.flush()


if __name__ == "__main__":
    main()
