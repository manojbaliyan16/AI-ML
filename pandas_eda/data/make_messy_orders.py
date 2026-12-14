"""Generate a synthetic messy orders dataset for the Phase 1 diagnostic.

Run from the repo root: .venv/bin/python pandas_eda/data/make_messy_orders.py
Output: pandas_eda/data/messy_orders.csv (not tracked by git).
The dataset is seeded, so every run gives the same file.
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 6000

cities = ["Delhi", "Mumbai", "Bengaluru", "Pune", "Kolkata", "Jaipur"]
categories = ["Electronics", "Fashion", "Home", "Grocery", "Beauty"]
channels = ["App", "Web", "Store"]

dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")
category = rng.choice(categories, n, p=[0.2, 0.3, 0.2, 0.2, 0.1])
channel = rng.choice(channels, n, p=[0.5, 0.35, 0.15])
city = rng.choice(cities, n, p=[0.25, 0.25, 0.2, 0.1, 0.1, 0.1])

base_price = {"Electronics": 9000, "Fashion": 1500, "Home": 2500, "Grocery": 400, "Beauty": 700}
price = np.array([base_price[c] for c in category]) * rng.lognormal(0, 0.35, n)
qty = rng.integers(1, 5, n)

# Planted pattern: Store has a higher discount rate, but only on Electronics.
discount_pct = rng.choice([0, 5, 10, 15, 20], n, p=[0.4, 0.2, 0.2, 0.1, 0.1]).astype(float)
discount_pct[(channel == "Store") & (category == "Electronics")] += 15

# Planted pattern: Q4 festive spike, and ratings drop with high delivery days.
festive = (dates.month >= 10).astype(int)
qty = np.where((festive == 1) & (rng.random(n) < 0.3), qty + 1, qty)
delivery_days = np.clip(rng.normal(4, 1.5, n) + (city == "Jaipur") * 2, 1, 15).round()
rating = np.clip(5 - 0.35 * (delivery_days - 3) + rng.normal(0, 0.8, n), 1, 5).round()

df = pd.DataFrame(
    {
        "order_id": np.arange(10001, 10001 + n),
        "customer_id": rng.integers(1, 1800, n),
        "order_date": dates,
        "city": city,
        "category": category,
        "channel": channel,
        "unit_price": price.round(2),
        "quantity": qty,
        "discount_pct": discount_pct,
        "delivery_days": delivery_days,
        "rating": rating,
    }
)

# ---- Inject mess ----
# 1. Mixed date formats
fmt = rng.choice(["%Y-%m-%d", "%d/%m/%Y", "%b %d, %Y"], n, p=[0.6, 0.25, 0.15])
df["order_date"] = [d.strftime(f) for d, f in zip(df["order_date"], fmt)]
# 2. Inconsistent text: case, whitespace, aliases
df["city"] = df["city"].astype(object)
idx = rng.choice(n, 400, replace=False)
df.loc[idx[:150], "city"] = df.loc[idx[:150], "city"].str.upper()
df.loc[idx[150:300], "city"] = " " + df.loc[idx[150:300], "city"] + " "
df.loc[df["city"] == "Bengaluru", "city"] = rng.choice(["Bengaluru", "Bangalore", "bengaluru"], (df["city"] == "Bengaluru").sum(), p=[0.8, 0.15, 0.05])
# 3. Price as string with currency symbol and commas
df["unit_price"] = df["unit_price"].astype(object)
pidx = rng.choice(n, 500, replace=False)
df.loc[pidx, "unit_price"] = ["Rs. {:,.2f}".format(float(p)) for p in df.loc[pidx, "unit_price"]]
# 4. Missing values (different columns, different rates)
df.loc[rng.choice(n, 300, replace=False), "rating"] = np.nan
df.loc[rng.choice(n, 180, replace=False), "delivery_days"] = np.nan
df.loc[rng.choice(n, 90, replace=False), "city"] = np.nan
df.loc[rng.choice(n, 60, replace=False), "channel"] = "unknown"
# 5. Impossible values and outliers
df.loc[rng.choice(n, 25, replace=False), "quantity"] = -1
df.loc[rng.choice(n, 10, replace=False), "quantity"] = 500
df.loc[rng.choice(n, 15, replace=False), "rating"] = 9
df.loc[rng.choice(n, 20, replace=False), "discount_pct"] = 100
# 6. Exact duplicate rows and duplicated order_ids with different content
dup = df.sample(120, random_state=1)
df = pd.concat([df, dup], ignore_index=True)
df = df.sample(frac=1, random_state=7).reset_index(drop=True)

out = Path(__file__).resolve().parent / "messy_orders.csv"
df.to_csv(out, index=False)
print(f"wrote {out} with shape {df.shape}")
