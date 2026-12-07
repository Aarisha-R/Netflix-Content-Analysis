
import pandas as pd

file = "data/netflix_titles_cleaned.csv"

df = pd.read_csv(file)

# Remove line breaks from text columns
for col in df.select_dtypes(include="object"):
    df[col] = df[col].str.replace(r"[\r\n]+", " ", regex=True).str.strip()

# Save the corrected CSV
df.to_csv(file, index=False)

print("CSV fixed successfully!")
print("Total records:", len(df))
