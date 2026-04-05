# GDPR Data Engineering Pipeline with Spark & RAG

## Overview
An end-to-end GDPR data engineering pipeline that generates synthetic GDPR fine data, processes it with Apache Spark for analytics, and enables semantic search using RAG (Retrieval-Augmented Generation) with ChromaDB vector database. The entire pipeline is orchestrated using Apache Airflow and containerized with Docker.

## Architecture

- Data Generation (Python/Pandas) -> Spark ETL (PySpark) -> Analytics CSV (Country Stats)
- Data Generation (Python/Pandas) -> Vector Database (ChromaDB/RAG)
- Airflow DAG orchestrates the entire workflow

## Dataset Features

- 500 GDPR cases (configurable)
- Countries: Germany, France, Spain, Italy, Netherlands
- Violation types: GDPR Articles 5, 6, 17, 32, 33, 35
- Fine distribution:
  - 80% under €1M
  - 15% between €1M-€20M
  - 5% over €20M

## Features

- Synthetic GDPR fine data generation with realistic patterns
- Spark ETL for aggregating fines by country (total, average, case count)
- RAG pipeline using sentence-transformers (all-MiniLM-L6-v2)
- ChromaDB vector database for semantic search
- Airflow DAG with task dependencies
- Docker Compose with:
  - Airflow Webserver (port 8080)
  - Airflow Scheduler
  - Airflow Celery Worker
  - PostgreSQL metadata DB
  - Redis broker

## Project Structure
.
├── dags/
│ └── gdpr_etl_pipeline.py
├── scripts/
│ ├── generate_data.py
│ ├── spark_etl.py
│ └── vector_rag.py
├── data/
├── output/
├── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md

## Prerequisites

- Docker & Docker Compose
- Python 3.10+ (for local testing)
- 4GB+ RAM (for Spark)

## Installation & Setup

### 1. Clone the Repository
git clone https://github.com/workprinond/Data_engineering_poc_spark_rag.git
cd Data_engineering_poc_spark_rag


### 2. Build and Run with Docker Compose
docker-compose build
docker-compose up -d


### 3. Initialize Airflow Database

docker-compose run airflow-webserver airflow db init


### 4. Access Airflow UI

Open http://localhost:8080 (default credentials: airflow/airflow)

### 5. Run the Pipeline

**Option A: Via Airflow UI**
- Unpause the `gdpr_etl_pipeline` DAG
- Trigger DAG manually

**Option B: Run scripts locally**

python scripts/generate_data.py
python scripts/spark_etl.py
python scripts/vector_rag.py


## Sample Output

### Country Statistics (Spark Output)

| country     | total_fines | avg_fine | case_count |
|-------------|-------------|----------|-------------|
| Germany     | €45,234,567 | €452,345 | 100         |
| France      | €38,765,432 | €387,654 | 100         |
| Spain       | €32,109,876 | €321,099 | 100         |
| Italy       | €28,543,210 | €285,432 | 100         |
| Netherlands | €24,987,654 | €249,877 | 100         |

### Vector Database Query Example

```python
results = collection.query(
    query_texts=["large fine for data breach"],
    n_results=5
)
```

## Docker Services

| Service | Port | Purpose |
|---------|------|---------|
| Airflow Webserver | 8080 | UI for DAG management |
| PostgreSQL | 5432 (internal) | Airflow metadata |
| Redis | 6379 (internal) | Celery broker |
| Airflow Scheduler | - | DAG scheduling |
| Airflow Worker | - | Task execution |


Dependencies

Key Python packages installed in the Docker image:

    pandas==2.0.3

    numpy==1.24.4

    pyspark==3.4.1

    sentence-transformers==2.2.2

    chromadb==0.4.15

    transformers==4.34.0

    tokenizers==0.14.1

    pysqlite3-binary==0.5.2


## RAG Query Examples

Once the vector database is built, you can semantically search for:

    "companies that violated data minimization rules"

    "security breach cases with fines over €1M"

    "right to erasure violations in Germany"

## Data Flow

    Generate -> Synthetic GDPR cases (CSV)

    Transform -> Spark aggregates by country

    Store -> Results saved to output/country_stats/

    Vectorize -> Create embeddings for each case

    Index -> Store vectors in ChromaDB

    Search -> Semantic retrieval ready


## Testing Individual Components

```bash
python scripts/generate_data.py
python scripts/spark_etl.py
python scripts/vector_rag.py
```

Important Notes

    The virtual environment (venv/, v/) is excluded via .gitignore

    Data and output directories are Docker volumes

    First run will download sentence-transformers model (~80MB)

    ChromaDB uses HNSW indexing for efficient similarity search

Future Improvements

    Add streaming data from Kafka

    Implement API endpoint for RAG queries (FastAPI)

    Add monitoring with Prometheus/Grafana

    Scale Spark with multiple workers

    Add CI/CD pipeline for testing

License

MIT License
Author

GitHub: workprinond