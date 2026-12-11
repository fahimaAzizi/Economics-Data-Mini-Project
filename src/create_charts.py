
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned economic data
df = pd.read_csv("data/pakistan_economic_cleaned.csv")

# Create charts folder
Path("charts").mkdir(exist_ok=True)

# Select GDP growth data
gdp = df[df["Indicator"] == "GDP_Growth"].sort_values("Year")

# Create GDP growth chart
plt.figure(figsize=(11, 6))

plt.plot(
    gdp["Year"],
    gdp["Value"],
    marker="o",
    linewidth=2,
    label="GDP Growth"
)

plt.title("Pakistan GDP Growth (2000–2024)")
plt.xlabel("Year")
plt.ylabel("GDP Growth (%)")
plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()
plt.savefig("charts/gdp_growth.png", dpi=300)
plt.show()

print("GDP growth chart saved successfully!")
