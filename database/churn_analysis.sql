USE Churn_db;

SELECT * FROM Churn_stg;

SELECT COUNT(*) FROM Churn_stg;   -- should be 10000
DESCRIBE Churn_stg;

SELECT
	SUM(CASE WHEN CustomerId IS NULL THEN 1 ELSE 0 END) AS Customer_Id_Null_Count,
    SUM(CASE WHEN Surname IS NULL THEN 1 ELSE 0 END) AS Surname_Null_Count,
    SUM(CASE WHEN CreditScore IS NULL THEN 1 ELSE 0 END) AS CreditScore_Null_Count,
    SUM(CASE WHEN Geography IS NULL THEN 1 ELSE 0 END) AS Geography_Null_Count,
    SUM(CASE WHEN Gender IS NULL THEN 1 ELSE 0 END) AS Gender_Null_Count,
    SUM(CASE WHEN Age IS NULL THEN 1 ELSE 0 END) AS Age_Null_Count,
    SUM(CASE WHEN Tenure IS NULL THEN 1 ELSE 0 END) AS Tenure_Null_Count,
    SUM(CASE WHEN Balance IS NULL THEN 1 ELSE 0 END) AS Balance_Null_Count,
    SUM(CASE WHEN NumOfProducts IS NULL THEN 1 ELSE 0 END) AS NumOfProducts_Null_Count,
    SUM(CASE WHEN HasCrCard IS NULL THEN 1 ELSE 0 END) AS HasCrCard_Null_Count,
    SUM(CASE WHEN IsActiveMember IS NULL THEN 1 ELSE 0 END) AS IsActiveMember_Null_Count,
    SUM(CASE WHEN EstimatedSalary IS NULL THEN 1 ELSE 0 END) AS EstimatedSalary_Null_Count,
    SUM(CASE WHEN Exited IS NULL THEN 1 ELSE 0 END) AS Exited_Null_Count
FROM Churn_stg;

SELECT Gender, COUNT(Gender) AS TotalCount,
COUNT(Gender) * 100 / (SELECT COUNT(*) FROM Churn_stg) AS Percentage
FROM Churn_stg
GROUP BY Gender;

SELECT Tenure, COUNT(Tenure) AS TotalCount,
COUNT(Tenure) * 100 / (SELECT COUNT(*) FROM Churn_stg) AS Percentage
FROM Churn_stg
GROUP BY Tenure
ORDER BY Tenure;

SELECT Exited, COUNT(*) AS TotalCount,
COUNT(*) * 100 / (SELECT COUNT(*) FROM Churn_stg) AS Percentage
FROM Churn_stg
GROUP BY Exited;

SELECT Geography, COUNT(Geography) AS TotalCount,
COUNT(Geography) * 100 / (SELECT COUNT(*) FROM Churn_stg) AS Percentage
FROM Churn_stg
GROUP BY Geography
ORDER BY Percentage DESC;

SELECT DISTINCT NumOfProducts
FROM Churn_stg;

CREATE OR REPLACE VIEW ChurnData_vw AS
SELECT * FROM Churn_stg WHERE Exited IN (0, 1);

CREATE OR REPLACE VIEW JoinData_vw AS
SELECT * FROM Churn_stg WHERE Exited IS NULL;

SELECT Geography,
	COUNT(*) AS Customers,
    SUM(Exited) AS Churned,
    ROUND(AVG(Exited)*100, 1) AS ChurnRate
FROM ChurnData_vw
GROUP BY Geography
ORDER BY ChurnRate desc;