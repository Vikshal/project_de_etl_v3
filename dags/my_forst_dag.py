import datetime
from airflow.sdk import DAG, task
from my_pipeline.extract import extract, save_to_csv
from my_pipeline.read_csv import read_csv_to_tuples
from my_pipeline.load_to_db import load

URL = "https://jsonplaceholder.typicode.com/posts"
CSV_PATH = "/tmp/extract_to_csv.csv"

with DAG(
    dag_id="api_to_postgres",
    start_date=datetime.datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:

    @task
    def extract_task():
        df = extract(URL)
        save_to_csv(df, CSV_PATH)
        return CSV_PATH  

    @task
    def load_task(csv_path):
        values = read_csv_to_tuples(csv_path)
        load(values)

    load_task(extract_task())
    