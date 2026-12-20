import pandas as pd

# Load raw dataset
df = pd.read_csv("data/raw/10_benchmark_indices.csv")

print("Original shape:", df.shape)

# Convert date column
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

# Remove missing critical values
df = df.dropna(
    subset=["date", "index_name", "close_value"]
)

# Remove duplicate date-index records
df = df.drop_duplicates(
    subset=["date", "index_name"]
)

# Validate closing values
df = df[df["close_value"] > 0]

# Remove blank index names
df = df[df["index_name"].str.strip() != ""]

# Sort records
df = df.sort_values(["index_name", "date"])

print("Final shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())

print(
    "\nDuplicate date-index records:",
    df.duplicated(subset=["date", "index_name"]).sum()
)

# Save cleaned dataset
df.to_csv(
    "data/processed/10_benchmark_indices.csv",
    index=False
)

print("\nSaved: data/processed/10_benchmark_indices.csv")