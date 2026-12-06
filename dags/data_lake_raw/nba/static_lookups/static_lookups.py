import json
from datetime import datetime

from airflow.providers.amazon.aws.hooks.s3 import S3Hook
from airflow.sdk import DAG, task
from data_lake_raw import data_lake_raw_config
from data_lake_raw.nba.static_lookups import config


def extract(table_name):
    if table_name in ("players", "teams"):
        data = config.static_tables[table_name]()
        print(f"Total number of records: {len(data)}")
        return data
    else:
        data = config.static_tables[table_name]
        print(f"Total number of records: {len(data)}")
        return data


def upload(table_name, data, ds=None):
    hook = S3Hook(aws_conn_id="aws_default")
    hook.load_string(
        string_data="\n".join(json.dumps(row) for row in data),
        key=f"nba/static/{ds}/{table_name}.json",
        bucket_name=data_lake_raw_config.DATA_LAKE_RAW_BUCKET,
        replace=True,
    )


with DAG(
    dag_id="nba_static_lookups",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
    description="Extract static data from nba_api",
) as dag:
    for table_name in config.static_tables:
        extract_task = task(extract, task_id=f"extract_{table_name}")
        upload_task = task(upload, task_id=f"upload_{table_name}")

        data = extract_task(table_name)
        upload_task(table_name, data)
