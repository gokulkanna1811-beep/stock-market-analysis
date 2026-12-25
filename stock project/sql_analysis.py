import sqlite3
import pandas as pd

con = sqlite3.connect("market.db")
pd.read_csv("stocks.csv").dropna(subset=["Close"]).to_sql(
    "prices", con, if_exists="replace", index=False)

query = """
SELECT DISTINCT Symbol,
  substr(Date, 1, 4) AS Year,
  ROUND((LAST_VALUE(Close) OVER w / FIRST_VALUE(Close) OVER w - 1) * 100, 2)
    AS Return_Pct
FROM prices
WINDOW w AS (
  PARTITION BY Symbol, substr(Date, 1, 4)
  ORDER BY Date
  ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
)
ORDER BY Symbol, Year
"""

result = pd.read_sql(query, con)
print(result.to_string(index=False))
result.to_csv("yearly_return.csv", index=False)
con.close()