import pandas as pd

# Load raw dataset
df = pd.read_csv("data/raw/06_industry_folio_count.csv")

print("Original shape:", df.shape)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"],
    format="%Y-%m",
    errors="coerce"
)

# Remove rows with missing critical values
df = df.dropna()

# Remove duplicate months
df = df.drop_duplicates(subset=["month"])

# Validate folio counts
count_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

for column in count_columns:
    df = df[df[column] >= 0]

# Sort records
df = df.sort_values("month")

print("Final shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate months:", df["month"].duplicated().sum())

# Save cleaned dataset
df.to_csv(
    "data/processed/06_industry_folio_count.csv",
    index=False
)

print("\nSaved: data/processed/06_industry_folio_count.csv")