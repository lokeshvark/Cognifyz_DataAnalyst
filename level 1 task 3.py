import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("cleaned_dataset.csv")

# Check available columns
print("Columns in dataset:", df.columns.tolist())

# --- Use the actual column name for price range ---
price_col = 'Price range'   # adjust if your dataset uses a different name

# --- 1. Distribution of price ranges ---
price_counts = df[price_col].value_counts().sort_index()

# --- 2. Calculate percentage of restaurants in each price range ---
price_percentages = (price_counts / price_counts.sum()) * 100

print("\nPercentage of restaurants in each price range:")
print(price_percentages)

# --- 3. Plot histogram/bar chart ---
plt.figure(figsize=(8,6))
price_counts.plot(kind='bar', color='skyblue', edgecolor='black')

plt.title("Distribution of Price Ranges Among Restaurants")
plt.xlabel("Price Range Category")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
