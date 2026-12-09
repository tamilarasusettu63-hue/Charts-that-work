"""One chart per question type: comparison, trend, part-of-whole, distribution, relationship."""
import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 12, "axes.titleweight": "bold", "axes.titlesize": 15})
BLUE, ORANGE, GREEN = "#2563eb", "#f59e0b", "#10b981"

sales = pd.read_csv("sales.csv")
orders = pd.read_csv("orders.csv")

def save(fig, name):
    fig.tight_layout(); fig.savefig(f"charts/{name}.png", dpi=130); plt.close(fig)

# 1. COMPARISON -> bar chart: which region earns the most?
by_region = sales.groupby("region")["revenue"].sum().sort_values(ascending=False) / 1e6
fig, ax = plt.subplots(figsize=(7, 4.5))
bars = ax.bar(by_region.index, by_region.values, color=BLUE)
ax.bar_label(bars, fmt="%.2f", padding=3)
ax.set_title("South leads in total revenue"); ax.set_ylabel("Revenue (million)")
save(fig, "1_comparison_bar")

# 2. TREND -> line chart: how does revenue change over the year?
monthly = sales.groupby("month")["revenue"].sum() / 1e6
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(monthly.index.str[-2:], monthly.values, marker="o", color=BLUE, lw=2.5)
ax.set_title("Revenue trends upward through 2026"); ax.set_xlabel("Month"); ax.set_ylabel("Revenue (million)")
save(fig, "2_trend_line")

# 3. PART OF WHOLE -> stacked bar: category mix inside each region
mix = sales.pivot_table(index="region", columns="category", values="revenue", aggfunc="sum") / 1e6
fig, ax = plt.subplots(figsize=(7, 4.5))
mix.plot(kind="bar", stacked=True, ax=ax, color=[BLUE, ORANGE, GREEN], rot=0)
ax.set_title("Electronics is about half of every region"); ax.set_xlabel(""); ax.set_ylabel("Revenue (million)")
ax.legend(title="", frameon=False)
save(fig, "3_part_of_whole_stacked_bar")

# 4. DISTRIBUTION -> histogram: what do order values look like?
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.hist(orders["order_value"], bins=20, color=BLUE, edgecolor="white")
med = orders["order_value"].median()
ax.axvline(med, color=ORANGE, lw=2.5, ls="--"); ax.text(med * 1.08, ax.get_ylim()[1] * .85, f"median {med:,.0f}", color="#b45309", bbox=dict(facecolor="white", edgecolor="none", pad=2))
ax.set_title("Most orders are small, a few are large"); ax.set_xlabel("Order value"); ax.set_ylabel("Number of orders")
save(fig, "4_distribution_histogram")

# 5. RELATIONSHIP -> scatter: does more ad spend mean more revenue?
x, y = sales["ad_spend"], sales["revenue"] / 1000
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.scatter(x, y, color=BLUE, alpha=.6)
m, b = np.polyfit(x, y, 1); xs = np.linspace(x.min(), x.max(), 50)
ax.plot(xs, m * xs + b, color=ORANGE, lw=2.5)
ax.set_title(f"Ad spend and revenue move together (r = {np.corrcoef(x, y)[0,1]:.2f})")
ax.set_xlabel("Ad spend"); ax.set_ylabel("Revenue (thousand)")
save(fig, "5_relationship_scatter")
print("Saved 5 charts to charts/")
