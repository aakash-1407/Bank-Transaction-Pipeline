# Banking Transaction ETL & Analytics Pipeline

## Project Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) workflow for banking transaction data using Python, Pandas, SQL Server, and SQL Analytics.

The pipeline processes raw transaction records, performs data quality validation, cleans inconsistent data, loads transformed data into SQL Server, and generates KPI reports for business analysis.

---

## Technologies Used

- Python
- Pandas
- SQL Server (SSMS)
- SQL
- PyODBC
- SQLAlchemy

---

## Dataset

The dataset contains banking transaction records with the following fields:

- Customer_ID
- Account_No
- Transaction_Date
- Amount
- Transaction_Type
- Branch
- Status

---

## Data Quality Issues Simulated

The raw dataset intentionally contains:

- Missing values
- Duplicate records
- Invalid transaction amounts
- Invalid status values
- Data inconsistencies

---

## ETL Workflow

### Extract

- Read transaction data from CSV files

### Transform

- Remove duplicate records
- Handle missing values
- Validate transaction status
- Remove invalid transaction amounts
- Standardize date formats
- Generate data quality metrics

### Load

- Load cleaned data into SQL Server
- Store reporting-ready data for analytics

---

## Data Quality Results

 ____________________________
| Metric             | Value |
|____________________|_______|
| Total Records      | 10200 |
| Missing Values     | 100   |
| Duplicate Records  | 200   |
| Invalid Amounts    | 51    |
| Invalid Status     | 51    |
| Data Quality Score | 96.06%|
 \__________________________/


## SQL Analytics

Implemented KPI reporting queries including:

- Total Transactions
- Total Transaction Amount
- Branch-wise Performance
- Status-wise Analysis
- Credit vs Debit Analysis
- Monthly Transaction Trends
- Top Customers Analysis

---

## Query Optimization

Implemented indexing on frequently queried columns:

- Branch
- Transaction_Date

This improved reporting and analytical query performance.

---

## Lakehouse-Inspired Architecture

Raw Layer
↓
bank_transactions_raw.csv

Clean Layer
↓
bank_transactions_cleaned.csv

Reporting Layer
↓
SQL Server + KPI Analytics

The project follows a layered architecture inspired by modern Data Warehouse and Lakehouse concepts.

---

## Project Structure

Banking_ETL_Project

├── data

├── reports

├── scripts

├── sql

├── README.md

└── requirements.txt

---

## Business Outcome

This solution improves data quality, enables reliable reporting, and supports business decision-making through automated ETL processing and SQL-based analytics.