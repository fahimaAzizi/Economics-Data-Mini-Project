
import pandas as pd

df = pd.read_csv("data/pakistan_economic_cleaned.csv")

print("=" * 55)
print("PAKISTAN ECONOMY: THREE KEY FINDINGS")
print("=" * 55)

indicators = ["GDP_Growth", "Inflation", "Unemployment"]

for indicator in indicators:
    data = df[df["Indicator"] == indicator].sort_values("Year")

    highest = data.loc[data["Value"].idxmax()]
    lowest = data.loc[data["Value"].idxmin()]

    average = data["Value"].mean()

    print(f"\nFINDING: {indicator}")
    print(f"Highest: {highest['Value']:.2f}% in {int(highest['Year'])}")
    print(f"Lowest: {lowest['Value']:.2f}% in {int(lowest['Year'])}")
    print(f"Average: {average:.2f}%")

    first = data.iloc[0]
    last = data.iloc[-1]

    print(
        f"2000–2024: {first['Value']:.2f}% to "
        f"{last['Value']:.2f}%"
    )

print("\nAll three findings calculated successfully!")
