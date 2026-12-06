# data_platform
End To End Sports Data Platform

## AWS & Snowflake resources built in TF
### S3 bucket
###

## S3
- raw data stored in NDJSON format


## Run locally

Needs Docker Desktop running and a `.env` (git-ignored) with `AIRFLOW_CONN_AWS_DEFAULT`, `AIRFLOW_UID` and `FERNET_KEY`.

```
docker compose up -d        # start
docker compose stop         # stop
docker compose restart      # restart
docker compose build        # after changing requirements.txt, then up -d
docker compose down -v && docker compose up airflow-init && docker compose up -d #wipes all past runs for every DAG
```

UI: http://localhost:8090 (`airflow` / `airflow`). Never run `docker compose down -v`: it deletes Airflow's database.

For Terraform only (not Airflow): `aws login --profile admin` first; it lasts 12 hours.


