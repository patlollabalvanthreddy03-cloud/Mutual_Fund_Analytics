
import requests
import pandas as pd

url = "https://api.mfapi.in/mf/119018"

response = requests.get(url, timeout=30)
response.raise_for_status()

result = response.json()

nav_df = pd.DataFrame(result["data"])

nav_df.to_csv(
    "data/raw/hdfc_large_cap_direct_nav.csv",
    index=False
)

print("Fund:", result["meta"]["scheme_name"])
print("NAV data shape:", nav_df.shape)
print(nav_df.head())
print("NAV CSV saved successfully!")

