import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("stocks.csv").dropna(subset=["Close"])
data = data.sort_values(["Symbol", "Date"])

result = []
for name, df in data.groupby("Symbol"):
    ret = (df["Close"].iloc[-1] / df["Close"].iloc[0] - 1) * 100
    risk = df["Close"].pct_change().std() * (252 ** 0.5) * 100
    short = name.replace(".NS", "").replace("^NSEI", "NIFTY 50")
    result.append([short, ret, risk])

result = pd.DataFrame(result, columns=["Stock", "Return", "Risk"])
result = result.sort_values("Return")
result.round(2).to_csv("summary.csv", index=False)

plt.style.use("dark_background")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7))
fig.suptitle("Indian Stocks: 3 Year Performance", fontsize=20, fontweight="bold")

# Chart 1: Return
colors = ["#2ecc71" if r >= 0 else "#e74c3c" for r in result["Return"]]
bars = ax1.barh(result["Stock"], result["Return"], color=colors)
ax1.bar_label(bars, fmt="%.1f%%", padding=4)
ax1.axvline(0, color="white", linewidth=1)
ax1.margins(x=0.18)
ax1.set_title("Total Return (Green = Profit, Red = Loss)")

# Chart 2: Risk vs Return
ax2.scatter(result["Risk"], result["Return"], s=180,
            c=colors, edgecolors="white")
for _, row in result.iterrows():
    ax2.annotate(row["Stock"], (row["Risk"], row["Return"]),
                 xytext=(7, 5), textcoords="offset points", fontsize=9)
ax2.axhline(0, color="gray", linestyle="--")
ax2.set_xlabel("Risk %")
ax2.set_ylabel("Return %")
ax2.set_title("Risk vs Return")
ax2.margins(0.15)

plt.tight_layout()
plt.savefig("chart.png", dpi=200)
plt.show()