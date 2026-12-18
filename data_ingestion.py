
import pandas as pd
from pathlib import Path

# Folder containing the 10 datasets
data_folder = Path("data/raw")

# Required datasets
files = [
    "01_fund_master.csv",
    "02_nav_history.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

print("=" * 60)
print("BLUESTOCK - MUTUAL FUND DATA INGESTION")
print("=" * 60)

datasets = {}

for file in files:
    file_path = data_folder / file

    print(f"\n\n{'=' * 60}")
    print(f"DATASET: {file}")
    print("=" * 60)

    try:
        df = pd.read_csv(file_path)
        datasets[file] = df

        print("\nShape:", df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:", df.duplicated().sum())

    except FileNotFoundError:
        print("ERROR: File not found:", file_path)

    except Exception as error:
        print("ERROR:", error)

print("\n\n" + "=" * 60)
print("DATA INGESTION COMPLETED")
print("Successfully loaded:", len(datasets), "out of", len(files))
print("=" * 60)
print("\n" + "=" * 60)
print("DATA QUALITY VALIDATION")
print("=" * 60)

fund_master = datasets["01_fund_master.csv"]
nav_history = datasets["02_nav_history.csv"]
scheme_performance = datasets["07_scheme_performance.csv"]

print("\nUnique Fund Houses:")
print(fund_master["fund_house"].nunique())

print("\nFund Categories:")
print(fund_master["category"].unique())

print("\nSub Categories:")
print(fund_master["sub_category"].unique())

print("\nRisk Grades:")
print(scheme_performance["risk_grade"].unique())

print("\nAMFI Code Validation:")

master_codes = set(fund_master["amfi_code"].dropna())
nav_codes = set(nav_history["amfi_code"].dropna())

missing_codes = master_codes - nav_codes

print("Unique codes in Fund Master:", len(master_codes))
print("Unique codes in NAV History:", len(nav_codes))
print("Missing codes in NAV History:", len(missing_codes))
print("Missing AMFI Codes:", sorted(missing_codes))