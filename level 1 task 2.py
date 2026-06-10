import pandas as pd

df = pd.read_csv("cleaned_dataset.csv")

# Use the actual column names from your dataset
city_col = 'City'
rating_col = 'Aggregate rating'

# --- 1. City with the highest number of restaurants ---
city_counts = df[city_col].value_counts()
top_city_by_count = city_counts.idxmax()
top_city_count = city_counts.max()

print("City with the highest number of restaurants:")
print(f"{top_city_by_count} ({top_city_count} restaurants)\n")

# --- 2. Average rating for restaurants in each city ---
avg_ratings = df.groupby(city_col)[rating_col].mean().sort_values(ascending=False)

print("Average rating per city:")
print(avg_ratings, "\n")

# --- 3. City with the highest average rating ---
top_city_by_rating = avg_ratings.idxmax()
top_city_rating = avg_ratings.max()

print("City with the highest average rating:")
print(f"{top_city_by_rating} ({top_city_rating:.2f} average rating)")
