import pandas as pd

# Load raw dataset
df = pd.read_csv("data/raw/09_portfolio_holdings.csv")

print("Original shape:", df.shape)

# Convert portfolio date
df["portfolio_date"] = pd.to_datetime(
    df["portfolio_date"],
    errors="coerce"
)

# Remove rows with missing critical values
df = df.dropna()

# Remove duplicate fund-stock-date records
df = df.drop_duplicates(
    subset=["amfi_code", "stock_symbol", "portfolio_date"]
)

# Validate numerical values
df = df[
    (df["weight_pct"] >= 0) &
    (df["weight_pct"] <= 100) &
    (df["market_value_cr"] >= 0) &
    (df["current_price_inr"] > 0)
]

# Remove blank text values
text_columns = ["stock_symbol", "stock_name", "sector"]

for column in text_columns:
    df = df[df[column].str.strip() != ""]

# Sort records
df = df.sort_values(
    ["amfi_code", "portfolio_date", "stock_symbol"]
)

print("Final shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())

print(
    "\nDuplicate holdings:",
    df.duplicated(
        subset=["amfi_code", "stock_symbol", "portfolio_date"]
    ).sum()
)

# Save cleaned dataset
df.to_csv(
    "data/processed/09_portfolio_holdings.csv",
    index=False
)

print("\nSaved: data/processed/09_portfolio_holdings.csv")
