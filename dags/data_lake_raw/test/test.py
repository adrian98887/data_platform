from datetime import datetime

from airflow.providers.amazon.aws.hooks.s3 import S3Hook
from airflow.sdk import DAG, task
from data_lake_raw import data_lake_raw_config

with DAG(
    dag_id="test_dag",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
    description="Test DAG",
) as dag:

    @task
    def upload_s3():
        hook = S3Hook(aws_conn_id="aws_default")
        hook.load_string(
            string_data="Hello World!",
            key="hello_world.txt",
            bucket_name=data_lake_raw_config.DATA_LAKE_RAW_BUCKET,
            replace=True,
        )

    upload_s3()
