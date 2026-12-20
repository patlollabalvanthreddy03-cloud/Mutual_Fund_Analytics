import pandas as pd

# Load raw dataset
df = pd.read_csv("data/raw/05_category_inflows.csv")

print("Original shape:", df.shape)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"],
    format="%Y-%m",
    errors="coerce"
)

# Remove rows with missing critical values
df = df.dropna(
    subset=["month", "category", "net_inflow_crore"]
)

# Remove duplicate month-category records
df = df.drop_duplicates(
    subset=["month", "category"]
)

# Remove blank category names
df = df[df["category"].str.strip() != ""]

# Sort records
df = df.sort_values(["month", "category"])

print("Final shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate month-category records:",
      df.duplicated(subset=["month", "category"]).sum())

# Save cleaned dataset
df.to_csv(
    "data/processed/05_category_inflows.csv",
    index=False
)

print("\nSaved: data/processed/05_category_inflows.csv")