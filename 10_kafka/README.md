# Kafka lab

Reading: the lab page links to pages of *Kafka: The Definitive Guide* (save your copy as `books/kafka_definitive_guide/book.pdf`).

Open **Kafka → Live lab** in the app and press **Start**. It needs Docker Desktop running; the first start downloads Kafka and takes a few minutes.

| Piece | What it does | Code |
|---|---|---|
| `kafka` | the Kafka server (topic `orders`, 3 partitions) | `docker-compose.yml` |
| `generator` | the producer: makes up food orders | `app/generator.py` |
| `consumer` | group `ingest`: saves every order to `data/bronze/` | `app/consumer.py` |
| `fraud` | a second group reading the same orders | `app/consumer.py` |

From a terminal in this folder:

```powershell
docker compose up -d --build
docker compose logs -f consumer
docker compose exec kafka /opt/kafka/bin/kafka-consumer-groups.sh --bootstrap-server kafka:9092 --describe --group ingest
docker compose down
```

Your own scripts on this computer can connect to `localhost:29092`.
