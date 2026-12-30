"""Makes up orders and sends them to Kafka (the PRODUCER). Once a second it also notes how far each consumer group has read."""
import json
import random
import signal
import time
from collections import deque

from confluent_kafka import Consumer, Producer, TopicPartition
from confluent_kafka.admin import AdminClient, NewTopic

from common import BROKER, DATA, PARTITIONS, TOPIC, read_control, write_json

CITIES = ["tokyo", "osaka", "nagoya", "sapporo", "fukuoka", "kyoto"]
WEIGHTS = [50, 18, 10, 8, 8, 6]                  # Tokyo is half of all orders, like real data: uneven
ITEMS = ["ramen", "sushi", "curry", "onigiri", "tempura", "udon"]
GROUPS = ["ingest", "fraud-check"]


def main():
    running = [True]
    signal.signal(signal.SIGTERM, lambda *_: running.clear())

    admin = AdminClient({"bootstrap.servers": BROKER})
    if TOPIC not in admin.list_topics(timeout=30).topics:
        admin.create_topics([NewTopic(TOPIC, num_partitions=PARTITIONS, replication_factor=1)])[TOPIC].result(30)

    producer = Producer({"bootstrap.servers": BROKER, "linger.ms": 20})
    # these never subscribe, so they do not join the groups: they only ask where each group has got to
    watchers = {g: Consumer({"bootstrap.servers": BROKER, "group.id": g}) for g in GROUPS}
    recent = [deque(maxlen=6) for _ in range(PARTITIONS)]
    sent_by_hand = {m["id"] for m in read_control().get("outbox", [])}
    by_hand = deque(maxlen=5)
    number, sent_this_second, owed = 1000, 0, 0.0
    last_report = last_tick = time.time()

    def delivered(manual_id):
        def done(error, msg):
            if error:
                return
            row = {"offset": msg.offset(), "key": (msg.key() or b"").decode(), "value": msg.value().decode()[:120]}
            recent[msg.partition()].append(row)
            if manual_id:
                by_hand.append({**row, "id": manual_id, "partition": msg.partition()})
        return done

    while running:
        control = read_control()
        now = time.time()
        owed = min(owed + (now - last_tick) * control.get("rate", 1), 200)
        last_tick = now
        while owed >= 1:
            owed -= 1
            number += 1
            order = {"order_id": number, "city": random.choices(CITIES, WEIGHTS)[0], "item": random.choice(ITEMS),
                     "yen": random.randrange(300, 3000, 10), "time": time.strftime("%H:%M:%S", time.gmtime(now + 9 * 3600))}
            key = order["city"] if control.get("key", "city") == "city" else str(number)
            producer.produce(TOPIC, key=key, value=json.dumps(order), on_delivery=delivered(None))
            sent_this_second += 1
        for m in control.get("outbox", []):
            if m["id"] not in sent_by_hand:
                sent_by_hand.add(m["id"])
                producer.produce(TOPIC, key=m["key"], value=m["value"], on_delivery=delivered(m["id"]))
        producer.poll(0.05)

        if now - last_report >= 1:
            try:
                parts = []
                asks = [TopicPartition(TOPIC, p) for p in range(PARTITIONS)]
                committed = {g: {t.partition: t.offset for t in w.committed(asks, timeout=5)} for g, w in watchers.items()}
                for p in range(PARTITIONS):
                    low, end = watchers["ingest"].get_watermark_offsets(TopicPartition(TOPIC, p), timeout=5)
                    parts.append({"partition": p, "start": low, "end": end, "recent": list(recent[p]),
                                  "committed": {g: committed[g][p] for g in GROUPS}})
                write_json(DATA / "monitor.json", {"partitions": parts, "per_second": round(sent_this_second / (now - last_report), 1),
                                                   "by_hand": list(by_hand)})
                sent_this_second, last_report = 0, now
            except Exception as error:                # the server is busy or restarting: try again next second
                print("monitor:", error)
                last_report = now
    producer.flush(5)


if __name__ == "__main__":
    main()
