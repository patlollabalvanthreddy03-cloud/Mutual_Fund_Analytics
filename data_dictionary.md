

# Bluestock Mutual Fund Analytics

## Data Dictionary



**Database:** `bluestock_mf.db`  

**Database Engine:** SQLite  

**Data Processing:** Python, Pandas, SQLAlchemy  

**Schema Type:** Star Schema  

**Source Directory:** `data/processed/`



---



## 1. Project Overview



This data dictionary documents the source datasets, database tables, columns, data types, business definitions, and relationships used in the Bluestock Mutual Fund Analytics project.



The database contains six analytical schema tables:

- `dim_fund`

- `dim_date`

- `fact_nav`

- `fact_transactions`

- `fact_performance`

- `fact_aum`



All ten cleaned CSV datasets are also preserved as source tables with the `src_` prefix.



---



## 2. Dimension Tables



### 2.1 dim_fund



**Description:** Stores mutual fund scheme master information.



**Source:** `01_fund_master.csv`



| Column | Data Type | Description |

|---|---|---|

| amfi_code | INTEGER | Unique AMFI scheme identifier; Primary Key |

| fund_house | TEXT | Asset management company |

| scheme_name | TEXT | Mutual fund scheme name |

| category | TEXT | Fund category |

| sub_category | TEXT | Fund sub-category |

| plan | TEXT | Scheme plan |

| launch_date | TEXT | Scheme launch date |

| benchmark | TEXT | Benchmark index |

| expense_ratio_pct | REAL | Annual expense ratio percentage |

| exit_load_pct | REAL | Exit load percentage |

| min_sip_amount | REAL | Minimum SIP investment |

| min_lumpsum_amount | REAL | Minimum lump-sum investment |

| fund_manager | TEXT | Fund manager name |

| risk_category | TEXT | Scheme risk classification |

| sebi_category_code | TEXT | SEBI category code |



### 2.2 dim_date



**Description:** Stores calendar attributes used for time-based analysis.



**Source:** Derived from NAV history, investor transactions, and AUM dates.



| Column | Data Type | Description |

|---|---|---|

| date_key | INTEGER | Date identifier in YYYYMMDD format; Primary Key |

| full_date | TEXT | Calendar date |

| year | INTEGER | Calendar year |

| quarter | INTEGER | Calendar quarter |

| month | INTEGER | Month number |

| month_name | TEXT | Month name |

| day | INTEGER | Day of month |



---



## 3. Fact Tables



### 3.1 fact_nav



**Description:** Stores historical NAV observations for mutual fund schemes.



**Source:** `02_nav_history.csv`



| Column | Data Type | Description |

|---|---|---|

| nav_id | INTEGER | Auto-generated record identifier; Primary Key |

| amfi_code | INTEGER | Fund identifier; Foreign Key |

| date_key | INTEGER | NAV date; Foreign Key |

| nav | REAL | Net Asset Value; must be positive |



**Business Use:** Historical NAV trends and monthly average NAV analysis.



### 3.2 fact_transactions



**Description:** Stores investor mutual fund transaction records.



**Source:** `08_investor_transactions.csv`



| Column | Data Type | Description |

|---|---|---|

| transaction_id | INTEGER | Auto-generated transaction identifier; Primary Key |

| investor_id | TEXT | Investor identifier |

| transaction_date_key | INTEGER | Transaction date; Foreign Key |

| amfi_code | INTEGER | Fund identifier; Foreign Key |

| transaction_type | TEXT | SIP, Lumpsum, or Redemption |

| amount_inr | REAL | Transaction amount in INR |

| state | TEXT | Investor state |

| city | TEXT | Investor city |

| city_tier | TEXT | City classification |

| age_group | TEXT | Investor age group |

| gender | TEXT | Investor gender category |

| annual_income_lakh | REAL | Annual income in lakh |

| payment_mode | TEXT | Transaction payment method |

| kyc_status | TEXT | KYC verification status |



**Business Use:** Transaction trends, SIP analysis, investor geography, and transaction value analysis.



### 3.3 fact_performance



**Description:** Stores mutual fund scheme performance and risk metrics.



