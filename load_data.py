
import pandas as pd
from sqlalchemy import create_engine, event, Text

# 1. Database connection
engine = create_engine("sqlite:///bluestock_mf.db")

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

# 2. Load all 10 cleaned CSV datasets
files = {
    "fund_master": "01_fund_master.csv",
    "nav_history": "02_nav_history.csv",
    "aum_by_fund_house": "03_aum_by_fund_house.csv",
    "monthly_sip_inflows": "04_monthly_sip_inflows.csv",
    "category_inflows": "05_category_inflows.csv",
    "industry_folio_count": "06_industry_folio_count.csv",
    "scheme_performance": "07_scheme_performance.csv",
    "investor_transactions": "08_investor_transactions.csv",
    "portfolio_holdings": "09_portfolio_holdings.csv",
    "benchmark_indices": "10_benchmark_indices.csv"
}

data = {}

for name, filename in files.items():
    data[name] = pd.read_csv(f"data/processed/{filename}")

    source_dtype = (
        {"anomaly_notes": Text()}
        if name == "scheme_performance"
        else None
    )

    data[name].to_sql(
        f"src_{name}",
        engine,
        if_exists="replace",
        index=False,
        dtype=source_dtype
    )

    print(f"Loaded source: {name} | Rows: {len(data[name])}")

# 3. Prepare dimension tables
funds = data["fund_master"].drop_duplicates(
    subset=["amfi_code"]
).copy()

date_columns = [
    pd.to_datetime(data["nav_history"]["date"]),
    pd.to_datetime(data["investor_transactions"]["transaction_date"]),
    pd.to_datetime(data["aum_by_fund_house"]["date"])
]

all_dates = pd.concat(date_columns).drop_duplicates().sort_values()

dim_date = pd.DataFrame({"full_date": all_dates.dt.strftime("%Y-%m-%d")})
dates = pd.to_datetime(dim_date["full_date"])

dim_date.insert(
    0,
    "date_key",
    dates.dt.strftime("%Y%m%d").astype(int)
)
dim_date["year"] = dates.dt.year
dim_date["quarter"] = dates.dt.quarter
dim_date["month"] = dates.dt.month
dim_date["month_name"] = dates.dt.month_name()
dim_date["day"] = dates.dt.day

# 4. Prepare NAV fact table
nav = data["nav_history"].copy()
nav["date"] = pd.to_datetime(nav["date"]).dt.strftime("%Y-%m-%d")

nav = nav.merge(
    dim_date[["full_date", "date_key"]],
    left_on="date",
    right_on="full_date",
    how="left"
)

fact_nav = nav[["amfi_code", "date_key", "nav"]].copy()

# 5. Prepare transaction fact table
transactions = data["investor_transactions"].copy()
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
).dt.strftime("%Y-%m-%d")

transactions = transactions.merge(
    dim_date[["full_date", "date_key"]],
    left_on="transaction_date",
    right_on="full_date",
    how="left"
)

fact_transactions = transactions[
    [
        "investor_id", "date_key", "amfi_code",
        "transaction_type", "amount_inr", "state",
        "city", "city_tier", "age_group", "gender",
        "annual_income_lakh", "payment_mode", "kyc_status"
    ]
].rename(columns={"date_key": "transaction_date_key"})

# 6. Prepare performance fact table
fact_performance = data["scheme_performance"][
    [
        "amfi_code", "return_1yr_pct", "return_3yr_pct",
        "return_5yr_pct", "benchmark_3yr_pct", "alpha",
        "beta", "sharpe_ratio", "sortino_ratio",
        "std_dev_ann_pct", "max_drawdown_pct",
        "aum_crore", "expense_ratio_pct",
        "morningstar_rating", "risk_grade"
    ]
].copy()

# 7. Prepare AUM fact table
aum = data["aum_by_fund_house"].copy()
aum["date"] = pd.to_datetime(aum["date"]).dt.strftime("%Y-%m-%d")

aum = aum.merge(
    dim_date[["full_date", "date_key"]],
    left_on="date",
    right_on="full_date",
    how="left"
)

fact_aum = aum[
    ["date_key", "fund_house", "aum_lakh_crore", "aum_crore", "num_schemes"]
].copy()

# 8. Clear old records before reloading
with engine.begin() as connection:
    for table in [
        "fact_nav",
        "fact_transactions",
        "fact_performance",
        "fact_aum",
        "dim_date",
        "dim_fund"
    ]:
        connection.exec_driver_sql(f"DELETE FROM {table}")

# 9. Load dimension tables
funds.to_sql("dim_fund", engine, if_exists="append", index=False)
dim_date.to_sql("dim_date", engine, if_exists="append", index=False)

# 10. Load fact tables
fact_nav.to_sql("fact_nav", engine, if_exists="append", index=False)
fact_transactions.to_sql(
    "fact_transactions", engine, if_exists="append", index=False
)
fact_performance.to_sql(
    "fact_performance", engine, if_exists="append", index=False
)
fact_aum.to_sql("fact_aum", engine, if_exists="append", index=False)

# 11. Verify row counts
print("\nDATABASE LOAD SUMMARY")
print("---------------------")

with engine.connect() as connection:
    for table in [
        "dim_fund",
        "dim_date",
        "fact_nav",
        "fact_transactions",
        "fact_performance",
        "fact_aum"
    ]:
        count = connection.exec_driver_sql(
            f"SELECT COUNT(*) FROM {table}"
        ).scalar()
        print(f"{table}: {count} rows")

print("\nAll datasets loaded successfully!")
