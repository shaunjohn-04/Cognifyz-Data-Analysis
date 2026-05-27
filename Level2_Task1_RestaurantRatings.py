import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Dataset .csv")

# Histogram of ratings
df['Aggregate rating'].hist()

plt.title("Distribution of Aggregate Ratings")
plt.xlabel("Ratings")
plt.ylabel("Number of Restaurants")

plt.show()

# Most common rating
most_common_rating = df['Aggregate rating'].mode()

print("Most Common Rating:")
print(most_common_rating)

# Average number of votes
average_votes = df['Votes'].mean()

print("\nAverage Number of Votes:")
print(round(average_votes, 2))