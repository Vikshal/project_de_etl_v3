# project_de_el_v3
Third version of a project for loading data from an API into PostgreSQL, using Airflow

## Оркестрация пайплайна через Apache Airflow.
Предыдущие версии:
- v1: скрипты (extract, read_csv, load)
- v2: Docker + docker-compose + cron

## Запуск через Apache Airflow

1. `docker compose up airflow-init` (один раз)
2. `docker compose up -d`
3. Открыть `http://localhost:8080` (airflow/airflow)
4. Включить DAG `api_to_postgres`, запустить вручную

DAG: `dags/api_to_postgres.py` — две задачи: extract (API → CSV) → load (CSV → Postgres).
