from airflow import DAG
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from datetime import datetime

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2025, 8, 18),
    'retries': 1,
}

with DAG(
    dag_id='run_spark_once',
    default_args=default_args,
    schedule_interval=None,
    catchup=False,
) as dag:

    spark_etl = SparkSubmitOperator(
        task_id='spark_etl',
        application='/opt/etl/your_transformation_file.py',  # path inside Airflow container
        conn_id='spark_default',
        verbose=True,
        conf={
            "spark.driver.memory": "1g",
            "spark.executor.memory": "1g"
        },
        name="arrow-spark",
        master="spark://spark-master:7077"   # ✅ standalone Spark master
    )
