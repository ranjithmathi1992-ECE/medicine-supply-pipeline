# 🏥 Medicine Supply Chain ETL Pipeline

## Overview
End-to-end Big Data ETL pipeline that tracks 
medicine stock across hospital branches, 
detects expired medicines and automates 
daily reporting.

## Technologies
- Python 3.12
- MySQL 8.0
- Apache Hadoop 3.3.6
- Apache Hive 3.1.3
- Apache Spark 3.2.4
- Apache Airflow 2.9.0

## Architecture
MySQL → Python ETL → HDFS → Hive → Airflow DAG

## Business Problem
- Detects expired medicines automatically
- Flags low stock medicines
- Runs daily without manual intervention

## How to Run
1. start-dfs.sh && start-yarn.sh
2. python3 etl/extract_load.py
3. airflow standalone
4. http://localhost:8080
