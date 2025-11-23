import pandas as pd

ratings=pd.read_csv("ratings.csv")
movies=pd.read_csv("movies.csv")

print("Ratings head:")
print(ratings.head())
print("\nMovies head:")
print(movies.head())

print("\nRatings info:")
print(ratings.info())
print("\nMovies info:")
print(movies.info())

movie_stats = (
    ratings
    .groupby("movieId")["rating"]
    .agg(avg_rating="mean", rating_count="count")
    .reset_index()
)

movie_stats = movie_stats.merge(movies[["movieId", "title", "genres"]],
                                on="movieId",
                                how="left")

MIN_RATINGS = 100

top_movies = (
    movie_stats[movie_stats["rating_count"] >= MIN_RATINGS]
    .sort_values(by="avg_rating", ascending=False)
    .head(10)
)

print("\nTop 10 movies by average rating (min 100 ratings):")
print(top_movies[["title", "avg_rating", "rating_count", "genres"]])


most_popular = (
    movie_stats
    .sort_values(by="rating_count", ascending=False)
    .head(10)
)

print("\nTop 10 most-rated (popular) movies:")
print(most_popular[["title", "avg_rating", "rating_count"]])