import pandas as pd

df = pd.read_csv('heart-disease.csv')
for col in df.columns:
    if df[col].dtype in ["int64", "float64"]:
        mean_value = df[col].mean()
        df[col] = df[col].fillna(mean_value)
    else:
        mode_value = df[col].mode()[0]
        df[col] = df[col].fillna(mode_value)

if 'date' in df.columns:
    df['date'] = pd.to_datetime(df['date'], errors='coerce')

numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns
for col in numeric_cols:
    min_val = df[col].min()
    max_val = df[col].max()
    if max_val - min_val != 0:
        df[col] = (df[col] - min_val) / (max_val - min_val)
print(df.to_string())