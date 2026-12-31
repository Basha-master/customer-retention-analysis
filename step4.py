import pandas as pd

sales = pd.read_csv("clean_sales.csv", parse_dates=["InvoiceDate"], low_memory=False)
known = sales.dropna(subset=["Customer ID"])
now = sales.InvoiceDate.max() + pd.Timedelta(days=1)

r = known.groupby("Customer ID").agg(
    last=("InvoiceDate", "max"),
    frequency=("Invoice", "nunique"),
    monetary=("revenue", "sum"))
r["recency"] = (now - r["last"]).dt.days

# Score 1 to 4, where 4 is best
def score(col, labels):
    return pd.qcut(col.rank(method="first"), 4, labels=labels).astype(int)

r["R"] = score(r.recency, [4, 3, 2, 1])
r["F"] = score(r.frequency, [1, 2, 3, 4])
r["M"] = score(r.monetary, [1, 2, 3, 4])

def segment(x):
    if x.R >= 3 and x.F >= 3 and x.M >= 3:
        return "Champions"
    if x.R <= 2 and x.F >= 3:
        return "At Risk"
    if x.R >= 3:
        return "Recent / Developing"
    return "Low Engagement"

r["segment"] = r.apply(segment, axis=1)
r.to_csv("customer_segments.csv")

g = r.groupby("segment").agg(customers=("monetary", "size"), revenue=("monetary", "sum"))
g["customer_pct"] = 100 * g.customers / g.customers.sum()
g["revenue_pct"] = 100 * g.revenue / g.revenue.sum()
print("Total customers:", len(r))
print(g.round(1).to_string())
