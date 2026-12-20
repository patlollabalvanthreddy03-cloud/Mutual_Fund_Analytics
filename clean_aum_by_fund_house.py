import pandas as pd

# Load raw dataset
df = pd.read_csv("data/raw/03_aum_by_fund_house.csv")

print("Original shape:", df.shape)

# Convert date column
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Remove rows with missing critical values
df = df.dropna(subset=["date", "fund_house", "aum_crore", "num_schemes"])

# Remove duplicate records
df = df.drop_duplicates()

# Remove duplicate fund house records for the same date
df = df.drop_duplicates(subset=["date", "fund_house"])

# Validate numerical values
df = df[
    (df["aum_lakh_crore"] >= 0) &
    (df["aum_crore"] >= 0) &
    (df["num_schemes"] >= 0)
]

# Sort records
df = df.sort_values(["date", "fund_house"])

print("Final shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())

# Save cleaned dataset
df.to_csv("data/processed/03_aum_by_fund_house.csv", index=False)

print("\nSaved: data/processed/03_aum_by_fund_house.csv")