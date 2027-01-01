ARG SPARK_VERSION=4.0.1
FROM apache/spark:${SPARK_VERSION}-scala2.13-java17-python3-ubuntu
ARG DELTA_VERSION=4.0.1
ARG SCALA_BINARY=2.13

USER root
# Delta jars baked into the image: every node (driver + executors) has them, no ivy download at job start.
ADD https://repo1.maven.org/maven2/io/delta/delta-spark_${SCALA_BINARY}/${DELTA_VERSION}/delta-spark_${SCALA_BINARY}-${DELTA_VERSION}.jar /opt/spark/jars/
ADD https://repo1.maven.org/maven2/io/delta/delta-storage/${DELTA_VERSION}/delta-storage-${DELTA_VERSION}.jar /opt/spark/jars/
RUN chmod 644 /opt/spark/jars/delta-*.jar

# Python side of Delta (DeltaTable API). --no-deps: pyspark already ships inside the Spark image.
RUN apt-get update && apt-get install -y --no-install-recommends python3-pip \
 && pip3 install --no-cache-dir --no-deps delta-spark==${DELTA_VERSION} importlib_metadata zipp \
 && rm -rf /var/lib/apt/lists/*

COPY conf/spark-defaults.conf /opt/spark/conf/spark-defaults.conf
RUN mkdir -p /data /opt/work && chown -R spark:spark /data /opt/work
USER spark
WORKDIR /opt/work
ENV PYTHONPATH=/opt/work
