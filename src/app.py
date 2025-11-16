import pandas as pd
import streamlit as st

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="Stock Market Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Stock Market Dashboard")
st.markdown("Use the filters on the left to interact with the data.")

# ---------------------------
# Load Data
# ---------------------------
@st.cache_data
def load_parquet(path):
    return pd.read_parquet(path)

df = load_parquet("src/cleaned.parquet")
agg1 = load_parquet("src/agg1.parquet")
agg2 = load_parquet("src/agg2.parquet")

# Convert date column to datetime
df["trade_date"] = pd.to_datetime(df["trade_date"])

# ---------------------------
# Sidebar Filters
# ---------------------------
st.sidebar.header("Filters")

# Date Range
min_date = df["trade_date"].min()
max_date = df["trade_date"].max()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=[min_date, max_date]
)

start_date, end_date = date_range

# Ticker Filter
tickers = df["ticker"].dropna().unique()
selected_ticker = st.sidebar.selectbox("Select Ticker", tickers)

# Apply filters
filtered_df = df[
    (df["trade_date"] >= pd.to_datetime(start_date)) &
    (df["trade_date"] <= pd.to_datetime(end_date)) &
    (df["ticker"] == selected_ticker)
]

# ---------------------------
# Display Data Preview
# ---------------------------
st.subheader("📄 Filtered Data Preview")
st.dataframe(filtered_df)

# ---------------------------
# Chart 1: Daily Close Price
# ---------------------------
st.subheader("📊 Daily Close Price")
if not filtered_df.empty:
    st.line_chart(
        filtered_df.set_index("trade_date")["close_price"]
    )
else:
    st.warning("No data available for this selection.")

# ---------------------------
# Chart 2: Daily Trading Volume
# ---------------------------
st.subheader("📊 Daily Trading Volume")
if not filtered_df.empty:
    st.bar_chart(
        filtered_df.set_index("trade_date")["volume"]
    )
else:
    st.warning("No data available for this selection.")

# ---------------------------
# Aggregation Section
# ---------------------------
st.header("📁 Aggregated Metrics")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Average Close Price by Ticker")
    st.dataframe(agg1)

with col2:
    st.subheader("Average Volume by Sector")
    st.dataframe(agg2)
