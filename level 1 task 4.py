import pandas as pd


df = pd.read_csv("cleaned_dataset.csv")


print("Columns in dataset:", df.columns.tolist())

delivery_col = 'Has Online delivery'   
rating_col = 'Aggregate rating'         

# --- 1. Percentage of restaurants offering online delivery ---
delivery_counts = df[delivery_col].value_counts()

yes_count = delivery_counts.get('Yes', 0)
no_count = delivery_counts.get('No', 0)
total = yes_count + no_count

if total > 0:
    online_delivery_percentage = (yes_count / total) * 100
else:
    online_delivery_percentage = 0

print(f"\nPercentage of restaurants offering online delivery: {online_delivery_percentage:.2f}%")

# --- 2. Compare average ratings ---
avg_rating_delivery = df[df[delivery_col] == 'Yes'][rating_col].mean()
avg_rating_no_delivery = df[df[delivery_col] == 'No'][rating_col].mean()

print("\nAverage Ratings Comparison:")
print(f"Restaurants with online delivery: {avg_rating_delivery:.2f}")
print(f"Restaurants without online delivery: {avg_rating_no_delivery:.2f}")
