import pandas as pd

# Load dataset
df = pd.read_csv("Dataset .csv")

# Identify restaurant chains
restaurant_chains = df['Restaurant Name'].value_counts()

chains = restaurant_chains[restaurant_chains > 1]

print("Restaurant Chains:")
print(chains.head(10))

# Analyze ratings
chain_ratings = df.groupby('Restaurant Name')['Aggregate rating'].mean()

print("\nTop Rated Restaurant Chains:")
print(chain_ratings.sort_values(ascending=False).head(10))

# Analyze popularity
chain_votes = df.groupby('Restaurant Name')['Votes'].mean()

print("\nMost Popular Restaurant Chains:")
print(chain_votes.sort_values(ascending=False).head(10))