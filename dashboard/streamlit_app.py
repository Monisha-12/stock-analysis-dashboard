import streamlit as st
import pandas as pd
import mysql.connector
import os
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Stock Dashboard", layout="wide")
st.title("📊 Stock Analysis Dashboard")

# MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("DB_PASSWORD", "your_password"),
    database="stocks_db"
)

# Load data from MySQL
summary_df = pd.read_sql("SELECT * FROM stock_summary", conn)
processed_df = pd.read_sql("SELECT * FROM processed_data", conn)

conn.close()


# Load data from local
sector_df = pd.read_csv("data/results/sector_performance.csv")

# Load monthly gainers and losers from CSV or MySQL source as needed
monthly_top_gainers = pd.read_csv("data/results/monthly_top_gainers.csv")
monthly_top_losers = pd.read_csv("data/results/monthly_top_losers.csv")

# Convert date column
processed_df["date"] = pd.to_datetime(processed_df["date"])



# Derive top gainers and losers
top_gainers = summary_df.sort_values(by="yearly_return", ascending=False).head(10)
top_losers = summary_df.sort_values(by="yearly_return", ascending=True).head(10)

# Derive volatility
top_volatile = summary_df.sort_values(by="volatility", ascending=False).head(10)

# Green and red stocks count
green_stocks_count = (summary_df["yearly_return"] > 0).sum()
red_stocks_count = (summary_df["yearly_return"] < 0).sum()

# Sidebar filter
st.sidebar.header("🔍 Filter")
selected_stock = st.sidebar.selectbox(
    "Select Stock",
    sorted(processed_df["symbol"].unique())
)

# Filter selected stock data
stock_df = processed_df[processed_df["symbol"] == selected_stock]

# Market summary
st.subheader("📌 Market Summary")
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Stocks", summary_df.shape[0])
col2.metric("Green Stocks", int(green_stocks_count))
col3.metric("Red Stocks", int(red_stocks_count))
col4.metric("Avg Price", round(summary_df["avg_price"].mean(), 2))
col5.metric("Avg Volume", int(summary_df["avg_volume"].mean()))

# Top gainers and losers
col6, col7 = st.columns(2)

with col6:
    st.subheader("🚀 Top 10 Gainers")
    st.bar_chart(top_gainers.set_index("symbol")["yearly_return"])

with col7:
    st.subheader("📉 Top 10 Losers")
    st.bar_chart(top_losers.set_index("symbol")["yearly_return"])

# Cumulative return chart
st.subheader(f"📈 Cumulative Return - {selected_stock}")
st.line_chart(stock_df.set_index("date")["cumulative_return"])

# Volatility chart
st.subheader("⚡ Top 10 Most Volatile Stocks")
top_volatile = summary_df.sort_values(by="volatility", ascending=False).head(10)
st.bar_chart(top_volatile.set_index("symbol")["volatility"])

# Sector-wise Performance
st.subheader("🏭 Sector-wise Performance")
st.bar_chart(
    sector_df.set_index("sector")["yearly_return"]
)

# 
pivot_df = processed_df.pivot_table(
    index="date",
    columns="symbol",
    values="close",
    aggfunc="mean"
)
correlation_matrix = pivot_df.corr()

st.subheader("🔥 Stock Price Correlation Heatmap")

fig, ax = plt.subplots(figsize=(10, 6))

sns.heatmap(
    correlation_matrix,
    cmap="coolwarm",
    annot=False,
    ax=ax
)

st.pyplot(fig)

st.subheader("📅 Top 5 Gainers and Losers by Month")

months = sorted(monthly_top_gainers["month"].unique())

selected_month = st.selectbox("Select Month", months)

gainers_df = monthly_top_gainers[
    monthly_top_gainers["month"] == selected_month
]
losers_df = monthly_top_losers[
    monthly_top_losers["month"] == selected_month
]

col1, col2 = st.columns(2)

with col1:
    st.write("Top 5 Gainers")
    st.bar_chart(gainers_df.set_index("symbol")["monthly_return"])

with col2:
    st.write("Top 5 Losers")
    st.bar_chart(losers_df.set_index("symbol")["monthly_return"])

# Raw data
st.subheader("📄 Raw Data")
st.dataframe(stock_df)