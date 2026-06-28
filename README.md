# 🏥 Medicine Supply Chain ETL Pipeline

## 📌 Project Overview
An end-to-end Big Data ETL pipeline that tracks 
medicine stock across hospital branches, automatically 
detects expired medicines and low stock situations, 
and automates daily reporting using Apache Airflow.

## 🎯 Business Problem Solved
- Hospitals lose millions due to expired medicines
- Manual daily stock checks waste staff time
- Low stock not detected before running out
- No automated system to flag dangerous situations

## ✅ Solution Built
- Extracts medicine data from MySQL daily
- Flags EXPIRED and LOW STOCK medicines automatically
- Stores processed data in Hadoop HDFS
- Enables SQL queries via Apache Hive
- Runs automatically via Airflow DAG every day

## 🛠️ Technologies Used
| Technology | Version | Purpose |
|-----------|---------|---------|
| Python | 3.12 | ETL scripting |
| MySQL | 8.0 | Source database |
| Apache Hadoop | 3.3.6 | Distributed storage |
| Apache Hive | 3.1.3 | SQL on Big Data |
| Apache Spark | 3.2.4 | Data processing |
| Apache Airflow | 2.9.0 | Pipeline automation |

## 🏗️ Architecture
MySQL → Python ETL → HDFS → Hive → Airflow DAG

## 📊 Key Results
- 20 medicine records processed daily
- 5 expired medicines detected automatically
- 4 low stock medicines flagged
- Pipeline runs daily without manual intervention

## 📁 Project Structure
medicine_pipeline/
├── README.md
├── hdfs/
│   └── extract_load.py
└── airflow/
    └── medicine_pipeline_dag.py

## 🚀 How to Run
Step 1 - Start Hadoop:
start-dfs.sh and start-yarn.sh

Step 2 - Run ETL:
python3 hdfs/extract_load.py

Step 3 - Start Airflow:
airflow standalone

Step 4 - Access UI:
http://localhost:8080

## 🎯 Skills Demonstrated
- ETL Pipeline Development
- Hadoop HDFS Storage
- Apache Hive Querying
- Apache Airflow Automation
- Python Programming
- MySQL Database Design
- Big Data Processing
- Healthcare Domain Knowledge
## Dataset
100,000 synthetic records generated via generate_data.py
Run locally: pip install faker pandas && python generate_data.py

