import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_dataset.csv")
df['Votes'] = pd.to_numeric(df['Votes'], errors='coerce')
df['Aggregate rating'] = pd.to_numeric(df['Aggregate rating'], errors='coerce')

# 1. Restaurants with highest votes
top_votes = df.sort_values(by='Votes', ascending=False).head(10)
print("\nTop 10 Restaurants with Highest Votes:")
print(top_votes[['Restaurant Name', 'City', 'Votes', 'Aggregate rating']])

# 2. Restaurants with lowest votes
lowest_votes = df.sort_values(by='Votes', ascending=True).head(10)
print("\nTop 10 Restaurants with Lowest Votes:")
print(lowest_votes[['Restaurant Name', 'City', 'Votes', 'Aggregate rating']])

# 3. Correlation between Votes and Rating
correlation = df['Votes'].corr(df['Aggregate rating'])
print(f"\nCorrelation between Votes and Rating: {correlation:.4f}")

if correlation > 0:
    print("➡️ Positive correlation: Restaurants with more votes tend to have higher ratings.")
elif correlation < 0:
    print("➡️ Negative correlation: Restaurants with more votes tend to have lower ratings.")
else:
    print("➡️ No correlation: Votes do not impact rating.")

# 4. Scatter Plot: Votes vs Rating
plt.figure(figsize=(8,6))
plt.scatter(df['Votes'], df['Aggregate rating'], alpha=0.5)
plt.title("Votes vs Aggregate Rating")
plt.xlabel("Votes")
plt.ylabel("Aggregate Rating")
plt.grid(True)
plt.tight_layout()
plt.show()
