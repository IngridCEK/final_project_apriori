# dags/market_basket_dag.py

from datetime import datetime, timedelta
import os
import sys

from airflow import DAG
from airflow.operators.python import PythonOperator

# ====== Ajustar ruta para importar scripts/ ======
CURRENT_DIR = os.path.dirname(__file__)
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
SCRIPTS_DIR = os.path.join(PROJECT_ROOT, "scripts")

if SCRIPTS_DIR not in sys.path:
    sys.path.append(SCRIPTS_DIR)

from load_and_clean import load_and_clean_transactions
from apriori_algo import run_apriori
from generate_report import generate_daily_report


default_args = {
    "owner": "asis",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="market_basket_dag",   # 👈 nombre que verás en la UI
    description="Mini data mining pipeline with Apriori (market basket analysis)",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
) as dag:

    extract_load_task = PythonOperator(
        task_id="extract_load_task",
        python_callable=load_and_clean_transactions,
    )

    apriori_task = PythonOperator(
        task_id="apriori_task",
        python_callable=run_apriori,
    )

    report_task = PythonOperator(
        task_id="report_task",
        python_callable=generate_daily_report,
    )

    extract_load_task >> apriori_task >> report_task
