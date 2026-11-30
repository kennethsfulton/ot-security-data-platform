import json
from unittest.mock import Mock, patch

import pytest

from ingestion.src.kafka_to_clickhouse import KafkaToClickHouse


@pytest.fixture
def writer():
    with (
        patch("ingestion.src.kafka_to_clickhouse.Consumer"),
        patch("ingestion.src.kafka_to_clickhouse.Producer"),
        patch("ingestion.src.kafka_to_clickhouse.ClickHouseRepository"),
    ):
        instance = KafkaToClickHouse(batch_size=100)
        instance.consumer.commit.return_value = []
        instance.dlq_producer.flush.return_value = 0
        return instance


@pytest.fixture
def valid_event():
    return {
        "event_time": "2026-11-29T12:00:00+00:00",
        "uid": "TEST-UNIT-001",
        "source_ip": "192.168.1.10",
        "source_port": 49152,
        "destination_ip": "192.168.1.20",
        "destination_port": 502,
        "protocol": "tcp",
        "service": "modbus",
        "duration": 1.5,
        "source_bytes": 100,
        "destination_bytes": 200,
        "source_packets": 3,
        "destination_packets": 4,
        "connection_state": "SF",
    }


def make_message(payload, partition=0, offset=0):
    message = Mock()
    message.value.return_value = payload
    message.topic.return_value = "ot.network.connections"
    message.partition.return_value = partition
    message.offset.return_value = offset
    message.error.return_value = None
    return message


def test_valid_event(writer, valid_event):
    message = make_message(
        json.dumps(valid_event).encode()
    )

    writer.process_batch([message])

    writer.clickhouse.insert_connections.assert_called_once()
    writer.consumer.commit.assert_called_once()
    writer.dlq_producer.produce.assert_not_called()

    rows = writer.clickhouse.insert_connections.call_args.args[0]

    assert rows[0]["uid"] == valid_event["uid"]
    assert writer.metrics["valid"] == 1
    assert writer.metrics["inserted"] == 1


def test_invalid_json(writer):
    message = make_message(b"invalid-json")

    writer.process_batch([message])

    writer.dlq_producer.produce.assert_called_once()
    writer.clickhouse.insert_connections.assert_not_called()
    writer.consumer.commit.assert_called_once()

    assert writer.metrics["invalid"] == 1


def test_invalid_schema(writer, valid_event):
    valid_event["source_ip"] = "invalid-ip"

    message = make_message(
        json.dumps(valid_event).encode()
    )

    writer.process_batch([message])

    writer.dlq_producer.produce.assert_called_once()
    writer.clickhouse.insert_connections.assert_not_called()
    writer.consumer.commit.assert_called_once()


def test_invalid_utf8(writer, valid_event):
    valid = make_message(
        json.dumps(valid_event).encode(),
        offset=0,
    )

    invalid = make_message(
        b"\xff\xfe",
        offset=1,
    )

    writer.process_batch([valid, invalid])

    dlq_payload = json.loads(
        writer.dlq_producer.produce.call_args.kwargs["value"]
    )

    assert dlq_payload["original_payload"] == "\ufffd\ufffd"
    assert dlq_payload["source_offset"] == 1
    assert writer.metrics["valid"] == 1
    assert writer.metrics["invalid"] == 1


def test_null_payload(writer):
    message = make_message(None)

    writer.process_batch([message])

    dlq_payload = json.loads(
        writer.dlq_producer.produce.call_args.kwargs["value"]
    )

    assert dlq_payload["original_payload"] is None
    assert writer.metrics["invalid"] == 1

    writer.consumer.commit.assert_called_once()


def test_mixed_batch(writer, valid_event):
    messages = [
        make_message(
            json.dumps(valid_event).encode(),
            offset=0,
        ),
        make_message(b"invalid-json", offset=1),
    ]

    writer.process_batch(messages)

    writer.clickhouse.insert_connections.assert_called_once()
    writer.dlq_producer.produce.assert_called_once()
    writer.consumer.commit.assert_called_once()

    assert writer.metrics["received"] == 2
    assert writer.metrics["valid"] == 1
    assert writer.metrics["invalid"] == 1
    assert writer.metrics["inserted"] == 1
    assert writer.metrics["batches"] == 1


def test_multiple_partition_offsets(writer, valid_event):
    payload = json.dumps(valid_event).encode()

    messages = [
        make_message(payload, partition=0, offset=10),
        make_message(payload, partition=0, offset=11),
        make_message(payload, partition=1, offset=20),
    ]

    writer.process_batch(messages)

    committed = writer.consumer.commit.call_args.kwargs["offsets"]

    offsets = {
        partition.partition: partition.offset
        for partition in committed
    }

    assert offsets == {0: 12, 1: 21}


def test_clickhouse_failure(writer, valid_event):
    writer.clickhouse.insert_connections.side_effect = (
        RuntimeError("ClickHouse unavailable")
    )

    message = make_message(
        json.dumps(valid_event).encode()
    )

    with pytest.raises(RuntimeError):
        writer.process_batch([message])

    writer.consumer.commit.assert_not_called()
    assert writer.metrics["inserted"] == 0


def test_dlq_failure(writer):
    writer.dlq_producer.flush.return_value = 1

    message = make_message(b"invalid-json")

    with pytest.raises(RuntimeError):
        writer.process_batch([message])

    writer.consumer.commit.assert_not_called()


def test_commit_failure(writer, valid_event):
    failed_partition = Mock()
    failed_partition.error = "Commit failed"
    failed_partition.topic = "ot.network.connections"
    failed_partition.partition = 0

    writer.consumer.commit.return_value = [
        failed_partition
    ]

    message = make_message(
        json.dumps(valid_event).encode()
    )

    with pytest.raises(RuntimeError, match="Offset commit failed"):
        writer.process_batch([message])

    writer.clickhouse.insert_connections.assert_called_once()

    assert writer.metrics["batches"] == 0


def test_consumer_closes_after_failure(writer):
    writer.batch_size = 1
    writer.consumer.poll.return_value = make_message(b"test")

    writer.process_batch = Mock(
        side_effect=RuntimeError("Processing failed")
    )

    with pytest.raises(RuntimeError):
        writer.run()

    writer.process_batch.assert_called_once()
    writer.consumer.close.assert_called_once()
