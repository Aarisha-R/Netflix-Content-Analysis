
import pandas as pd
df = pd.read_csv('data/netflix_titles.csv')
print(df.head())
print("\nDataFrame Shape:")
print(df.shape)
print("\nColumn Names:")
print(df.columns.tolist())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Rows:")
print(df.duplicated().sum())
print("\n--Statistical Summary--")
print(df.describe(include='all'))
