import pandas as pd
import os

input_file = "data/raw/01_fund_master.csv"
output_file = "data/processed/01_fund_master.csv"

df = pd.read_csv(input_file)

print("Original shape:", df.shape)

# Convert launch_date to datetime
df["launch_date"] = pd.to_datetime(
    df["launch_date"], errors="coerce"
)

# Remove rows with missing critical fields
df = df.dropna(subset=[
    "amfi_code", "fund_house", "scheme_name", "launch_date"
])

# Remove duplicate fund records
df = df.drop_duplicates(subset=["amfi_code"])

# Validate numeric values
df = df[
    (df["expense_ratio_pct"] >= 0) &
    (df["exit_load_pct"] >= 0) &
    (df["min_sip_amount"] >= 0) &
    (df["min_lumpsum_amount"] >= 0)
]

# Sort by AMFI code
df = df.sort_values("amfi_code")

os.makedirs("data/processed", exist_ok=True)
df.to_csv(output_file, index=False)

print("Final shape:", df.shape)
print("Missing values:\n", df.isnull().sum())
print("Saved:", output_file)