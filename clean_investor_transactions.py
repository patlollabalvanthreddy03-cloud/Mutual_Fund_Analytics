
import pandas as pd

input_file = "data/raw/08_investor_transactions.csv"
output_file = "data/processed/08_investor_transactions.csv"

# Load raw data
df = pd.read_csv(input_file)

print("Original shape:", df.shape)

# Convert transaction date
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)

# Convert numeric fields
df["amount_inr"] = pd.to_numeric(
    df["amount_inr"], errors="coerce"
)

df["annual_income_lakh"] = pd.to_numeric(
    df["annual_income_lakh"], errors="coerce"
)

# Standardize transaction types
df["transaction_type"] = (
    df["transaction_type"].astype("string").str.strip().str.lower()
)

transaction_mapping = {
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "redemption": "Redemption"
}

df["transaction_type"] = df["transaction_type"].map(
    transaction_mapping
)

# Standardize KYC status
df["kyc_status"] = (
    df["kyc_status"].astype("string").str.strip().str.lower()
)

kyc_mapping = {
    "verified": "Verified",
    "pending": "Pending"
}

df["kyc_status"] = df["kyc_status"].map(kyc_mapping)

# Validation summary before removing invalid records
print("\nVALIDATION SUMMARY")
print("Invalid dates:", df["transaction_date"].isna().sum())
print("Invalid transaction types:", df["transaction_type"].isna().sum())
print("Invalid KYC statuses:", df["kyc_status"].isna().sum())
print("Invalid amounts:", (df["amount_inr"].isna() | (df["amount_inr"] <= 0)).sum())
print("Invalid annual income:", (df["annual_income_lakh"].isna() | (df["annual_income_lakh"] < 0)).sum())

# Remove records with missing critical fields
df = df.dropna(
    subset=[
        "investor_id",
        "transaction_date",
        "amfi_code",
        "amount_inr",
        "transaction_type",
        "kyc_status"
    ]
)

# Remove exact duplicate rows
df = df.drop_duplicates()

# Keep valid transaction amounts
df = df[df["amount_inr"] > 0]

# Keep valid annual income
df = df[df["annual_income_lakh"] >= 0]

# Sort transactions by date
df = df.sort_values(by="transaction_date")

# Save cleaned data
df.to_csv(output_file, index=False)

print("\nINVESTOR TRANSACTIONS CLEANING COMPLETED!")
print("Final shape:", df.shape)
print("Transaction types:\n", df["transaction_type"].value_counts())
print("KYC statuses:\n", df["kyc_status"].value_counts())
print("Missing values:\n", df.isnull().sum())
print("Saved to:", output_file)
