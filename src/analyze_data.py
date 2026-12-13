
import pandas as pd
from pathlib import Path

df = pd.read_csv("data/pakistan_economic_cleaned.csv")

print("=" * 55)
print("       PAKISTAN ECONOMIC DATA ANALYSIS")
print("=" * 55)

print("\n1. DATASET OVERVIEW")
print("Total records:", len(df))
print("Years covered:", df["Year"].min(), "-", df["Year"].max())
print("Economic indicators:", df["Indicator"].nunique())

print("\n2. ECONOMIC STATISTICS")

for indicator in df["Indicator"].unique():
    data = df[df["Indicator"] == indicator]["Value"]

    print("\nIndicator:", indicator)
    print("Average:", round(data.mean(), 2))
    print("Maximum:", round(data.max(), 2))
    print("Minimum:", round(data.min(), 2))
    print("Median:", round(data.median(), 2))
    print("Standard deviation:", round(data.std(), 2))

print("\n3. HIGHEST AND LOWEST YEARS")

for indicator in df["Indicator"].unique():
    indicator_data = df[df["Indicator"] == indicator]

    highest = indicator_data.loc[indicator_data["Value"].idxmax()]
    lowest = indicator_data.loc[indicator_data["Value"].idxmin()]

    print(f"\n{indicator}")
    print("Highest:", int(highest["Year"]), "-", round(highest["Value"], 2))
    print("Lowest:", int(lowest["Year"]), "-", round(lowest["Value"], 2))

Path("reports").mkdir(exist_ok=True)

summary = df.groupby("Indicator")["Value"].agg(
    ["mean", "median", "min", "max", "std"]
).round(2)

summary.to_csv("reports/economic_summary.csv")

print("\nAnalysis completed!")
print("Summary saved to reports/economic_summary.csv")
