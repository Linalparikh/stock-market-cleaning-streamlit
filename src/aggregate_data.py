import pandas as pd


# Load cleaned data
df = pd.read_parquet("src/cleaned.parquet")

# -------------------------------
# Aggregation 1: Daily avg close_price by ticker
# -------------------------------
agg1 = (
    df.groupby(["trade_date", "ticker"])["close_price"]
    .mean()
    .reset_index()
)
agg1.to_parquet("agg1.parquet", index=False)
print("Saved agg1.parquet (daily avg close_price by ticker)")

# -------------------------------
# Aggregation 2: Average volume by sector
# -------------------------------
agg2 = (
    df.groupby("sector")["volume"]
    .mean()
    .reset_index()
)
agg2.to_parquet("agg2.parquet", index=False)
print("Saved agg2.parquet (avg volume by sector)")

# -------------------------------
# Aggregation 3: Daily return by ticker
# -------------------------------
df = df.sort_values(["ticker", "trade_date"])
df["daily_return"] = df.groupby("ticker")["close_price"].pct_change()

agg3 = df[["trade_date", "ticker", "daily_return"]]
agg3.to_parquet("agg3.parquet", index=False)
print("Saved agg3.parquet (daily return)")
