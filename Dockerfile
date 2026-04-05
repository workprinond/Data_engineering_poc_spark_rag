FROM apache/airflow:2.7.0

USER root

RUN apt-get update && \
    apt-get install -y default-jdk && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

ENV JAVA_HOME=/usr/lib/jvm/default-java
ENV PATH="${JAVA_HOME}/bin:${PATH}"

RUN mkdir -p /opt/airflow/data /opt/airflow/output && \
    chown -R airflow: /opt/airflow/data /opt/airflow/output

USER airflow

RUN pip install --no-cache-dir \
    pandas==2.0.3 \
    numpy==1.24.4 \
    pyspark==3.4.1 \
    tokenizers==0.14.1 \
    huggingface-hub==0.17.3 \
    transformers==4.34.0 \
    sentence-transformers==2.2.2 \
    pysqlite3-binary==0.5.2 \
    chromadb==0.4.15 \
    posthog==2.4.2 \
    onnxruntime==1.16.3
