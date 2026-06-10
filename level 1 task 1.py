import pandas as pd

df = pd.read_csv(r"C:\Users\lokes\OneDrive\Desktop\cognifyz intern\Dataset .csv")

df_exploded = df.assign(Cuisine=df['Cuisines'].str.split(', ')).explode('Cuisine')

top_cuisines = df_exploded['Cuisine'].value_counts().head(3)

total_restaurants = len(df)
percentages = (top_cuisines / total_restaurants) * 100

print("Top 3 Cuisines:")
print(top_cuisines)
print("\nPercentage of Restaurants Serving Each Cuisine:")
print(percentages)
