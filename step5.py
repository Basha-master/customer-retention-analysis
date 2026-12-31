import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_csv("clean_sales.csv", parse_dates=["InvoiceDate"], low_memory=False)
k = sales.dropna(subset=["Customer ID"]).copy()
k["month"] = k.InvoiceDate.dt.to_period("M")
k = k[k.month < pd.Period("2011-12", "M")]   # complete months only

# A customer's cohort is their first purchase month
k["cohort"] = k.groupby("Customer ID").month.transform("min")
k["age"] = (k.month - k.cohort).apply(lambda x: x.n)

c = k.groupby(["cohort", "age"])["Customer ID"].nunique().unstack()
ret = 100 * c.div(c[0], axis=0)
ret.round(1).to_csv("cohort_retention.csv")

# Average retention, skipping the first cohort (it includes old customers)
for m in (1, 3, 6, 12):
    seen = [i for i in c.index[1:] if (pd.Period("2011-11", "M") - i).n >= m]
    rate = 100 * c.loc[seen, m].fillna(0).sum() / c.loc[seen, 0].sum()
    print(f"Month {m}: {rate:.1f}%")

# Heatmap
plt.figure(figsize=(10, 8))
plt.imshow(ret.iloc[:, 1:13], cmap="Blues", vmin=0, vmax=50, aspect="auto")
plt.colorbar(label="% returning")
plt.yticks(range(len(ret)), ret.index.astype(str))
plt.xticks(range(12), range(1, 13))
plt.xlabel("Months since first purchase")
plt.ylabel("First purchase month")
plt.tight_layout()
plt.savefig("cohorts.png", dpi=150)
print("Chart saved")
