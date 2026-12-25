# Indian Stock Market: Return and Risk Analysis

## Problem
Which NSE stocks gave better returns than NIFTY 50 over 3 years, and at what risk?

## Tools
Python, Pandas,SQL (SQLite) yfinance, Matplotlib

## Steps
1. Collected 3 years of data for 10 stocks and NIFTY 50
2. Removed missing values
3. Calculated total return and annual volatility
4. Visualised return vs risk

## Key Findings
- Only 4 of 10 stocks beat NIFTY 50 (17.9%): Maruti, ICICI Bank, Sun Pharma, Bharti Airtel
- TCS had the lowest return (-28.27%)
- Infosys had the highest risk (27.34%)
- ITC had the lowest risk (19.69%)
## Yearly Insights (SQL)
- ICICI Bank gave a positive return in 2024, 2025 and 2026
- Infosys fell 30.52% in 2026
- NIFTY 50 fell 3.31% in 2026
- Note: 2023 covers only the last few days of December, and 2026 is up to December
## Limitation
Stock prices are dividend-adjusted, but NIFTY 50 is a price index, so the comparison slightly favours stocks.

![Chart](chart.png)
