"""Daily OHLCV ingestion DAG."""

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="daily_ohlcv_ingest",
    default_args=default_args,
    schedule="0 18 * * 1-5",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["ingest", "ohlcv"],
) as dag:

    def fetch_prices(**ctx):
        print(f"Fetching OHLCV for {ctx['ds']}")

    ingest = PythonOperator(
        task_id="fetch_ohlcv",
        python_callable=fetch_prices,
    )
