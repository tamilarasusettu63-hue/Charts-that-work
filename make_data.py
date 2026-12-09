"""Creates small sample datasets (fixed seed so results are repeatable)."""
import numpy as np, pandas as pd
rng = np.random.default_rng(7)

# Monthly sales by region and category
months = pd.period_range("2026-01", "2026-12", freq="M").astype(str)
rows = []
for m_i, m in enumerate(months):
    for region, base in [("North", 90), ("South", 120), ("East", 70), ("West", 100)]:
        for cat, share in [("Electronics", .5), ("Clothing", .3), ("Home", .2)]:
            rev = base * share * (1 + 0.04 * m_i) * rng.normal(1, 0.06) * 1000
            rows.append((m, region, cat, round(rev), round(base * (0.8 + 0.3 * rng.random()) * 10 * share) ))
sales = pd.DataFrame(rows, columns=["month", "region", "category", "revenue", "ad_spend"])
sales.to_csv("sales.csv", index=False)

# Individual order values (right-skewed, like real orders)
orders = pd.DataFrame({"order_value": np.round(rng.lognormal(6.2, 0.55, 300), 2)})
orders.to_csv("orders.csv", index=False)
