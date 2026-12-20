import pandas as pd

# Load raw NAV dataset
input_file = "data/raw/02_nav_history.csv"
output_file = "data/processed/02_nav_history.csv"

df = pd.read_csv(input_file)

print("Original shape:", df.shape)

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Remove invalid records
df = df.dropna(subset=["amfi_code", "date", "nav"])

# Remove duplicate fund-date records
df = df.drop_duplicates(
    subset=["amfi_code", "date"]
)

# Keep only positive NAV values
df = df[df["nav"] > 0]

# Sort by fund code and date
df = df.sort_values(
    by=["amfi_code", "date"]
)

# Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nNAV CLEANING COMPLETED!")
print("Final shape:", df.shape)
print("Missing values:\n", df.isnull().sum())
print("Saved to:", output_file)