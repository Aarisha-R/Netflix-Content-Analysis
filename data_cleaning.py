import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_csv("data/netflix_titles.csv")

print("Original Dataset:", df.shape)

# 1. Remove duplicate records
df.drop_duplicates(inplace=True)

# 2. Remove extra spaces from text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# 3. Replace empty strings with missing values
df.replace(r"^\s*$", np.nan, regex=True, inplace=True)

# 4. Fill missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Unknown")
df["duration"] = df["duration"].fillna("Unknown")

# 5. Convert date_added into datetime format
df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)

# 6. Save cleaned dataset
df.to_csv("data/netflix_titles_cleaned.csv", index=False)

# 7. Verify cleaning
print("\n--- CLEANED DATASET ---")
print("Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicates:", df.duplicated().sum())

print("\nCleaning completed successfully!")
