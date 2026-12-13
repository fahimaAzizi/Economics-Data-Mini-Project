
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned economic data
df = pd.read_csv("data/pakistan_economic_cleaned.csv")

# Create charts folder
Path("charts").mkdir(exist_ok=True)

indicators = {
    "GDP_Growth": (
        "Pakistan GDP Growth (2000–2024)",
        "gdp_growth.png"
    ),
    "Inflation": (
        "Pakistan Inflation (2000–2024)",
        "inflation.png"
    ),
    "Unemployment": (
        "Pakistan Unemployment (2000–2024)",
        "unemployment.png"
    )
}

for indicator, (title, filename) in indicators.items():
    data = df[df["Indicator"] == indicator].sort_values("Year")

    plt.figure(figsize=(11, 6))
    plt.plot(data["Year"], data["Value"], marker="o", linewidth=2)

    plt.title(title)
    plt.xlabel("Year")
    plt.ylabel("Rate (%)")
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    output_path = Path("charts") / filename
    plt.savefig(output_path, dpi=300)
    plt.close()

    print(f"Saved: {output_path}")

print("\nAll three economic charts created successfully!")
