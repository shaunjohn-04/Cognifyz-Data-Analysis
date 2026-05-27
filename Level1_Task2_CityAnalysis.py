import pandas as pd

# Load dataset
df = pd.read_csv("Dataset .csv")

# City with highest number of restaurants
city_counts = df['City'].value_counts()

print("City with Highest Number of Restaurants:")
print(city_counts.idxmax())

# Average rating for restaurants in each city
city_ratings = df.groupby('City')['Aggregate rating'].mean()

print("\nAverage Rating for Restaurants in Each City:")
print(city_ratings)

# City with highest average rating
print("\nCity with Highest Average Rating:")
print(city_ratings.idxmax())

