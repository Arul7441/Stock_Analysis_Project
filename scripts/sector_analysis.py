import pandas as pd

# Load stock dataset
stocks = pd.read_csv("data/csv_data/clean_stock_data.csv")

# Load sector dataset
sectors = pd.read_csv("data/Sector_data.csv")

# Extract ticker after colon
sectors["symbol"] = sectors["Symbol"].str.split(":").str[-1].str.strip()

# Convert to uppercase to match stock dataset
stocks["symbol"] = stocks["symbol"].str.upper()
sectors["symbol"] = sectors["symbol"].str.upper()

# Keep only needed columns
sectors = sectors[["symbol", "sector"]]

# Merge datasets
df = pd.merge(stocks, sectors, on="symbol", how="inner")

print("Merged rows:", len(df))

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values(["symbol", "date"])

# Calculate yearly returns
returns = df.groupby("symbol")["close"].agg(["first","last"])

returns["return"] = (returns["last"] - returns["first"]) / returns["first"]

# Add sector info
returns = returns.merge(sectors, on="symbol")

# Sector performance
sector_perf = returns.groupby("sector")["return"].mean()

print("\nSector Performance:")
print(sector_perf.sort_values(ascending=False))