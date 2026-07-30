import pandas as pd

# ----------------- Extract records count from raw dataset-----------------
df = pd.read_csv("data/bank_transactions_raw.csv")

print("Raw Records:", len(df))


# ------------------Data Quality Metrics Before Cleaning-----------------

total_records = len(df)

missing_values = df.isnull().sum().sum()

duplicate_records = df.duplicated().sum()

invalid_amounts = (df["Amount"] <= 0).sum()

invalid_status = ~df["Status"].isin(
    ["Success", "Failed", "Pending"]
)

invalid_status_count = invalid_status.sum()


# ----------------------------Transform phase --------------------

# Remove missing values
df = df.dropna(subset=["Amount"])

# Remove duplicate records
df = df.drop_duplicates()

# Remove records with invalid amounts
df = df[df["Amount"] > 0]

# Remove records with invalid status
valid_status = ["Success", "Failed", "Pending"]

df = df[df["Status"].isin(valid_status)]

# convert date column to datetime format
df["Transaction_Date"] = pd.to_datetime(
    df["Transaction_Date"],
    errors="coerce"
)

df = df.dropna(subset=["Transaction_Date"])

# ------------------Data Quality Metrics after Cleaning-----------------

# Data Quality score

issues_found = (
    missing_values
    + duplicate_records
    + invalid_amounts
    + invalid_status_count
)

quality_score = (
    (total_records - issues_found)
    / total_records
) * 100

# clean dataset save

df.to_csv(
    "data/bank_transactions_cleaned.csv",
    index=False
)

# KPI report

report = pd.DataFrame({

    "Metric": [
        "Total Records",
        "Missing Values",
        "Duplicate Records",
        "Invalid Amounts",
        "Invalid Status",
        "Data Quality Score"
    ],

    "Value": [
        total_records,
        missing_values,
        duplicate_records,
        invalid_amounts,
        invalid_status_count,
        round(quality_score,2)
    ]
})

report.to_csv(
    "reports/data_quality_report.csv",
    index=False
)

# ----------------------Summary of the ETL pipeline-----------------

print("\n----- ETL SUMMARY -----")

print("Total Records:", total_records)

print("Missing Values:", missing_values)

print("Duplicate Records:", duplicate_records)

print("Invalid Amounts:", invalid_amounts)

print("Invalid Status:", invalid_status_count)

print(
    "Data Quality Score:",
    round(quality_score,2),
    "%"
)

print(
    "\nClean Dataset Saved Successfully"
)


print("\nETL Pipeline Completed Successfully")
print("Clean Records Loaded for Analytics")