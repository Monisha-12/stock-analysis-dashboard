import pandas as pd
import os

INPUT_FILE = "data/processed_csv/all_stocks.csv"
OUTPUT_FOLDER = "data/results"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Load data
df = pd.read_csv(INPUT_FILE)
sector_df = pd.read_csv("data/secure_data/sector.csv")

# Extract actual symbol after colon
sector_df["symbol"] = sector_df["Symbol"].apply(lambda x: x.split(":")[-1].strip())

# Keep only required columns
sector_df = sector_df[["symbol", "sector"]]

# Convert date
df["date"] = pd.to_datetime(df["date"])

# Sort
df = df.sort_values(["symbol", "date"])

# Calculate daily return
df["daily_return"] = df.groupby("symbol")["close"].pct_change()


# Calculate cumulative return
df["cumulative_return"] = (
    (1 + df["daily_return"]).groupby(df["symbol"]).cumprod() - 1
)


# Summary list
summary = []

for symbol, group in df.groupby("symbol"):
    yearly_return = (
        (group["close"].iloc[-1] - group["close"].iloc[0])
        / group["close"].iloc[0]
    ) * 100

    volatility = group["daily_return"].std()
    avg_price = group["close"].mean()
    avg_volume = group["volume"].mean()

    summary.append({
        "symbol": symbol,
        "yearly_return": yearly_return,
        "volatility": volatility,
        "avg_price": avg_price,
        "avg_volume": avg_volume
    })

# Convert to DataFrame
summary_df = pd.DataFrame(summary)

# Top 10 Green Stocks
top_gainers = summary_df.sort_values(
    by="yearly_return", ascending=False
).head(10)

# Top 10 Loss Stocks
top_losers = summary_df.sort_values(
    by="yearly_return", ascending=True
).head(10)

# Top 10 Most Volatile Stocks
top_volatile = summary_df.sort_values(
    by="volatility", ascending=False
).head(10)

top_volatile.to_csv(f"{OUTPUT_FOLDER}/top_volatile.csv", index=False)

# Sector-wise Performance
merged_df = pd.merge(summary_df, sector_df, on="symbol", how="left")

sector_performance = (
    merged_df.groupby("sector")["yearly_return"]
    .mean()
    .reset_index()
)

# Market Summary
green_stocks_count = (summary_df["yearly_return"] > 0).sum()
red_stocks_count = (summary_df["yearly_return"] < 0).sum()
average_price = summary_df["avg_price"].mean()
average_volume = summary_df["avg_volume"].mean()

market_summary_df = pd.DataFrame([{
    "green_stocks_count": green_stocks_count,
    "red_stocks_count": red_stocks_count,
    "average_price": average_price,
    "average_volume": average_volume
}])

# Extract month
df["month"] = df["date"].dt.to_period("M").astype(str)

monthly_returns = []

# Calculate monthly return for each stock
for (symbol, month), group in df.groupby(["symbol", "month"]):
    group = group.sort_values("date")

    first_close = group["close"].iloc[0]
    last_close = group["close"].iloc[-1]

    monthly_return = ((last_close - first_close) / first_close) * 100

    monthly_returns.append({
        "symbol": symbol,
        "month": month,
        "monthly_return": monthly_return
    })

monthly_returns_df = pd.DataFrame(monthly_returns)

# Save full monthly returns
monthly_returns_df.to_csv(
    f"{OUTPUT_FOLDER}/monthly_returns.csv",
    index=False
)

# Build top 5 gainers and losers for each month
monthly_top_gainers = []
monthly_top_losers = []

for month, group in monthly_returns_df.groupby("month"):
    top_5_gainers = group.sort_values(
        by="monthly_return", ascending=False
    ).head(5)

    top_5_losers = group.sort_values(
        by="monthly_return", ascending=True
    ).head(5)

    monthly_top_gainers.append(top_5_gainers)
    monthly_top_losers.append(top_5_losers)

monthly_top_gainers_df = pd.concat(monthly_top_gainers, ignore_index=True)
monthly_top_losers_df = pd.concat(monthly_top_losers, ignore_index=True)

# Save outputs
summary_df.to_csv(f"{OUTPUT_FOLDER}/stock_summary.csv", index=False)
df.to_csv(f"{OUTPUT_FOLDER}/processed_data.csv", index=False)
top_gainers.to_csv(f"{OUTPUT_FOLDER}/top_gainers.csv", index=False)
top_losers.to_csv(f"{OUTPUT_FOLDER}/top_losers.csv", index=False)
market_summary_df.to_csv(f"{OUTPUT_FOLDER}/market_summary.csv", index=False)
sector_performance.to_csv(f"{OUTPUT_FOLDER}/sector_performance.csv", index=False)
monthly_top_gainers_df.to_csv(f"{OUTPUT_FOLDER}/monthly_top_gainers.csv",index=False)
monthly_top_losers_df.to_csv(f"{OUTPUT_FOLDER}/monthly_top_losers.csv",index=False)

print("✅ Stock summary saved!")
print("✅ Processed data saved!")
print("✅ Top gainers & losers saved!")
print("✅ Market summary saved!")
print("✅ Analysis completed successfully!")
print("✅ Monthly gainers and losers saved!")