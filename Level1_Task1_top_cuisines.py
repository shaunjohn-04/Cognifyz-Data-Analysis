import pandas as pd

# Load dataset
df = pd.read_csv("Dataset .csv")

# Display first 5 rows
print(df.head())

# Find top cuisines
top_cuisines = df['Cuisines'].value_counts()

print("\nTop 3 Cuisines:")
print(top_cuisines.head(3))

# Calculate percentages
total_restaurants = len(df)

top3 = top_cuisines.head(3)

percentage = (top3 / total_restaurants) * 100

print("\nPercentage of Top 3 Cuisines:")
print(percentage)