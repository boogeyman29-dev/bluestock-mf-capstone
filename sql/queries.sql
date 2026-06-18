-- ==========================================
-- MUTUAL FUND ANALYTICS PLATFORM
-- SQL ANALYTICAL QUERIES
-- ==========================================


-- 1. Count total funds

SELECT 
    COUNT(*) AS total_funds
FROM dim_fund;



-- 2. Top performing funds by 5 year return

SELECT
    scheme_name,
    return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 10;



-- 3. Top performing funds by 3 year return

SELECT
    scheme_name,
    return_3yr_pct
FROM fact_performance
ORDER BY return_3yr_pct DESC
LIMIT 10;



-- 4. Average return by category

SELECT
    category,
    ROUND(AVG(return_5yr_pct),2) AS avg_5yr_return
FROM fact_performance
GROUP BY category;



-- 5. Highest AUM fund houses

SELECT
    fund_house,
    SUM(aum_crore) AS total_aum
FROM fact_aum
GROUP BY fund_house
ORDER BY total_aum DESC;



-- 6. Transaction analysis

SELECT
    transaction_type,
    COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY transaction_type;



-- 7. Risk vs Return analysis

SELECT
    scheme_name,
    risk_grade,
    return_3yr_pct,
    sharpe_ratio
FROM fact_performance
ORDER BY sharpe_ratio DESC
LIMIT 10;



-- 8. Lowest expense ratio funds

SELECT
    scheme_name,
    expense_ratio_pct
FROM fact_performance
ORDER BY expense_ratio_pct ASC
LIMIT 10;



-- 9. Fund category distribution

SELECT
    category,
    COUNT(*) AS number_of_funds
FROM dim_fund
GROUP BY category;



-- 10. Latest NAV performance

SELECT
    amfi_code,
    nav_date,
    nav
FROM fact_nav
ORDER BY nav_date DESC
LIMIT 10;