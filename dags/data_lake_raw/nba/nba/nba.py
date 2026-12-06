import json
from datetime import datetime

from airflow.providers.amazon.aws.hooks.s3 import S3Hook
from airflow.sdk import DAG, task
from data_lake_raw import data_lake_raw_config
from data_lake_raw.nba.nba import config


def extract(name, params=None):
    settings = config.endpoints[name]
    endpoint = settings["class"](season=params["season"], **settings["params"])
    data = endpoint.get_normalized_dict()[name]

    print(f"Total number of records: {len(data)}")
    return data


def upload(endpoint, data, ds=None, params=None):
    hook = S3Hook(aws_conn_id="aws_default")
    season = params["season"]
    hook.load_string(
        string_data="\n".join(json.dumps(row) for row in data),
        key=f"nba/api/{endpoint}/{season}/{ds}/{endpoint}.json",
        bucket_name=data_lake_raw_config.DATA_LAKE_RAW_BUCKET,
        replace=True,
    )


with DAG(
    dag_id="nba",
    start_date=datetime(2026, 12, 6),
    schedule=None,
    catchup=False,
    params={"season": config.season},
    description="Extract data from nba_api",
) as dag:
    for endpoint in config.endpoints:
        extract_task = task(extract, task_id=f"extract_{endpoint}")
        upload_task = task(upload, task_id=f"upload_{endpoint}")

        data = extract_task(endpoint)
        upload_task(endpoint, data)
