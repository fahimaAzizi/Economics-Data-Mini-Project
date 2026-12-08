
import requests
import pandas as pd
from pathlib import Path

COUNTRY = "PAK"

INDICATORS = {
    "NY.GDP.MKTP.KD.ZG": "GDP_Growth",
    "FP.CPI.TOTL.ZG": "Inflation",
    "SL.UEM.TOTL.ZS": "Unemployment"
}

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

all_data = []

for code, name in INDICATORS.items():

    url = (
        f"https://api.worldbank.org/v2/country/{COUNTRY}/indicator/"
        f"{code}?date=2000:2024&format=json&per_page=100"
    )

    print(f"Downloading {name}...")

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    result = response.json()

    if len(result) < 2 or not result[1]:
        print(f"No data found for {name}")
        continue

    for item in result[1]:
        all_data.append({
            "Year": int(item["date"]),
            "Indicator": name,
            "Value": item["value"]
        })

df = pd.DataFrame(all_data)

df = df.dropna(subset=["Value"])
df = df.sort_values(["Year", "Indicator"])

output = DATA_DIR / "pakistan_economic_data.csv"

df.to_csv(output, index=False)

print("\nDownload completed!")
print("Total records:", len(df))
print("Saved to:", output)
print("\nFirst five rows:")
print(df.head())
