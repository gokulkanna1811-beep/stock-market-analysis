import pandas as pd

r = pd.read_csv("summary.csv")
nifty = r[r["Stock"] == "NIFTY 50"].iloc[0]
s = r[r["Stock"] != "NIFTY 50"]

best = s.loc[s["Return"].idxmax()]
worst = s.loc[s["Return"].idxmin()]
risky = s.loc[s["Risk"].idxmax()]
safe = s.loc[s["Risk"].idxmin()]
beat = s[s["Return"] > nifty["Return"]]["Stock"].tolist()

print(f"1. Best return: {best['Stock']} ({best['Return']}%)")
print(f"2. Lowest return: {worst['Stock']} ({worst['Return']}%)")
print(f"3. Highest risk: {risky['Stock']} ({risky['Risk']}%)")
print(f"4. Lowest risk: {safe['Stock']} ({safe['Risk']}%)")
print(f"5. NIFTY 50 return: {nifty['Return']}%")
print(f"6. Beat NIFTY 50: {', '.join(beat) if beat else 'None'}")