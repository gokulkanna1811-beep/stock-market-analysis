import yfinance as yf
import pandas as pd

stocks = ["^NSEI", "RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS",
          "ICICIBANK.NS", "HINDUNILVR.NS", "ITC.NS", "SUNPHARMA.NS",
          "MARUTI.NS", "BHARTIARTL.NS"]

all_data = []
for name in stocks:
    df = yf.Ticker(name).history(period="3y").reset_index()
    df["Symbol"] = name
    all_data.append(df[["Date", "Symbol", "Close", "Volume"]])

data = pd.concat(all_data)
data.to_csv("stocks.csv", index=False)
print(data.groupby("Symbol").size())
print("DONE!")