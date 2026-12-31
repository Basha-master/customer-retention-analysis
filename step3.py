import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_csv("clean_sales.csv", parse_dates=["InvoiceDate"], low_memory=False)

# 1. Monthly revenue
monthly = sales.groupby(sales.InvoiceDate.dt.to_period("M")).revenue.sum()
print(monthly.round())

# 2. Top countries, as % of revenue
country = sales.groupby("Country").revenue.sum().sort_values(ascending=False)
print((100 * country / country.sum()).head(5).round(1))

# 3. Top products
top = sales.groupby("Description").revenue.sum().nlargest(5)
print(top.round())

# 4. Chart, leaving out incomplete December 2011
monthly[:-1].plot(figsize=(10, 4), marker="o", title="Monthly revenue (GBP)")
plt.tight_layout()
plt.savefig("monthly_revenue.png", dpi=150)
print("Chart saved")
