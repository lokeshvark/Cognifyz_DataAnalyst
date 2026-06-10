import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("cleaned_dataset.csv")
print("Columns:", df.columns.tolist())

df['Aggregate rating'] = pd.to_numeric(df['Aggregate rating'], errors='coerce')

# 1) Distribution of aggregate ratings
plt.figure(figsize=(8,5))
df['Aggregate rating'].dropna().hist(bins=20)
plt.title("Distribution of Aggregate Rating")
plt.xlabel("Aggregate rating")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# 2) Counts by Rating text (e.g., 'Excellent', 'Poor'...)
if 'Rating text' in df.columns:
    counts = df['Rating text'].fillna("Unknown").value_counts()
    print("\nRating text counts:\n", counts)
    plt.figure(figsize=(8,4))
    counts.plot(kind='bar')
    plt.title("Counts by Rating text")
    plt.xlabel("Rating text")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

# 3) Average rating by City (top 10 cities by #restaurants)
city_stats = df.groupby('City').agg(
    avg_rating = ('Aggregate rating', 'mean'),
    count = ('Restaurant ID', 'count')
).sort_values('count', ascending=False)
print("\nTop cities by number of restaurants:\n", city_stats.head(10))

top_cities = city_stats.head(10).sort_values('avg_rating', ascending=False)
plt.figure(figsize=(10,5))
top_cities['avg_rating'].plot(kind='bar')
plt.title("Average Aggregate Rating (Top 10 Cities by #restaurants)")
plt.ylabel("Average Rating")
plt.tight_layout()
plt.show()

# 4) Top cuisines by average rating (caveat: restaurants can have multiple cuisines separated by commas)
def explode_cuisines(df, cuisine_col='Cuisines'):
    tmp = df[[cuisine_col, 'Aggregate rating']].dropna()
    tmp = tmp.assign(Cuisine=tmp[cuisine_col].str.split(",")).explode('Cuisine')
    tmp['Cuisine'] = tmp['Cuisine'].str.strip().str.title()
    return tmp

if 'Cuisines' in df.columns:
    tmp = explode_cuisines(df)
    cuisine_stats = tmp.groupby('Cuisine').agg(avg_rating=('Aggregate rating', 'mean'), count=('Aggregate rating','count'))
    cuisine_stats = cuisine_stats[cuisine_stats['count'] >= 10]  
    top_cuisines = cuisine_stats.sort_values('avg_rating', ascending=False).head(15)
    print("\nTop cuisines by average rating (min 10 restaurants):\n", top_cuisines)
    plt.figure(figsize=(10,6))
    top_cuisines['avg_rating'].plot(kind='barh')
    plt.xlabel("Average Rating")
    plt.title("Top cuisines by average rating (min 10 restaurants)")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()
else:
    print("No 'Cuisines' column.")

# 5) Relationship between Votes and Rating
plt.figure(figsize=(8,6))
plt.scatter(df['Votes'], df['Aggregate rating'], alpha=0.5)
plt.xscale('log')  
plt.xlabel("Votes (log scale)")
plt.ylabel("Aggregate rating")
plt.title("Votes vs Aggregate rating")
plt.tight_layout()
plt.show()

# 6) Price range vs rating (if exists)
if 'Price range' in df.columns:
    pr_stats = df.groupby('Price range').agg(avg_rating=('Aggregate rating','mean'), count=('Restaurant ID','count')).sort_index()
    print("\nPrice range stats:\n", pr_stats)
    plt.figure(figsize=(6,4))
    pr_stats['avg_rating'].plot(kind='bar')
    plt.title("Average rating by Price range")
    plt.xlabel("Price range")
    plt.ylabel("Average rating")
    plt.tight_layout()
    plt.show()
