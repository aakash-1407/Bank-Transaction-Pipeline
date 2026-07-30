import pandas as pd
import random
from datetime import datetime, timedelta

num_records = 10000

customer_ids = [f"C{1000+i}" for i in range(500)]
branches = ["Mumbai", "Pune", "Nashik", "Nagpur", "Thane"]
transaction_types = ["Credit", "Debit"]
status_list = ["Success", "Failed", "Pending"]

data = []

start_date = datetime(2024, 1, 1)

for _ in range(num_records):

    customer = random.choice(customer_ids)

    account_no = f"A{random.randint(10000,99999)}"

    txn_date = start_date + timedelta(
        days=random.randint(0, 730)
    )

    amount = round(random.uniform(100, 50000), 2)

    txn_type = random.choice(transaction_types)

    branch = random.choice(branches)

    status = random.choice(status_list)

    data.append([
        customer,
        account_no,
        txn_date.strftime("%Y-%m-%d"),
        amount,
        txn_type,
        branch,
        status
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Customer_ID",
        "Account_No",
        "Transaction_Date",
        "Amount",
        "Transaction_Type",
        "Branch",
        "Status"
    ]
)

df.to_csv("bank_transactions_raw.csv", index=False)

print("Dataset Generated Successfully")


# dirty data added

# Missing Values

for i in range(100):
    df.loc[random.randint(0,9999), "Amount"] = None

# Invalid Amount

for i in range(50):
    df.loc[random.randint(0,9999), "Amount"] = -500

# Invalid Status

for i in range(50):
    df.loc[random.randint(0,9999), "Status"] = "Unknown"

# Duplicate Records

duplicates = df.sample(200)

df = pd.concat([df, duplicates])

df.to_csv("bank_transactions_raw.csv", index=False)