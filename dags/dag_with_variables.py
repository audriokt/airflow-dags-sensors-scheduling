from airflow import DAG
from airflow.operators.empty import EmptyOperator
import datetime as dt

dag = DAG(
    dag_id="dag_with_variable",
    start_date=dt.datetime(2025, 1, 1),
)
task_1 = EmptyOperator(
   task_id = "first_task",
   dag     = dag,
)

task_1
