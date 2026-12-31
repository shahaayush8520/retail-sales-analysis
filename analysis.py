import sqlite3
import matplotlib.pyplot as plt
import pandas as pd

# 1. Load and clean
df = pd.read_csv("sales_raw.csv", parse_dates=["order_date"])
df = df.drop_duplicates()
df["region"] = df["region"].fillna("Unknown")
df["revenue"] = df["quantity"] * df["unit_price"] * (1 - df["discount"])
df["month"] = df["order_date"].dt.strftime("%Y-%m")

# 2. Ask questions with SQL
db = sqlite3.connect(":memory:")
df.to_sql("sales", db, index=False)
queries = {
    "Revenue by category": "SELECT category, ROUND(SUM(revenue)) AS revenue FROM sales GROUP BY category ORDER BY revenue DESC",
    "Revenue by region": "SELECT region, ROUND(SUM(revenue)) AS revenue FROM sales GROUP BY region ORDER BY revenue DESC",
    "Top 3 products": "SELECT product, ROUND(SUM(revenue)) AS revenue FROM sales GROUP BY product ORDER BY revenue DESC LIMIT 3",
}
for title, sql in queries.items():
    print(f"\n{title}\n{pd.read_sql(sql, db).to_string(index=False)}")

# 3. Chart monthly revenue
df.groupby("month")["revenue"].sum().plot(kind="bar", title="Monthly revenue (INR)")
plt.tight_layout()
plt.savefig("monthly_revenue.png")
