import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("cleaned_dataset.csv")

print("Columns in dataset:", df.columns.tolist())

rating_col = 'Aggregate rating'   
votes_col = 'Votes'               

# --- 1. Distribution of aggregate ratings ---
plt.figure(figsize=(8,6))
df[rating_col].hist(bins=10, color='skyblue', edgecolor='black')

plt.title("Distribution of Aggregate Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Restaurants")
plt.tight_layout()
plt.show()

# --- 2. Most common rating range ---
rating_counts = pd.cut(df[rating_col], bins=[0,1,2,3,4,5]).value_counts().sort_index()
most_common_range = rating_counts.idxmax()

print("\nMost common rating range:", most_common_range)

# --- 3. Average number of votes ---
avg_votes = df[votes_col].mean()
print(f"\nAverage number of votes received by restaurants: {avg_votes:.2f}")
