import pandas as pd
df = pd.read_csv("cleaned_dataset.csv")
print("Columns in dataset:", df.columns.tolist())

# --- Adjust column names here ---
name_col = 'Restaurant Name'       
rating_col = 'Aggregate rating'    
votes_col = 'Votes'                

# --- 1. Identify restaurant chains ---
chain_counts = df[name_col].value_counts()

# Filter: chains are restaurants appearing more than once
chains = chain_counts[chain_counts > 1]

print("\nRestaurant chains present in the dataset:")
print(chains.head(10))   

# --- 2. Analyze ratings and popularity of chains ---
chain_analysis = df.groupby(name_col).agg(
    avg_rating=(rating_col, 'mean'),
    avg_votes=(votes_col, 'mean'),
    outlet_count=(name_col, 'count')
).sort_values(by='outlet_count', ascending=False)

print("\nRatings and popularity of restaurant chains:")
print(chain_analysis.head(10))   
