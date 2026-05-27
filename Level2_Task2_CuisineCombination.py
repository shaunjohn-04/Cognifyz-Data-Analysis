import pandas as pd

# Load dataset
df = pd.read_csv("Dataset .csv")

# Most common cuisine combinations
cuisine_combinations = df['Cuisines'].value_counts()

print("Most Common Cuisine Combinations:")
print(cuisine_combinations.head(10))

# Average ratings of cuisine combinations
cuisine_ratings = df.groupby('Cuisines')['Aggregate rating'].mean()

print("\nCuisine Combinations with Highest Ratings:")
print(cuisine_ratings.sort_values(ascending=False).head(10))