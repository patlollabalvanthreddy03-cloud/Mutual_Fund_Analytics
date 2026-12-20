import pandas as pd

# Load raw dataset
df = pd.read_csv("data/raw/04_monthly_sip_inflows.csv")

print("Original shape:", df.shape)

# Convert month to datetime
df["month"] = pd.to_datetime(df["month"], format="%Y-%m", errors="coerce")

# Remove rows with missing critical values
df = df.dropna(subset=[
    "month",
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore"
])

# Remove duplicate months
df = df.drop_duplicates(subset=["month"])

# Validate numerical values
df = df[
    (df["sip_inflow_crore"] >= 0) &
    (df["active_sip_accounts_crore"] >= 0) &
    (df["new_sip_accounts_lakh"] >= 0) &
    (df["sip_aum_lakh_crore"] >= 0)
]

# Sort by month
df = df.sort_values("month")

print("Final shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())

# Save cleaned dataset
df.to_csv(
    "data/processed/04_monthly_sip_inflows.csv",
    index=False
)

print("\nSaved: data/processed/04_monthly_sip_inflows.csv")