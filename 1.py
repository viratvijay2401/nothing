import mysql.connector
import matplotlib.pyplot as plt
import pandas as pd
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="ROOT",
    database="projects"
)
print("Connection Successful")
query="SELECT * FROM employees"
df=pd.read_sql(query, conn)
print(df)
plt.figure(figsize=(14,10))
# line chart
plt.subplot(2,2,1)
plt.plot(df["age"],df["salary"], color='blue')
plt.xlabel("Age")
plt.ylabel("Salary")
plt.title("Age vs Salary - Line Chart")
#Scatter Plot
plt.subplot(2,2,2)
plt.scatter(df["experience"],df["salary"], color='red',marker='x')
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.title("Experience vs Salary - Scatter Plot")
#Histogram
plt.subplot(2,1,2)
plt.hist(df["salary"], bins=10, color='green', alpha=0.7)
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.title("Salary Distribution - Histogram")
plt.tight_layout()
plt.show()








