

\# Bluestock Mutual Fund Analytics

\## Data Dictionary



\*\*Database:\*\* `bluestock\_mf.db`  

\*\*Database Engine:\*\* SQLite  

\*\*Data Processing:\*\* Python, Pandas, SQLAlchemy  

\*\*Schema Type:\*\* Star Schema  

\*\*Source Directory:\*\* `data/processed/`



\---



\## 1. Project Overview



This data dictionary documents the source datasets, database tables, columns, data types, business definitions, and relationships used in the Bluestock Mutual Fund Analytics project.



The database contains six analytical schema tables:

\- `dim\_fund`

\- `dim\_date`

\- `fact\_nav`

\- `fact\_transactions`

\- `fact\_performance`

\- `fact\_aum`



All ten cleaned CSV datasets are also preserved as source tables with the `src\_` prefix.



\---



\## 2. Dimension Tables



\### 2.1 dim\_fund



\*\*Description:\*\* Stores mutual fund scheme master information.



\*\*Source:\*\* `01\_fund\_master.csv`



| Column | Data Type | Description |

|---|---|---|

| amfi\_code | INTEGER | Unique AMFI scheme identifier; Primary Key |

| fund\_house | TEXT | Asset management company |

| scheme\_name | TEXT | Mutual fund scheme name |

| category | TEXT | Fund category |

| sub\_category | TEXT | Fund sub-category |

| plan | TEXT | Scheme plan |

| launch\_date | TEXT | Scheme launch date |

| benchmark | TEXT | Benchmark index |

| expense\_ratio\_pct | REAL | Annual expense ratio percentage |

| exit\_load\_pct | REAL | Exit load percentage |

| min\_sip\_amount | REAL | Minimum SIP investment |

| min\_lumpsum\_amount | REAL | Minimum lump-sum investment |

| fund\_manager | TEXT | Fund manager name |

| risk\_category | TEXT | Scheme risk classification |

| sebi\_category\_code | TEXT | SEBI category code |



\### 2.2 dim\_date



\*\*Description:\*\* Stores calendar attributes used for time-based analysis.



\*\*Source:\*\* Derived from NAV history, investor transactions, and AUM dates.



| Column | Data Type | Description |

|---|---|---|

| date\_key | INTEGER | Date identifier in YYYYMMDD format; Primary Key |

| full\_date | TEXT | Calendar date |

| year | INTEGER | Calendar year |

| quarter | INTEGER | Calendar quarter |

| month | INTEGER | Month number |

| month\_name | TEXT | Month name |

| day | INTEGER | Day of month |



\---



\## 3. Fact Tables



\### 3.1 fact\_nav



\*\*Description:\*\* Stores historical NAV observations for mutual fund schemes.



\*\*Source:\*\* `02\_nav\_history.csv`



| Column | Data Type | Description |

|---|---|---|

| nav\_id | INTEGER | Auto-generated record identifier; Primary Key |

| amfi\_code | INTEGER | Fund identifier; Foreign Key |

| date\_key | INTEGER | NAV date; Foreign Key |

| nav | REAL | Net Asset Value; must be positive |



\*\*Business Use:\*\* Historical NAV trends and monthly average NAV analysis.



\### 3.2 fact\_transactions



\*\*Description:\*\* Stores investor mutual fund transaction records.



\*\*Source:\*\* `08\_investor\_transactions.csv`



| Column | Data Type | Description |

|---|---|---|

| transaction\_id | INTEGER | Auto-generated transaction identifier; Primary Key |

| investor\_id | TEXT | Investor identifier |

| transaction\_date\_key | INTEGER | Transaction date; Foreign Key |

| amfi\_code | INTEGER | Fund identifier; Foreign Key |

| transaction\_type | TEXT | SIP, Lumpsum, or Redemption |

| amount\_inr | REAL | Transaction amount in INR |

| state | TEXT | Investor state |

| city | TEXT | Investor city |

| city\_tier | TEXT | City classification |

| age\_group | TEXT | Investor age group |

| gender | TEXT | Investor gender category |

| annual\_income\_lakh | REAL | Annual income in lakh |

| payment\_mode | TEXT | Transaction payment method |

| kyc\_status | TEXT | KYC verification status |



\*\*Business Use:\*\* Transaction trends, SIP analysis, investor geography, and transaction value analysis.



\### 3.3 fact\_performance



\*\*Description:\*\* Stores mutual fund scheme performance and risk metrics.



\*\*Source:\*\* `07\_scheme\_performance.csv`



| Column | Data Type | Description |

|---|---|---|

| performance\_id | INTEGER | Auto-generated identifier; Primary Key |

| amfi\_code | INTEGER | Fund identifier; Foreign Key |

| return\_1yr\_pct | REAL | One-year return percentage |

| return\_3yr\_pct | REAL | Three-year return percentage |

| return\_5yr\_pct | REAL | Five-year return percentage |

| benchmark\_3yr\_pct | REAL | Three-year benchmark return |

