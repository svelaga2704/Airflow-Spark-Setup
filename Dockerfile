FROM apache/airflow:2.9.3

# Install Spark provider (compatible with 2.9.3)
RUN pip install apache-airflow-providers-apache-spark==4.1.0