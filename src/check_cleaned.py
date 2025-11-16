import pandas as pd
df = pd.read_parquet("src/cleaned.parquet")
print(df.columns.tolist())
