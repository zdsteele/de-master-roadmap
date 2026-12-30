"""Reads orders from Kafka as they arrive (a CONSUMER). The `ingest` group saves each one to a file: your "bronze" layer.

The important lines for an interview: offsets are stored only AFTER the order is saved, so a crash can repeat an order but never lose one
("at least once")."""
import json
import os
import signal
import socket
import time

from confluent_kafka import Consumer

from common import BROKER, DATA, TOPIC, read_control, write_json

GROUP = os.environ.get("GROUP", "ingest")
NAME = socket.gethostname()[:6]
SLOW_SECONDS = 0.2                                # "slow" mode: each order takes this long, so one consumer handles 5 a second
ROTATE_BYTES = 5_000_000


def save(msg):
    folder = DATA / "bronze"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"orders-partition-{msg.partition()}.jsonl"
    try:
        if path.exists() and path.stat().st_size > ROTATE_BYTES:
            os.replace(path, path.with_suffix(".old.jsonl"))
    except OSError:
        pass
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps({"partition": msg.partition(), "offset": msg.offset(), "value": msg.value().decode()}) + "\n")


def main():
    running = [True]
    signal.signal(signal.SIGTERM, lambda *_: running.clear())
    consumer = Consumer({"bootstrap.servers": BROKER, "group.id": GROUP, "auto.offset.reset": "earliest",
                         "enable.auto.commit": True, "enable.auto.offset.store": False, "auto.commit.interval.ms": 1000,
                         "session.timeout.ms": 6000, "heartbeat.interval.ms": 2000})
    consumer.subscribe([TOPIC])
    handled, yen_by_city, last_report, slow = 0, {}, 0.0, False

    while running:
        msg = consumer.poll(0.2)
        if msg is not None and not msg.error():
            if slow:
                time.sleep(SLOW_SECONDS)
            if GROUP == "ingest":
                save(msg)
            try:
                order = json.loads(msg.value())
                yen_by_city[order["city"]] = yen_by_city.get(order["city"], 0) + order["yen"]
            except (ValueError, KeyError, TypeError):
                pass                              # a message typed by hand is not an order
            consumer.store_offsets(message=msg)
            handled += 1
        if time.time() - last_report >= 1:
            last_report = time.time()
            slow = bool(read_control().get("slow")) and GROUP == "ingest"
            write_json(DATA / "status" / f"{GROUP}-{NAME}.json", {"group": GROUP, "name": NAME, "handled": handled, "yen_by_city": yen_by_city,
                                                                "partitions": sorted(p.partition for p in consumer.assignment())})
    consumer.close()                              # saves offsets and leaves the group, so others take over at once


if __name__ == "__main__":
    main()
