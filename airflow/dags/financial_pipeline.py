from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from airflow.operators.bash import BashOperator

def validation_task():
    print('Validation complete')

with DAG(
    dag_id='financial_pipeline',
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False
) as dag:

    run_ingestion = BashOperator(
        task_id="Ingest_data",
        bash_command= "cd /usr/local/airflow/project && python -m ingestion.ingest"
    )

    run_validation = PythonOperator(
        task_id="Validate_data",
        python_callable=validation_task
    )

    dbt_run = BashOperator(
        task_id = "dbt_run",
        bash_command="cd /usr/local/airflow/project/dbt_project/financial_analytics && /usr/local/airflow/dbt_venv/bin/dbt run --profiles-dir /usr/local/airflow/project/airflow/dbt_profiles"
    )

    dbt_test = BashOperator(
        task_id = "dbt_test",
        bash_command="cd /usr/local/airflow/project/dbt_project/financial_analytics && /usr/local/airflow/dbt_venv/bin/dbt test --profiles-dir /usr/local/airflow/project/airflow/dbt_profiles"
    )

    run_ingestion >> run_validation >> dbt_run >> dbt_test