**Source:** `07_scheme_performance.csv`



| Column | Data Type | Description |

|---|---|---|

| performance_id | INTEGER | Auto-generated identifier; Primary Key |

| amfi_code | INTEGER | Fund identifier; Foreign Key |

| return_1yr_pct | REAL | One-year return percentage |

| return_3yr_pct | REAL | Three-year return percentage |

| return_5yr_pct | REAL | Five-year return percentage |

| benchmark_3yr_pct | REAL | Three-year benchmark return |

| alpha | REAL | Excess return measure |

| beta | REAL | Market sensitivity measure |

| sharpe_ratio | REAL | Risk-adjusted return measure |

| sortino_ratio | REAL | Downside risk-adjusted return |

| std_dev_ann_pct | REAL | Annualized standard deviation |

| max_drawdown_pct | REAL | Maximum peak-to-trough decline |

| aum_crore | REAL | Assets under management in crore |

| expense_ratio_pct | REAL | Annual expense ratio |

| morningstar_rating | INTEGER | Scheme rating |

| risk_grade | TEXT | Risk classification grade |



**Business Use:** Fund performance comparison, risk analysis, and expense ratio evaluation.



### 3.4 fact_aum



**Description:** Stores fund-house-level Assets Under Management information.



**Source:** `03_aum_by_fund_house.csv`



| Column | Data Type | Description |

|---|---|---|

| aum_id | INTEGER | Auto-generated identifier; Primary Key |

| date_key | INTEGER | Reporting date; Foreign Key |

| fund_house | TEXT | Asset management company |

| aum_lakh_crore | REAL | AUM in lakh crore |

| aum_crore | REAL | AUM in crore |

| num_schemes | INTEGER | Number of schemes |



**Business Use:** Fund-house AUM comparison and growth analysis.



---



## 4. Source Dataset Reference



All ten cleaned datasets are stored in `data/processed/`.



| Source File | Database Source Table | Description |

|---|---|---|

| 01_fund_master.csv | src_fund_master | Scheme master details |

| 02_nav_history.csv | src_nav_history | Historical NAV records |

| 03_aum_by_fund_house.csv | src_aum_by_fund_house | Fund-house AUM |

| 04_monthly_sip_inflows.csv | src_monthly_sip_inflows | Monthly SIP statistics |

| 05_category_inflows.csv | src_category_inflows | Category-wise inflows |

| 06_industry_folio_count.csv | src_industry_folio_count | Industry folio statistics |

| 07_scheme_performance.csv | src_scheme_performance | Scheme performance metrics |

| 08_investor_transactions.csv | src_investor_transactions | Investor transactions |

| 09_portfolio_holdings.csv | src_portfolio_holdings | Scheme portfolio holdings |

| 10_benchmark_indices.csv | src_benchmark_indices | Benchmark index values |



### Additional Scheme Performance Validation Fields



The cleaned `src_scheme_performance` source table contains two additional validation columns:



- `anomaly_flag` (INTEGER/BOOLEAN): Indicates whether a validation anomaly was detected (1 = anomaly, 0 = no anomaly).

- `anomaly_notes` (TEXT): Describes the detected validation issue, if any.



**Validation results:**

- Total records checked: 40

- Anomalies detected: 0

- Expense ratio violations: 0

- All return fields passed numeric validation.



These fields are retained in the cleaned source dataset and source database table. They are not included in the curated `fact_performance` table.



---



## 5. Database Relationships



- `dim_fund.amfi_code` → `fact_nav.amfi_code`

- `dim_date.date_key` → `fact_nav.date_key`

- `dim_fund.amfi_code` → `fact_transactions.amfi_code`

- `dim_date.date_key` → `fact_transactions.transaction_date_key`

- `dim_fund.amfi_code` → `fact_performance.amfi_code`

- `dim_date.date_key` → `fact_aum.date_key`



**Note:** `fact_aum` contains fund-house-level aggregated data. Therefore, it does not directly reference an individual fund.



---



## 6. Data Quality and Validation



The following checks were performed during data preparation and database loading:



- Missing values were inspected across all ten source datasets.

- Duplicate records were checked.

