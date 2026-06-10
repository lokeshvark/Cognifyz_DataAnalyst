import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_dataset.csv")

print("Columns in dataset:", df.columns.tolist())

lat_col = 'Latitude'      
lon_col = 'Longitude'     

# --- 1. Scatter plot of restaurant locations ---
plt.figure(figsize=(10,8))
plt.scatter(df[lon_col], df[lat_col], alpha=0.5, s=10, c='red')

plt.title("Geographic Distribution of Restaurants")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.grid(True)
plt.tight_layout()
plt.show()

# --- 2. Identify clusters/patterns ---
df['lat_rounded'] = df[lat_col].round(2)
df['lon_rounded'] = df[lon_col].round(2)

cluster_counts = df.groupby(['lat_rounded','lon_rounded']).size().reset_index(name='count')
top_clusters = cluster_counts.sort_values(by='count', ascending=False).head(10)

print("\nTop 10 dense clusters of restaurants (approximate coordinates):")
print(top_clusters)
