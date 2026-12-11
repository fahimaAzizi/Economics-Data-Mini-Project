import pandas as pd
from pathlib import Path

input_file = Path("data/pakistan_economic_data.csv")
output_file = Path("data/pakistan_economic_cleaned.csv")

print("Loading original economic data...")

df = pd.read_csv(input_file)

print("Original records:", len(df))

df = df.drop_duplicates()

df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

df = df.dropna(subset=["Year", "Indicator", "Value"])
df["Year"] = df["Year"].astype(int)

df = df.sort_values(["Year", "Indicator"])

output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("\nCleaning completed successfully!")
print("Total cleaned records:", len(df))
print("File created:", output_file.resolve())

print("\nFirst five cleaned records:")
print(df.head())