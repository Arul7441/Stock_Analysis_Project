import pandas as pd

# Load CSV
df = pd.read_csv("data/csv_data/stock_data.csv")

print("Original rows:", len(df))

# Remove missing values
df.dropna(inplace=True)

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Ensure numeric columns
numeric_cols = ["open", "high", "low", "close", "volume"]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove rows that failed conversion
df.dropna(inplace=True)

# Sort by symbol and date
df = df.sort_values(["symbol", "date"])

# Save cleaned data
df.to_csv("data/csv_data/clean_stock_data.csv", index=False)

print("Rows after cleaning:", len(df))
print("Cleaning completed successfully!")