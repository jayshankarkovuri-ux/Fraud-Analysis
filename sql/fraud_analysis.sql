-- Total Transactions
SELECT COUNT(*) AS Total_Transactions
FROM creditcard;

-- Total Fraud Transactions
SELECT COUNT(*) AS Fraud_Transactions
FROM creditcard
WHERE Class = 1;

-- Total Non-Fraud Transactions
SELECT COUNT(*) AS Non_Fraud_Transactions
FROM creditcard
WHERE Class = 0;

-- Fraud Percentage
SELECT
(COUNT(CASE WHEN Class=1 THEN 1 END)*100.0/COUNT(*))
AS Fraud_Percentage
FROM creditcard;

-- Average Transaction Amount
SELECT AVG(Amount) AS Average_Transaction
FROM creditcard;

-- Average Fraud Amount
SELECT AVG(Amount) AS Average_Fraud_Amount
FROM creditcard
WHERE Class=1;

-- Highest Transaction
SELECT MAX(Amount) AS Highest_Transaction
FROM creditcard;

-- Top 10 Highest Transactions
SELECT *
FROM creditcard
ORDER BY Amount DESC
LIMIT 10;