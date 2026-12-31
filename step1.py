import pandas as pd

print("Loading file, please wait...")
sheets = pd.read_excel("online_retail_II.xlsx", sheet_name=None)

for name, data in sheets.items():
    print(name, data.shape)
    print(data.head())
    print(data.isna().sum())
    print(data.InvoiceDate.min(), "to", data.InvoiceDate.max())
