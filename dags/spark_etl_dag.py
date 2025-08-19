from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

# DAG definition
with DAG(
    dag_id="spark_etl_dag",
    start_date=datetime(2025, 7, 30),
    schedule_interval=None,
    catchup=False,
    tags=["spark", "etl"],
) as dag:

    # Example task: just print date
    print_date = BashOperator(
        task_id="print_date",
        bash_command="date"
    )

    # Example task: run Spark job (replace with your spark-submit)
    run_spark = BashOperator(
        task_id="run_spark_job",
        bash_command="echo 'Simulating spark-submit job...'"
    )

    print_date >> run_spark
