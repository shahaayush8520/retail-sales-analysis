"""Creates a practice sales dataset. The data is synthetic (made up)."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 2000
products = {"Laptop": ("Electronics", 45000), "Headphones": ("Electronics", 1500),
            "Office Chair": ("Furniture", 6000), "Desk": ("Furniture", 8500),
            "Notebook": ("Stationery", 80), "Pen Set": ("Stationery", 150)}
names = rng.choice(list(products), n, p=[.08, .22, .12, .08, .30, .20])
df = pd.DataFrame({
    "order_id": np.arange(1001, 1001 + n),
    "order_date": pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), "D"),
    "region": rng.choice(["North", "South", "East", "West"], n),
    "product": names,
    "category": [products[p][0] for p in names],
    "quantity": rng.integers(1, 6, n),
    "unit_price": [products[p][1] for p in names],
    "discount": rng.choice([0, 0.05, 0.10, 0.20], n, p=[.5, .2, .2, .1]),
})
# add some mess to clean
df.loc[rng.choice(n, 40, replace=False), "region"] = None
df = pd.concat([df, df.sample(25, random_state=1)])
df.to_csv("sales_raw.csv", index=False)
