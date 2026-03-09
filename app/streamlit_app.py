import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Nifty 50 Dashboard", layout="wide")

st.title("📈 Nifty 50 Stock Performance Dashboard")

# Load data
df = pd.read_csv("data/csv_data/clean_stock_data.csv")
sector_data = pd.read_csv("data/Sector_data.csv")

df["date"] = pd.to_datetime(df["date"])

# Extract symbol from sector dataset
sector_data["symbol"] = sector_data["Symbol"].str.split(":").str[-1].str.strip()

# Merge sector info
merged = pd.merge(df, sector_data[["symbol","sector"]], on="symbol", how="left")

# Sidebar filter
st.sidebar.header("Filters")

symbols = sorted(merged["symbol"].unique())

selected_stock = st.sidebar.selectbox("Select Stock", symbols)

# Filter stock
stock_df = merged[merged["symbol"] == selected_stock]

# Market Summary
st.subheader("Market Summary")

col1, col2 = st.columns(2)

col1.metric("Total Stocks", merged["symbol"].nunique())
col2.metric("Total Records", len(merged))

# Stock Price Chart
st.subheader(f"{selected_stock} Price Trend")

fig1, ax1 = plt.subplots()

ax1.plot(stock_df["date"], stock_df["close"])

ax1.set_xlabel("Date")
ax1.set_ylabel("Close Price")

st.pyplot(fig1)

# Daily return
merged = merged.sort_values(["symbol","date"])

merged["daily_return"] = merged.groupby("symbol")["close"].pct_change()

# Volatility
volatility = merged.groupby("symbol")["daily_return"].std().sort_values(ascending=False).head(10)

st.subheader("Top 10 Most Volatile Stocks")

fig2, ax2 = plt.subplots()

volatility.plot(kind="bar", ax=ax2)

st.pyplot(fig2)

# Green / Red Stocks
year_return = merged.groupby("symbol")["close"].agg(["first","last"])
year_return["return"] = (year_return["last"] - year_return["first"]) / year_return["first"]

top_green = year_return.sort_values("return", ascending=False).head(10)
top_red = year_return.sort_values("return").head(10)

col3, col4 = st.columns(2)

col3.subheader("Top Green Stocks")
col3.dataframe(top_green)

col4.subheader("Top Red Stocks")
col4.dataframe(top_red)

# Sector performance
returns = merged.groupby("symbol")["close"].agg(["first","last"])
returns["return"] = (returns["last"] - returns["first"]) / returns["first"]

returns = returns.merge(sector_data[["symbol","sector"]], on="symbol")

sector_perf = returns.groupby("sector")["return"].mean().sort_values(ascending=False)

st.subheader("Sector Performance")

fig3, ax3 = plt.subplots()

sector_perf.plot(kind="bar", ax=ax3)

st.pyplot(fig3)

# Correlation heatmap
st.subheader("Stock Correlation Heatmap")

pivot = merged.pivot(index="date", columns="symbol", values="close")

corr = pivot.corr()

fig4, ax4 = plt.subplots(figsize=(10,8))

sns.heatmap(corr, cmap="coolwarm", ax=ax4)

st.pyplot(fig4)