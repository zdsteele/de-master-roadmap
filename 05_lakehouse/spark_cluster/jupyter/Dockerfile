# Jupyter Lab on top of the same Spark + Delta image the cluster uses.
ARG BASE=lakehouse-spark:4.0.1-delta4.0.1
FROM ${BASE}
USER root
RUN apt-get update && apt-get install -y --no-install-recommends python3-pip \
 && pip3 install --no-cache-dir jupyterlab==4.4.* ipykernel==6.* \
 && rm -rf /var/lib/apt/lists/* && mkdir -p /lab /tmp/home && chown -R spark:spark /lab /tmp/home
COPY start.sh /usr/local/bin/start-jupyter
RUN sed -i 's/\r$//' /usr/local/bin/start-jupyter && chmod 755 /usr/local/bin/start-jupyter
USER spark
ENV HOME=/tmp/home
# make "import pyspark" work in a notebook, and give every notebook a small local Spark with its own UI
ENV PYSPARK_PYTHON=python3
ENV PYSPARK_SUBMIT_ARGS="--master local[2] --conf spark.driver.host=localhost --conf spark.ui.port=4040 pyspark-shell"
WORKDIR /lab
CMD ["/usr/local/bin/start-jupyter"]
