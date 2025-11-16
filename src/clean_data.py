import pandas as pd
import re


# Load the raw CSV from GitHub
url = "https://raw.githubusercontent.com/gchandra10/filestorage/refs/heads/main/stock_market.csv"

df = pd.read_csv(url)

# Basic inspection
print("Shape:", df.shape)
print("\nPreview:")
print(df.head())
print("\nInfo:")
print(df.info())
print("\nNull summary:")
print(df.isnull().sum())


# -------------------------------
def snake_case(text):
    text = text.strip()
    text = re.sub(r'[^0-9a-zA-Z]+', '_', text)
    return text.lower()

df.columns = [snake_case(c) for c in df.columns]

# -------------------------------
# 2. Replace bad values with NA
# -------------------------------
bad_values = ["", " ", "NA", "N/A", "na", "-", "null", "Null", "NONE"]

df = df.replace(bad_values, pd.NA)

# -------------------------------
# 3. Strip whitespace in all text columns
# -------------------------------
for col in df.select_dtypes(include="object"):
    df[col] = df[col].astype(str).str.strip()

# -------------------------------
# 4. Convert date column → YYYY-MM-DD
# -------------------------------
if "date" in df.columns:
    df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.strftime("%Y-%m-%d")

# -------------------------------
# 5. Drop duplicates
# -------------------------------
df = df.drop_duplicates()


# ---------------------------------
# Fix numeric columns
# ---------------------------------

numeric_cols = ["open_price", "close_price", "volume"]

for col in numeric_cols:
    # Remove any non-numeric characters except dot
    df[col] = df[col].astype(str).str.replace(r"[^0-9.\-]", "", regex=True)

    # If two numbers got merged (e.g. "141.171198.56"), keep the first valid float
    df[col] = df[col].apply(
        lambda x: x if x.count(".") <= 1 else x[: x.find(".", x.find(".") + 1)]
    )

    df[col] = pd.to_numeric(df[col], errors="coerce")



# -------------------------------
# 6. Save cleaned parquet
# -------------------------------
df.to_parquet("src/cleaned.parquet", index=False)

print("Cleaning complete. Saved as src/cleaned.parquet")
