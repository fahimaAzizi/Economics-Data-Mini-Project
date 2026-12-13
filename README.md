# Pakistan Economic Data Analysis (2000–2024)

A Python-based economic data analysis project exploring Pakistan's economic performance through GDP growth, inflation, and unemployment indicators using World Bank data.

## Project Overview

This project collects, processes, analyzes, and visualizes Pakistan's economic data from 2000 to 2024.

The objective is to identify long-term economic patterns, calculate descriptive statistics, and communicate findings through clear data visualizations.

## Key Highlights

- 25 years of economic data (2000–2024)
- 75 observations across three economic indicators
- Automated data collection through the World Bank API
- Data cleaning and validation using Pandas
- Statistical analysis and comparison
- Three visualizations created with Matplotlib
- Written findings and economic interpretation

## Key Findings

| Indicator | Average | Maximum | Minimum |
|---|---:|---:|---:|
| GDP Growth | 3.97% | 7.83% | -1.27% |
| Inflation | 9.51% | 30.77% | 2.53% |
| Unemployment | 2.47% | 6.34% | 0.40% |

### Important Observations

1. GDP growth reached its highest recorded value of 7.83% in 2004.
2. Inflation reached its highest recorded value of 30.77% in 2023.
3. Unemployment reached its highest recorded value of 6.34% in 2021.

These are descriptive findings and do not establish causal relationships.

## Visualizations

### GDP Growth
![Pakistan GDP Growth](charts/gdp_growth.png)

### Inflation
![Pakistan Inflation](charts/inflation.png)

### Unemployment
![Pakistan Unemployment](charts/unemployment.png)

## Technologies Used

- Python
- Pandas
- Matplotlib
- Requests
- World Bank Open Data API
- Git and GitHub

## Project Structure

```text
F8-Economics-Data-Mini-Project/
│
├── data/
│   ├── pakistan_economic_data.csv
│   └── pakistan_economic_cleaned.csv
│
├── src/
│   ├── download_data.py
│   ├── clean_data.py
│   ├── analyze_data.py
│   ├── create_charts.py
│   └── findings.py
│
├── charts/
│   ├── gdp_growth.png
│   ├── inflation.png
│   └── unemployment.png
│
├── reports/
│   ├── economic_report.md
│   └── economic_summary.csv
│
├── notebooks/
│
├── README.md
└── .gitignore
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd F8-Economics-Data-Mini-Project
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install pandas matplotlib requests
```

### 5. Run the project

Execute these commands in order:

```bash
python src/download_data.py
python src/clean_data.py
python src/analyze_data.py
python src/create_charts.py
python src/findings.py
```

## Data Source

World Bank Open Data — Pakistan

https://data.worldbank.org/country/pakistan

Indicators:

- GDP growth: `NY.GDP.MKTP.KD.ZG`
- Inflation: `FP.CPI.TOTL.ZG`
- Unemployment: `SL.UEM.TOTL.ZS`

Note: Unemployment figures are modeled ILO estimates. Data availability and estimates may be revised by the World Bank.

## Limitations

- The project focuses on three economic indicators.
- Descriptive statistics do not explain the causes of economic changes.
- Some observations are modeled estimates.
- The analysis is limited to the selected period and available data.

## Author

Aspiring Software Developer | Python & Data Analysis Learner

## Project Goal

To develop practical skills in data collection, data cleaning, exploratory analysis, statistical interpretation, and visualization using real-world economic data.