import pandas as pd

ratings=pd.read_csv("ratings.csv")
movies=pd.read_csv("movies.csv")

print("Ratings head:")
print(ratings.head())
print("\nMovies head:")
print(movies.head())