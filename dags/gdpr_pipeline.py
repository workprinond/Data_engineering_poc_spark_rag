from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1)
}

dag = DAG(
    'gdpr_etl_pipeline',
    default_args=default_args,
    description='GDPR ETL Pipeline',
    schedule_interval=None,  # Manual trigger only for testing
    catchup=False,
    tags=['gdpr', 'etl']
)


generate_data = BashOperator(
    task_id='generate_data',
    bash_command='cd /opt/airflow && python scripts/generate_data.py',
    dag=dag
)

# Task 2: Spark ETL
spark_etl = BashOperator(
    task_id='spark_etl',
    bash_command='cd /opt/airflow && python scripts/spark_etl.py',
    dag=dag
)


vector_db = BashOperator(
    task_id='vector_db',
    bash_command='cd /opt/airflow && python scripts/vector_rag.py',
    dag=dag
)

# Set dependencies
generate_data >> spark_etl >> vector_db
