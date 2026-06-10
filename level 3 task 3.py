import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_dataset.csv")

df['Price range'] = pd.to_numeric(df['Price range'], errors='coerce')

df['Has Online delivery'] = df['Has Online delivery'].apply(lambda x: 1 if str(x).lower() == "yes" else 0)
df['Has Table booking'] = df['Has Table booking'].apply(lambda x: 1 if str(x).lower() == "yes" else 0)

# 1. Group by price range
price_stats = df.groupby("Price range").agg(
    online_delivery_rate=("Has Online delivery", "mean"),
    table_booking_rate=("Has Table booking", "mean"),
    count=("Restaurant ID", "count")
)

print("\nPrice Range vs Online Delivery & Table Booking")
print(price_stats)

# 2. Interpretation helper
print("\nInterpretation:")
for pr in price_stats.index:
    print(f"Price Range {pr}: Online Delivery={price_stats.loc[pr,'online_delivery_rate']:.2f}, "
          f"Table Booking={price_stats.loc[pr,'table_booking_rate']:.2f}")
    
# 3. Visualization
plt.figure(figsize=(10,5))
plt.plot(price_stats.index, price_stats['online_delivery_rate'], marker='o', label="Online Delivery Rate")
plt.plot(price_stats.index, price_stats['table_booking_rate'], marker='o', label="Table Booking Rate")
plt.title("Price Range vs Online Delivery & Table Booking")
plt.xlabel("Price Range")
plt.ylabel("Rate (0 to 1)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
