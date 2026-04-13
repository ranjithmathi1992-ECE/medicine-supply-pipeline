import os 
os.environ['PATH'] = '/opt/hd/bin:/opt/hd/sbin:' + os.environ['PATH']
import pandas as pd
import subprocess
from datetime import datetime

from sqlalchemy import create_engine
engine = create_engine('mysql+pymysql://root:root@localhost/medicine_db')
connection = engine.connect()

query = "SELECT * FROM medicines"
df = pd.read_sql(query, engine)

df['expiry_date'] = pd.to_datetime(df['expiry_date'])
today = datetime.now()

df['status'] = df['expiry_date'].apply(
    lambda x: 'EXPIRED' if x < today else 'ACTIVE'
)

df['stock_alert'] = df['stock_quantity'].apply(
    lambda x: 'LOW STOCK' if x < 150 else 'SUFFICIENT'
)

temp_path = "/tmp/medicines.csv"
df.to_csv(temp_path, index=False)

subprocess.run(["hdfs", "dfs", "-mkdir", "-p", "/medicine_pipeline/raw_data"])

subprocess.run(["hdfs", "dfs", "-put", "-f", temp_path, "/medicine_pipeline/raw_data/medicines.csv"])

connection.close()
