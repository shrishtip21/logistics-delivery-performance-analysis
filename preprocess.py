import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("data/sample_logistics_data.csv")
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")
df["shipping_days"] = pd.to_numeric(df["shipping_days"], errors="coerce")
df = df.drop_duplicates()
for col in ["sales", "shipping_days"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["sales", "shipping_days"]:
    q1, q3 = df[col].quantile([.25, .75])
    iqr = q3-q1
    df[col+"_outlier"] = (df[col] < q1-1.5*iqr) | (df[col] > q3+1.5*iqr)
scaler = MinMaxScaler()
df[["sales_normalized","shipping_days_normalized"]] = scaler.fit_transform(df[["sales","shipping_days"]])
df.to_csv("outputs/cleaned_logistics_data.csv", index=False)
print("Preprocessing completed.")
