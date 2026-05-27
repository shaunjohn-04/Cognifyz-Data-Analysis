import pandas as pd

# Load dataset
df = pd.read_csv("Dataset .csv")

# Count online delivery values
online_delivery = df['Has Online delivery'].value_counts()

print(online_delivery)

# Calculate percentage
percentage = (online_delivery / len(df)) * 100

print("\nPercentage of Restaurants Offering Online Delivery:")
print(percentage.round(2))

# Compare average ratings
average_ratings = df.groupby('Has Online delivery')['Aggregate rating'].mean()

print("\nAverage Ratings:")
print(average_ratings.round(2))