import pandas as pd

print("Loading file, please wait...")
sheets = pd.read_excel("online_retail_II.xlsx", sheet_name=None)
a, b = sheets.values()

# 1. Remove the overlap between the sheets
a = a[a.InvoiceDate < b.InvoiceDate.min()]
df = pd.concat([a, b], ignore_index=True)
print("After removing overlap:", len(df))

# 2. Remove exact duplicate rows
df = df.drop_duplicates()
print("After removing duplicates:", len(df))

# 3. Keep real product sales only
cancelled = df.Invoice.astype(str).str.startswith("C")
product = df.StockCode.astype(str).str.match(r"^\d{5}")
sales = df[~cancelled & product & (df.Quantity > 0) & (df.Price > 0)].copy()

# 4. Add revenue and save
sales["revenue"] = sales.Quantity * sales.Price
sales.to_csv("clean_sales.csv", index=False)
print("Clean rows:", len(sales))
print("Revenue:", round(sales.revenue.sum()))
# 5. Remove sales that a later cancellation fully reverses
key = ["Customer ID", "StockCode", "qty", "Price"]

x = sales.reset_index().assign(qty=sales.Quantity.values)
y = df[cancelled & product & df["Customer ID"].notna()].copy()
y["qty"] = -y.Quantity

# Number repeated rows, so one cancellation removes only one sale
x["n"] = x.groupby(key, dropna=False).cumcount()
y = y.sort_values("InvoiceDate")
y["n"] = y.groupby(key).cumcount()

m = x.merge(y[key + ["n", "InvoiceDate"]], on=key + ["n"], suffixes=("", "_c"))
reversed_rows = m[m.InvoiceDate_c >= m.InvoiceDate]["index"]
sales = sales.drop(reversed_rows)

sales.to_csv("clean_sales.csv", index=False)
print("Reversed sales removed:", len(reversed_rows))
print("Final rows:", len(sales))
print("Final revenue:", round(sales.revenue.sum()))