- Date fields were standardized.

- NAV values were validated as positive.

- Transaction amounts were validated as positive.

- Transaction types and KYC statuses were inspected.

- Expense ratios were checked against the specified range of 0.1% to 2.5%.

- Primary key and foreign key relationships were tested.

- Database integrity was verified using SQLite integrity checks.



**Database Verification Results:**

- Foreign Key Check: Passed

- Database Integrity Check: Passed



---



## 7. Technology Stack



| Technology | Purpose |

|---|---|

| Python | Data processing and automation |

| Pandas | Data cleaning and transformation |

| SQLite | Relational database |

| SQLAlchemy | Database connectivity |

| SQL | Schema design and analytical queries |



---



**Document Status:** Day 2 Database Design and Loading Documentation  

**Project:** Bluestock Mutual Fund Analytics



## 8. Detailed Source Dataset Column Reference

This section documents all 10 cleaned source datasets, including column names, SQLite-compatible data types, and business definitions.

### 8.1 Fund Master (`01_fund_master.csv`)

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | INTEGER | Unique AMFI scheme identifier. |
| fund_house | TEXT | Asset management company managing the fund. |
| scheme_name | TEXT | Official mutual fund scheme name. |
| category | TEXT | Broad investment category. |
| sub_category | TEXT | Specific investment classification. |
| plan | TEXT | Scheme plan, such as Direct or Regular. |
| launch_date | TEXT | Scheme launch date. |
| benchmark | TEXT | Benchmark index used for performance comparison. |
| expense_ratio_pct | REAL | Annual expense ratio in percentage. |
| exit_load_pct | REAL | Applicable exit load percentage. |
| min_sip_amount | INTEGER | Minimum SIP investment amount. |
| min_lumpsum_amount | INTEGER | Minimum lump-sum investment amount. |
| fund_manager | TEXT | Fund manager responsible for the scheme. |
| risk_category | TEXT | Scheme risk classification. |
| sebi_category_code | TEXT | SEBI category identifier. |

### 8.2 NAV History (`02_nav_history.csv`)

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | INTEGER | AMFI identifier of the mutual fund scheme. |
| date | TEXT | Date on which NAV is recorded (ISO date format). |
| nav | REAL | Net Asset Value per unit. |

### 8.3 AUM by Fund House (`03_aum_by_fund_house.csv`)

| Column | Data Type | Business Definition |
|---|---|---|
| date | TEXT | Reporting date of assets under management. |
| fund_house | TEXT | Asset management company name. |
| aum_lakh_crore | REAL | Assets under management in lakh crore rupees. |
| aum_crore | INTEGER | Assets under management in crore rupees. |
| num_schemes | INTEGER | Number of schemes managed by the fund house. |

### 8.4 Monthly SIP Inflows (`04_monthly_sip_inflows.csv`)

| Column | Data Type | Business Definition |
|---|---|---|
| month | TEXT | Reporting month in YYYY-MM format. |
| sip_inflow_crore | INTEGER | Monthly SIP contribution in crore rupees. |
| active_sip_accounts_crore | REAL | Active SIP accounts, measured in crore. |
| new_sip_accounts_lakh | REAL | Newly registered SIP accounts, measured in lakh. |
| sip_aum_lakh_crore | REAL | SIP assets under management in lakh crore rupees. |
| yoy_growth_pct | REAL | Year-on-year SIP inflow growth percentage. Null when prior-year comparison is unavailable. |

### 8.5 Category Inflows (`05_category_inflows.csv`)

| Column | Data Type | Business Definition |
|---|---|---|
| month | TEXT | Reporting month in YYYY-MM format. |
| category | TEXT | Mutual fund investment category. |
| net_inflow_crore | REAL | Net investor inflow or outflow in crore rupees. |

### 8.6 Industry Folio Count (`06_industry_folio_count.csv`)

| Column | Data Type | Business Definition |
|---|---|---|
| month | TEXT | Reporting month in YYYY-MM format. |
| total_folios_crore | REAL | Total mutual fund folios in crore. |
| equity_folios_crore | REAL | Equity mutual fund folios in crore. |
| debt_folios_crore | REAL | Debt mutual fund folios in crore. |
| hybrid_folios_crore | REAL | Hybrid mutual fund folios in crore. |
| others_folios_crore | REAL | Folios belonging to other fund categories in crore. |

