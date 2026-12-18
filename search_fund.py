

import requests

url = "https://api.mfapi.in/mf/search"
params = {"q": "Kotak Large Cap"}

try:
    response = requests.get(url, params=params, timeout=30)

    print("HTTP Status:", response.status_code)
    print("Response:", response.text[:2000])

    response.raise_for_status()
    funds = response.json()

    print("\nMatching schemes:")

    for fund in funds:
        print(fund["schemeCode"], "-", fund["schemeName"])

except Exception as error:
    print("Error:", error)
