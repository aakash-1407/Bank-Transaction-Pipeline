USE Banking_ETL_DB;
GO
-- Total transaction value

SELECT
SUM(Amount) AS Total_Transaction_Amount
FROM BankingTransactions;


-- Branch-wise transaction analysis
--Used aggregation functions to analyze branch performance based on transaction volume and transaction amount.

SELECT

    Branch,

    COUNT(*) AS Total_Transactions,

    SUM(Amount) AS Total_Amount,

    AVG(Amount) AS Average_Transaction

FROM BankingTransactions

GROUP BY Branch

ORDER BY Total_Amount DESC;

-- Status wise summary

SELECT

    Status,

    COUNT(*) AS Total_Count

FROM BankingTransactions

GROUP BY Status;


-- Credit vs Debit

SELECT

    Transaction_Type,

    COUNT(*) AS Total_Transactions,

    SUM(Amount) AS Total_Amount

FROM BankingTransactions

GROUP BY Transaction_Type;


-- Monthly transaction trend

SELECT

    YEAR(Transaction_Date) AS Year_No,

    MONTH(Transaction_Date) AS Month_No,

    COUNT(*) AS Total_Transactions,

    SUM(Amount) AS Total_Amount

FROM BankingTransactions

GROUP BY

    YEAR(Transaction_Date),

    MONTH(Transaction_Date)

ORDER BY

    Year_No,

    Month_No;

--------------------- Top customers by transaction amount

SELECT TOP 10

    Customer_ID,

    SUM(Amount) AS Total_Amount

FROM BankingTransactions

GROUP BY Customer_ID

ORDER BY Total_Amount DESC;


----------========Query optimization========---------------

-- Create index on Branch

CREATE INDEX idx_branch
ON BankingTransactions(Branch);

-- Create index on Transaction Date

CREATE INDEX idx_date
ON BankingTransactions(Transaction_Date);