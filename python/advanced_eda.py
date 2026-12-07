
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("data/netflix_titles_cleaned.csv")

sns.set_theme(style="whitegrid")

# 1. Content growth by release year
year_data = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(10, 5))
year_data.plot(kind="line", marker="o")
plt.title("Netflix Content by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.show()


# 2. Top 10 content-producing countries
countries = df["country"].dropna()
countries = countries[countries != "Unknown"].str.split(",").explode().str.strip()

top_countries = countries.value_counts().head(10)

print("\nTop 10 Countries:")
print(top_countries)

plt.figure(figsize=(10, 5))
sns.barplot(x=top_countries.values, y=top_countries.index)
plt.title("Top 10 Content Producing Countries")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()
plt.show()


# 3. Top 10 genres
genres = df["listed_in"].str.split(",").explode().str.strip()
top_genres = genres.value_counts().head(10)

print("\nTop 10 Genres:")
print(top_genres)

plt.figure(figsize=(10, 5))
sns.barplot(x=top_genres.values, y=top_genres.index)
plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.tight_layout()
plt.show()


# 4. Content ratings
ratings = df["rating"].value_counts().head(10)

print("\nContent Ratings:")
print(ratings)

plt.figure(figsize=(10, 5))
sns.barplot(x=ratings.values, y=ratings.index)
plt.title("Netflix Content Ratings")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")
plt.tight_layout()
plt.show()


# 5. Movie duration analysis
movies = df[df["type"] == "Movie"].copy()

movies["minutes"] = pd.to_numeric(
    movies["duration"].str.extract(r"(\d+)")[0],
    errors="coerce"
)

print("\nMovie Duration Statistics:")
print(movies["minutes"].describe())

plt.figure(figsize=(10, 5))
sns.histplot(movies["minutes"].dropna(), bins=30)
plt.title("Distribution of Movie Durations")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Movies")
plt.tight_layout()
plt.show()

print("\nAdvanced EDA Completed!")
top_countries.to_csv("reports/top_countries.csv")
top_genres.to_csv("reports/top_genres.csv")
ratings.to_csv("reports/content_ratings.csv")

print("Analysis reports saved successfully!")
