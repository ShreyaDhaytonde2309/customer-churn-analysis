SELECT
    COUNT(*) AS customers,
    SUM(Churn = 'Yes') AS churned,
    ROUND(100 * AVG(Churn = 'Yes'), 2) AS churn_rate
FROM customers;

SELECT
    Contract,
    COUNT(*) AS customers,
    ROUND(100 * AVG(Churn = 'Yes'), 2) AS churn_rate
FROM customers
GROUP BY Contract
ORDER BY churn_rate DESC;

SELECT
    PaymentMethod,
    COUNT(*) AS customers,
    ROUND(100 * AVG(Churn = 'Yes'), 2) AS churn_rate
FROM customers
GROUP BY PaymentMethod
ORDER BY churn_rate DESC;

SELECT
    CASE
        WHEN tenure <= 12 THEN '0-12 months'
        WHEN tenure <= 24 THEN '13-24 months'
        WHEN tenure <= 48 THEN '25-48 months'
        ELSE '49+ months'
    END AS tenure_group,
    COUNT(*) AS customers,
    ROUND(100 * AVG(Churn = 'Yes'), 2) AS churn_rate
FROM customers
GROUP BY tenure_group
ORDER BY MIN(tenure);

WITH revenue AS (
    SELECT
        SUM(MonthlyCharges) AS total_revenue,
        SUM(CASE WHEN Churn = 'Yes' THEN MonthlyCharges ELSE 0 END) AS lost_revenue
    FROM customers
)
SELECT
    ROUND(total_revenue, 2) AS monthly_revenue,
    ROUND(lost_revenue, 2) AS monthly_revenue_lost,
    ROUND(100 * lost_revenue / total_revenue, 2) AS lost_percent
FROM revenue;

WITH segments AS (
    SELECT
        InternetService,
        Contract,
        COUNT(*) AS customers,
        ROUND(100 * AVG(Churn = 'Yes'), 2) AS churn_rate
    FROM customers
    GROUP BY InternetService, Contract
)
SELECT
    InternetService,
    Contract,
    customers,
    churn_rate,
    RANK() OVER (ORDER BY churn_rate DESC) AS risk_rank
FROM segments
ORDER BY risk_rank;
