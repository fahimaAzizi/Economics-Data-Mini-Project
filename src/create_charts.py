
import pandas as pd
from pathlib import Path

# File locations
input_file = Path("data/pakistan_economic_data.csv")
output_file = Path("data/pakistan_economic_cleaned.csv")

print("Loading original economic data...")

# Read original dataset
df = pd.read_csv(input_file)

print("Original records:", len(df))

# Remove duplicates
df = df.drop_duplicates()

# Convert columns to correct data types
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

# Remove invalid records
df = df.dropna(subset=["Year", "Indicator", "Value"])

# Convert year to integer
df["Year"] = df["Year"].astype(int)

# Sort dataset
df = df.sort_values(["Year", "Indicator"])

# Create output folder
output_file.parent.mkdir(parents=True, exist_ok=True)

# Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nCleaning completed successfully!")
print("Total cleaned records:", len(df))
print("File created:", output_file.resolve())

print("\nFirst five cleaned records:")
print(df.head())
