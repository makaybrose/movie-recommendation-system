import pandas as pd

# 1. LOAD THE MOVIELENS DATASET

ratings = pd.read_csv("data/ratings.csv")
movies = pd.read_csv("data/movies.csv")

print("MovieLens data loaded successfully!")


# 2. CHECK THE ORIGINAL DATASET

print("\nOriginal Ratings Dataset:")
print(ratings.head())

print("\nOriginal Movies Dataset:")
print(movies.head())

print("\nNumber of ratings:", len(ratings))
print("Number of users:", ratings["userId"].nunique())
print("Number of movies:", ratings["movieId"].nunique())

# 3. FIND USERS WITH ENOUGH RATINGS

# Count how many movies each user has rated
user_rating_counts = ratings.groupby("userId").size()

print("\nRatings per user:")
print(user_rating_counts.describe())


# 4. FIND POPULAR MOVIES

# Count how many ratings each movie has
movie_rating_counts = (
    ratings
    .groupby("movieId")
    .size()
    .sort_values(ascending=False)
)

# Select the 20 most-rated movies
selected_movies = movie_rating_counts.head(20).index

print("\nNumber of selected movies:", len(selected_movies))


# 5. FILTER RATINGS FOR THE 20 MOVIES

movie_ratings = ratings[
    ratings["movieId"].isin(selected_movies)
].copy()


# 6. FIND USERS WHO RATED THESE MOVIES

user_movie_counts = (
    movie_ratings
    .groupby("userId")
    .size()
    .sort_values(ascending=False)
)

# Select the 40 users who have rated the most
# of our selected movies
selected_users = user_movie_counts.head(40).index

print("Number of selected users:", len(selected_users))


# 7. FILTER FOR THE 40 SELECTED USERS

selected_ratings = movie_ratings[
    movie_ratings["userId"].isin(selected_users)
].copy()

print(
    "Ratings after selecting users and movies:",
    len(selected_ratings)
)


# 8. ADD MOVIE TITLES

selected_ratings = selected_ratings.merge(
    movies[["movieId", "title"]],
    on="movieId",
    how="left"
)


# 9. CREATE THE RATINGS MATRIX

ratings_matrix = selected_ratings.pivot(
    index="userId",
    columns="title",
    values="rating"
)

print("\nRatings Matrix:")
print(ratings_matrix)

print("\nRatings Matrix Shape:")
print(ratings_matrix.shape)
# 10. CREATE THE FINAL CSV

final_dataset = ratings_matrix.reset_index()

final_dataset = final_dataset.rename(
    columns={"userId": "User"}
)

final_dataset.to_csv(
    "data/movie_ratings.csv",
    index=False
)

print("\nFinal movie_ratings.csv created successfully!")


# 11. VERIFY THE FINAL DATASET

final_check = pd.read_csv(
    "data/movie_ratings.csv"
)

print("\nFinal Dataset:")
print(final_check.head())

print("\nFinal Dataset Shape:")
print(final_check.shape)