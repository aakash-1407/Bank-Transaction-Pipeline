---create new db 
CREATE DATABASE Banking_ETL_DB;
GO

---use created db
USE Banking_ETL_DB;
GO

---create Banking Transaction Table
CREATE TABLE BankingTransactions (

    Customer_ID VARCHAR(20),
    Account_No VARCHAR(20),
    Transaction_Date DATE,
    Amount DECIMAL(18,2),
    Transaction_Type VARCHAR(20),
    Branch VARCHAR(50),
    Status VARCHAR(20)

);

---check table exists
SELECT * 
FROM INFORMATION_SCHEMA.TABLES;

--- present counts of records
SELECT COUNT(*)
FROM BankingTransactions;