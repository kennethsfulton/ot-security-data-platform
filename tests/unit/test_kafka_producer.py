from ingestion.src.kafka_producer import KafkaEventProducer


def test_producer_initializes():
    producer = KafkaEventProducer(
        bootstrap_servers="localhost:9092",
        topic="ot.network.connections",
    )

    assert producer.topic == "ot.network.connections"

    producer.flush()