| alpha | REAL | Excess return measure |

| beta | REAL | Market sensitivity measure |

| sharpe\_ratio | REAL | Risk-adjusted return measure |

| sortino\_ratio | REAL | Downside risk-adjusted return |

| std\_dev\_ann\_pct | REAL | Annualized standard deviation |

| max\_drawdown\_pct | REAL | Maximum peak-to-trough decline |

| aum\_crore | REAL | Assets under management in crore |

| expense\_ratio\_pct | REAL | Annual expense ratio |

| morningstar\_rating | INTEGER | Scheme rating |

| risk\_grade | TEXT | Risk classification grade |



\*\*Business Use:\*\* Fund performance comparison, risk analysis, and expense ratio evaluation.



\### 3.4 fact\_aum



\*\*Description:\*\* Stores fund-house-level Assets Under Management information.



\*\*Source:\*\* `03\_aum\_by\_fund\_house.csv`



| Column | Data Type | Description |

|---|---|---|

| aum\_id | INTEGER | Auto-generated identifier; Primary Key |

| date\_key | INTEGER | Reporting date; Foreign Key |

| fund\_house | TEXT | Asset management company |

| aum\_lakh\_crore | REAL | AUM in lakh crore |

| aum\_crore | REAL | AUM in crore |

| num\_schemes | INTEGER | Number of schemes |



\*\*Business Use:\*\* Fund-house AUM comparison and growth analysis.



\---



\## 4. Source Dataset Reference



All ten cleaned datasets are stored in `data/processed/`.



| Source File | Database Source Table | Description |

|---|---|---|

| 01\_fund\_master.csv | src\_fund\_master | Scheme master details |

| 02\_nav\_history.csv | src\_nav\_history | Historical NAV records |

| 03\_aum\_by\_fund\_house.csv | src\_aum\_by\_fund\_house | Fund-house AUM |

| 04\_monthly\_sip\_inflows.csv | src\_monthly\_sip\_inflows | Monthly SIP statistics |

| 05\_category\_inflows.csv | src\_category\_inflows | Category-wise inflows |

| 06\_industry\_folio\_count.csv | src\_industry\_folio\_count | Industry folio statistics |

| 07\_scheme\_performance.csv | src\_scheme\_performance | Scheme performance metrics |

| 08\_investor\_transactions.csv | src\_investor\_transactions | Investor transactions |

| 09\_portfolio\_holdings.csv | src\_portfolio\_holdings | Scheme portfolio holdings |

| 10\_benchmark\_indices.csv | src\_benchmark\_indices | Benchmark index values |



\### Additional Scheme Performance Validation Fields



The cleaned `src\_scheme\_performance` source table contains two additional validation columns:



\- `anomaly\_flag` (INTEGER/BOOLEAN): Indicates whether a validation anomaly was detected (1 = anomaly, 0 = no anomaly).

\- `anomaly\_notes` (TEXT): Describes the detected validation issue, if any.



\*\*Validation results:\*\*

\- Total records checked: 40

\- Anomalies detected: 0

\- Expense ratio violations: 0

\- All return fields passed numeric validation.



These fields are retained in the cleaned source dataset and source database table. They are not included in the curated `fact\_performance` table.



\---



\## 5. Database Relationships



\- `dim\_fund.amfi\_code` → `fact\_nav.amfi\_code`

\- `dim\_date.date\_key` → `fact\_nav.date\_key`

\- `dim\_fund.amfi\_code` → `fact\_transactions.amfi\_code`

\- `dim\_date.date\_key` → `fact\_transactions.transaction\_date\_key`

\- `dim\_fund.amfi\_code` → `fact\_performance.amfi\_code`

\- `dim\_date.date\_key` → `fact\_aum.date\_key`



\*\*Note:\*\* `fact\_aum` contains fund-house-level aggregated data. Therefore, it does not directly reference an individual fund.



\---



\## 6. Data Quality and Validation



The following checks were performed during data preparation and database loading:



\- Missing values were inspected across all ten source datasets.

\- Duplicate records were checked.

\- Date fields were standardized.

\- NAV values were validated as positive.

\- Transaction amounts were validated as positive.

\- Transaction types and KYC statuses were inspected.

\- Expense ratios were checked against the specified range of 0.1% to 2.5%.

\- Primary key and foreign key relationships were tested.

\- Database integrity was verified using SQLite integrity checks.



\*\*Database Verification Results:\*\*

\- Foreign Key Check: Passed

\- Database Integrity Check: Passed



\---



\## 7. Technology Stack



| Technology | Purpose |

|---|---|

| Python | Data processing and automation |

| Pandas | Data cleaning and transformation |

| SQLite | Relational database |

| SQLAlchemy | Database connectivity |

| SQL | Schema design and analytical queries |



\---



\*\*Document Status:\*\* Day 2 Database Design and Loading Documentation  

\*\*Project:\*\* Bluestock Mutual Fund Analytics



