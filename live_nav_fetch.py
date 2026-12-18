
import requests
import pandas as pd
from pathlib import Path

schemes = {
    119598: "SBI_Bluechip",
    120586: "ICICI_Bluechip",
    118632: "Nippon_Large_Cap",
    120465: "Axis_Bluechip",
    120152: "Kotak_Bluechip"
}

output_folder = Path("data/raw")
output_folder.mkdir(parents=True, exist_ok=True)

for code, fund_name in schemes.items():

    print(f"\nFetching {fund_name}...")

    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        actual_name = result["meta"]["scheme_name"]
        nav_df = pd.DataFrame(result["data"])

        if nav_df.empty:
            print("No NAV data available.")
            continue

        file_path = output_folder / f"{fund_name}_nav.csv"
        nav_df.to_csv(file_path, index=False)

        print("Scheme Code:", code)
        print("Actual Fund:", actual_name)
        print("NAV Shape:", nav_df.shape)
        print(nav_df.head())
        print("Saved:", file_path)

    except Exception as error:
        print(f"Error fetching {code}: {error}")

print("\nNAV ingestion process completed!")
