# Adds the S3A connector to the Stage-1 image.  Versions are tied to the Hadoop that Spark ships:
#   Spark 4.0.1 -> hadoop-client 3.4.1 -> hadoop-aws 3.4.1 -> AWS SDK v2 bundle 2.24.6   (from hadoop-project-3.4.1.pom)
# If you change SPARK_VERSION re-derive these: ls /opt/spark/jars | grep hadoop-client ; check hadoop-project pom for <aws-java-sdk-v2.version>.
ARG BASE_IMAGE=lakehouse-spark:4.0.1-delta4.0.1
FROM ${BASE_IMAGE}
ARG HADOOP_AWS_VERSION=3.4.1
ARG AWS_SDK_BUNDLE_VERSION=2.24.6
USER root
ADD https://repo1.maven.org/maven2/org/apache/hadoop/hadoop-aws/${HADOOP_AWS_VERSION}/hadoop-aws-${HADOOP_AWS_VERSION}.jar /opt/spark/jars/
ADD https://repo1.maven.org/maven2/software/amazon/awssdk/bundle/${AWS_SDK_BUNDLE_VERSION}/bundle-${AWS_SDK_BUNDLE_VERSION}.jar /opt/spark/jars/
RUN chmod 644 /opt/spark/jars/hadoop-aws-*.jar /opt/spark/jars/bundle-*.jar
COPY s3a.conf /tmp/s3a.conf
RUN cat /tmp/s3a.conf >> /opt/spark/conf/spark-defaults.conf
USER spark
