import pyodbc

conn=pyodbc.connect(
    "DRIVER=SQL Server;" 
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=BANKING_ETL_DB;"
    "Trusted_Connection=yes;"
)

print("Connected Successfully")

conn.close()