### 8.7 Scheme Performance (`07_scheme_performance.csv`)

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | INTEGER | Unique AMFI scheme identifier. |
| scheme_name | TEXT | Mutual fund scheme name. |
| fund_house | TEXT | Asset management company managing the scheme. |
| category | TEXT | Mutual fund investment category. |
| plan | TEXT | Scheme plan type. |
| return_1yr_pct | REAL | One-year scheme return percentage. |
| return_3yr_pct | REAL | Three-year scheme return percentage. |
| return_5yr_pct | REAL | Five-year scheme return percentage. |
| benchmark_3yr_pct | REAL | Benchmark three-year return percentage. |
| alpha | REAL | Risk-adjusted excess return relative to benchmark. |
| beta | REAL | Measure of scheme sensitivity to market movements. |
| sharpe_ratio | REAL | Risk-adjusted return measured using total volatility. |
| sortino_ratio | REAL | Risk-adjusted return measured using downside risk. |
| std_dev_ann_pct | REAL | Annualised standard deviation of returns. |
| max_drawdown_pct | REAL | Maximum observed peak-to-trough decline percentage. |
| aum_crore | INTEGER | Scheme assets under management in crore rupees. |
| expense_ratio_pct | REAL | Annual scheme expense ratio percentage. |
| morningstar_rating | INTEGER | Morningstar scheme rating. |
| risk_grade | TEXT | Scheme risk classification or grade. |
| anomaly_notes | TEXT | Description of detected data-quality anomalies; null when none are detected. |
| anomaly_flag | INTEGER (BOOLEAN) | Boolean indicator showing whether an anomaly was detected (1 = Yes, 0 = No). |

### 8.8 Investor Transactions (`08_investor_transactions.csv`)

| Column | Data Type | Business Definition |
|---|---|---|
| investor_id | TEXT | Unique investor identifier. |
| transaction_date | TEXT | Date of the investment transaction. |
| amfi_code | INTEGER | AMFI scheme identifier associated with the transaction. |
| transaction_type | TEXT | Transaction classification: SIP, Lumpsum, or Redemption. |
| amount_inr | INTEGER | Transaction amount in Indian rupees. |
| state | TEXT | Investor's state. |
| city | TEXT | Investor's city. |
| city_tier | TEXT | Classification of city by tier. |
| age_group | TEXT | Investor age-group category. |
| gender | TEXT | Gender category recorded in the source dataset. |
| annual_income_lakh | REAL | Investor annual income in lakh rupees. |
| payment_mode | TEXT | Payment method used for the transaction. |
| kyc_status | TEXT | KYC verification status: Verified or Pending. |

### 8.9 Portfolio Holdings (`09_portfolio_holdings.csv`)

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | INTEGER | AMFI scheme identifier. |
| stock_symbol | TEXT | Stock market trading symbol. |
| stock_name | TEXT | Name of the underlying stock. |
| sector | TEXT | Industry sector of the stock. |
| weight_pct | REAL | Stock weight in the mutual fund portfolio percentage. |
| market_value_cr | REAL | Market value of the holding in crore rupees. |
| current_price_inr | REAL | Current stock price in Indian rupees. |
| portfolio_date | TEXT | Date of the portfolio holding snapshot. |

### 8.10 Benchmark Indices (`10_benchmark_indices.csv`)

| Column | Data Type | Business Definition |
|---|---|---|
| date | TEXT | Date of benchmark index observation. |
| index_name | TEXT | Name of the benchmark market index. |
| close_value | REAL | Closing value of the benchmark index. |

### 8.11 Source Data Type Convention

- INTEGER: Whole-number values and identifiers.
- REAL: Decimal and percentage values.
- TEXT: Names, categories, dates, and descriptive fields.
- BOOLEAN: Logical flag stored as INTEGER in SQLite (1 or 0).

**Total source datasets documented:** 10  
**Total source columns documented:** 83  
**Database:** bluestock_mf.db
