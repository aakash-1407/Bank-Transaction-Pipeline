import pandas as pd
import pyodbc

# Read cleaned data
df = pd.read_csv("data/bank_transactions_cleaned.csv")

# Connect SQL Server
conn = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=Banking_ETL_DB;"
    "Trusted_Connection=yes;"
)

cursor = conn.cursor()

# Insert records
for _, row in df.iterrows():

    cursor.execute("""
        INSERT INTO BankingTransactions
        (
            Customer_ID,
            Account_No,
            Transaction_Date,
            Amount,
            Transaction_Type,
            Branch,
            Status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """,

    str(row["Customer_ID"]),
    str(row["Account_No"]),
    row["Transaction_Date"],
    float(row["Amount"]),
    str(row["Transaction_Type"]),
    str(row["Branch"]),
    str(row["Status"])
    )

conn.commit()

print("Data Loaded Successfully")

cursor.close()
conn.close()