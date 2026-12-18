
# Bluestock Mutual Fund Analytics
## Day 1 – Data Quality Summary

### 1. Data Ingestion Overview

Successfully loaded all 10 CSV datasets using Pandas.

| Dataset | Rows | Columns |
|---|---:|---:|
| Fund Master | 40 | 15 |
| NAV History | 46,000 | 3 |
| AUM by Fund House | 90 | 5 |
| Monthly SIP Inflows | 48 | 6 |
| Category Inflows | 144 | 3 |
| Industry Folio Count | 21 | 6 |
| Scheme Performance | 40 | 19 |
| Investor Transactions | 32,778 | 13 |
| Portfolio Holdings | 322 | 8 |
| Benchmark Indices | 8,050 | 3 |

**Total records loaded: 87,533**

### 2. Data Quality Checks

- All 10 datasets loaded successfully.
- No duplicate rows found in any dataset.
- No missing AMFI codes in NAV History.
- Fund Master contains 40 unique AMFI codes.
- NAV History contains 40 unique AMFI codes.
- All 40 Fund Master codes exist in NAV History.

### 3. Fund Master Exploration

- Unique fund houses: 10
- Main categories: Equity, Debt
- Sub-categories: 12
- Risk grades: Moderate, Very High, Low, High, Moderately High

### 4. Missing Values

The Monthly SIP Inflows dataset contains 12 missing values in `yoy_growth_pct`.

All other columns across the 10 datasets have no missing values.

These missing values should be investigated before any imputation.

### 5. Data Type Observations

Date-related columns are currently stored as object/string data types.

They can be converted into datetime format during the data-cleaning stage.

### 6. API Verification Observation

Some AMFI scheme codes returned fund names that did not match the assignment's expected scheme names.

These discrepancies should be documented and verified against the supplied dataset and live MFAPI responses before finalizing scheme mappings.

### 7. Conclusion

Day 1 data ingestion was successful. All 10 CSV datasets were loaded, inspected, and validated.

No duplicate records or missing Fund Master AMFI codes were found.

The identified missing SIP growth values and live API scheme-code discrepancies require further investigation.
