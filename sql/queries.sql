
-- =====================================================
-- BLUESTOCK MUTUAL FUND ANALYTICS
-- 10 Analytical SQL Queries
-- =====================================================

-- Q1. Top 5 Funds by AUM
SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;


-- Q2. Average NAV per Month
SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d
    ON n.date_key = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- Q3. SIP Year-on-Year Growth
WITH yearly_sip AS (
    SELECT
        CAST(SUBSTR(month, 1, 4) AS INTEGER) AS year,
        SUM(sip_inflow_crore) AS total_sip_inflow
    FROM src_monthly_sip_inflows
    GROUP BY CAST(SUBSTR(month, 1, 4) AS INTEGER)
),
sip_growth AS (
    SELECT
        year,
        total_sip_inflow,
        LAG(total_sip_inflow) OVER (ORDER BY year) AS previous_year
    FROM yearly_sip
)
SELECT
    year,
    ROUND(total_sip_inflow, 2) AS total_sip_inflow,
    ROUND(
        (total_sip_inflow - previous_year)
        * 100.0 / NULLIF(previous_year, 0), 2
    ) AS yoy_growth_pct
FROM sip_growth
ORDER BY year;


-- Q4. Number of Transactions by State
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_transaction_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- Q5. Funds with Expense Ratio Below 1%
SELECT
    scheme_name,
    fund_house,
    category,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct ASC;


-- Q6. Top 10 Funds by 1-Year Returns
SELECT
    f.scheme_name,
    f.fund_house,
    p.return_1yr_pct
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
ORDER BY p.return_1yr_pct DESC
LIMIT 10;


-- Q7. Average 3-Year Returns by Fund Category
SELECT
    f.category,
    ROUND(AVG(p.return_3yr_pct), 2) AS average_3yr_return
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
GROUP BY f.category
ORDER BY average_3yr_return DESC;


-- Q8. Transaction Amount by Transaction Type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount_inr DESC;


-- Q9. Top 10 Stocks by Portfolio Weight
SELECT
    stock_symbol,
    stock_name,
    sector,
    ROUND(AVG(weight_pct), 2) AS average_weight_pct
FROM src_portfolio_holdings
GROUP BY stock_symbol, stock_name, sector
ORDER BY average_weight_pct DESC
LIMIT 10;


-- Q10. Total AUM by Fund House
SELECT
    fund_house,
    ROUND(AVG(aum_crore), 2) AS average_aum_crore,
    MAX(aum_crore) AS highest_aum_crore
FROM fact_aum
GROUP BY fund_house
ORDER BY average_aum_crore DESC;
