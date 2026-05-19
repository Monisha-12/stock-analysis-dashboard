import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="your_password",
    database="stocks_db"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS stock_summary (
    symbol VARCHAR(20),
    yearly_return FLOAT,
    volatility FLOAT,
    avg_price FLOAT,
    avg_volume FLOAT
)
""")

cursor.execute("TRUNCATE TABLE stock_summary")

df = pd.read_csv("data/results/stock_summary.csv")
df.columns = df.columns.str.strip().str.lower()

data1 = list(df.itertuples(index=False, name=None))

cursor.executemany("""
    INSERT INTO stock_summary
    (symbol, yearly_return, volatility, avg_price, avg_volume)
    VALUES (%s, %s, %s, %s, %s)
""", data1)

cursor.execute("""
CREATE TABLE IF NOT EXISTS processed_data (
    symbol VARCHAR(20),
    date DATETIME,
    open FLOAT,
    high FLOAT,
    low FLOAT,
    close FLOAT,
    volume BIGINT,
    daily_return FLOAT,
    cumulative_return FLOAT
)
""")

cursor.execute("TRUNCATE TABLE processed_data")

df2 = pd.read_csv("data/results/processed_data.csv")
df2.columns = df2.columns.str.strip().str.lower()

df2["daily_return"] = df2.groupby("symbol")["close"].pct_change().fillna(0)

df2["cumulative_return"] = (
    df2.groupby("symbol")["daily_return"]
    .transform(lambda x: (1 + x).cumprod() - 1)
)

df2 = df2.astype(object).where(pd.notnull(df2), None)

data2 = list(df2[
    [
        "symbol",
        "date",
        "open",
        "high",
        "low",
        "close",
        "volume",
        "daily_return",
        "cumulative_return"
    ]
].itertuples(index=False, name=None))

cursor.executemany("""
    INSERT INTO processed_data
    (symbol, date, open, high, low, close, volume, daily_return, cumulative_return)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
""", data2)

conn.commit()

print("✅ stock_summary and processed_data inserted into MySQL successfully!")

cursor.close()
conn.close()