import pandas as pd

df = pd.read_csv("cleaned_dataset.csv")

# Show available columns to confirm names
print("Columns in dataset:", df.columns.tolist())

# --- Adjust column names here ---
cuisine_col = 'Cuisines'            
rating_col = 'Aggregate rating'     

# --- 1. Identify most common cuisine combinations ---
cuisine_combos = df[cuisine_col].value_counts()

print("\nMost common cuisine combinations:")
print(cuisine_combos.head(10)) 

# --- 2. Average rating for each cuisine combination ---
avg_rating_by_combo = df.groupby(cuisine_col)[rating_col].mean().sort_values(ascending=False)

print("\nAverage rating by cuisine combination:")
print(avg_rating_by_combo.head(10))   

# --- 3. Compare: Do certain combinations tend to have higher ratings? ---
top_combos = avg_rating_by_combo.head(10)
print("\nCuisine combinations with highest average ratings:")
for combo, rating in top_combos.items():
    print(f"{combo}: {rating:.2f}")
