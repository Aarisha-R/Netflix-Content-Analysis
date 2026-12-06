
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("data/netflix_titles_cleaned.csv")

# Count Movies and TV Shows
content = df["type"].value_counts()

print("\nNetflix Content Distribution:")
print(content)

# Create bar chart
plt.figure(figsize=(7, 5))

sns.barplot(
    x=content.index,
    y=content.values
)

plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")

plt.tight_layout()
plt.show()
