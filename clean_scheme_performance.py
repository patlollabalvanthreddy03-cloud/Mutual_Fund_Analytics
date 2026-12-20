
import pandas as pd

input_file = "data/raw/07_scheme_performance.csv"
output_file = "data/processed/07_scheme_performance.csv"

# Load raw dataset
df = pd.read_csv(input_file)

print("Original shape:", df.shape)

# Convert numeric columns safely
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove exact duplicate rows
df = df.drop_duplicates()

# Remove duplicate AMFI codes
df = df.drop_duplicates(subset=["amfi_code"])

# Remove records with missing essential information
df = df.dropna(
    subset=["amfi_code", "scheme_name", "fund_house"]
)

# Keep valid ratings
df = df[df["morningstar_rating"].between(1, 5)]

# Keep non-negative AUM
df = df[df["aum_crore"] >= 0]

# Flag anomalies instead of silently deleting them
df["anomaly_notes"] = ""

# Validate numeric return fields
return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct"
]

for column in return_columns:
    invalid = df[column].isna()
    df.loc[invalid, "anomaly_notes"] += (
        column + " is missing or non-numeric; "
    )

# Validate expense ratio: expected range 0.1% to 2.5%
invalid_expense = ~df["expense_ratio_pct"].between(0.1, 2.5)

df.loc[invalid_expense, "anomaly_notes"] += (
    "Expense ratio outside 0.1%-2.5%; "
)

# Create anomaly flag
df["anomaly_flag"] = df["anomaly_notes"].ne("")

# Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nSCHEME PERFORMANCE CLEANING COMPLETED!")
print("Final shape:", df.shape)
print("Anomaly records:", df["anomaly_flag"].sum())
print("Expense ratio violations:", invalid_expense.sum())
print("Missing return values:", df[return_columns].isna().sum().to_dict())
print("Missing values:\n", df.isnull().sum())
print("Saved to:", output_file)
