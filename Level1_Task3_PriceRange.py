import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Dataset .csv")

# Count restaurants in each price range
price_range_counts = df['Price range'].value_counts()

# Create bar chart
price_range_counts.plot(kind='bar')

plt.title("Price Range Distribution")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")

plt.show()

# Calculate percentage of restaurants in each price range
percentage = (price_range_counts / len(df)) * 100

print("Percentage of Restaurants in Each Price Range Category:")
print(percentage.round(2))