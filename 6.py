import mysql.connector
import pandas as pd
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="ROOT",
    database="datascience"
)
print("Connection Successful")
query="SELECT * FROM students"
df=pd.read_sql(query,conn)
print(df)
conn.close()
