import pandas as pd

# -----------------------------
# LOAD DATA
# -----------------------------

df = pd.read_csv("data/csv_data/clean_stock_data.csv")

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values(["symbol", "date"])

print("Dataset Loaded")
print("Total Rows:", len(df))


# -----------------------------
# DAILY RETURN
# -----------------------------

df["daily_return"] = df.groupby("symbol")["close"].pct_change()

print("\nDaily return calculated")


# -----------------------------
# VOLATILITY ANALYSIS
# -----------------------------

volatility = df.groupby("symbol")["daily_return"].std()

top_volatile = volatility.sort_values(ascending=False).head(10)

print("\nTop 10 Most Volatile Stocks")
print(top_volatile)


# -----------------------------
# YEARLY RETURN
# -----------------------------

year_return = df.groupby("symbol")["close"].agg(["first", "last"])

year_return["return"] = (year_return["last"] - year_return["first"]) / year_return["first"]


# -----------------------------
# TOP GREEN STOCKS
# -----------------------------

top_green = year_return.sort_values("return", ascending=False).head(10)

print("\nTop 10 Green Stocks")
print(top_green)


# -----------------------------
# TOP RED STOCKS
# -----------------------------

top_red = year_return.sort_values("return").head(10)

print("\nTop 10 Red Stocks")
print(top_red)


# -----------------------------
# CUMULATIVE RETURN
# -----------------------------

df["cumulative_return"] = (1 + df["daily_return"]).groupby(df["symbol"]).cumprod()

top5 = year_return.sort_values("return", ascending=False).head(5).index

print("\nTop 5 Stocks for Cumulative Return:")
print(top5)


# -----------------------------
# CORRELATION MATRIX
# -----------------------------

pivot_table = df.pivot(index="date", columns="symbol", values="close")

correlation_matrix = pivot_table.corr()

print("\nCorrelation Matrix (First 5 rows)")
print(correlation_matrix.head())


# -----------------------------
# MONTHLY PERFORMANCE
# -----------------------------

df["month"] = df["date"].dt.to_period("M")

monthly = df.groupby(["month", "symbol"])["close"].agg(["first", "last"])

monthly["return"] = (monthly["last"] - monthly["first"]) / monthly["first"]

top_monthly = monthly.sort_values("return", ascending=False).head(10)

print("\nTop Monthly Gainers")
print(top_monthly)