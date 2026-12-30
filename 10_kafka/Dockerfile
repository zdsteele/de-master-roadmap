# The image for the generator and the consumers: plain Python plus the official-client-based Kafka library.
FROM python:3.12-slim
RUN pip install --no-cache-dir confluent-kafka==2.11.1
ENV PYTHONUNBUFFERED=1
WORKDIR /app
