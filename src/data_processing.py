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



# 3. FIND THE 20 MOST-RATED MOVIES


movie_rating_counts = (
    ratings
    .groupby("movieId")
    .size()
    .sort_values(ascending=False)
)

selected_movies = movie_rating_counts.head(20).index

print("\nNumber of selected movies:", len(selected_movies))



# 4. FILTER RATINGS FOR THE 20 MOVIES


movie_ratings = ratings[
    ratings["movieId"].isin(selected_movies)
].copy()



# 5. FIND THE 40 USERS


user_movie_counts = (
    movie_ratings
    .groupby("userId")
    .size()
    .sort_values(ascending=False)
)

selected_users = user_movie_counts.head(40).index

print("Number of selected users:", len(selected_users))



# 6. FILTER FOR THE 40 USERS


selected_ratings = movie_ratings[
    movie_ratings["userId"].isin(selected_users)
].copy()

print(
    "Ratings after selecting users and movies:",
    len(selected_ratings)
)



# 7. ADD MOVIE TITLES


selected_ratings = selected_ratings.merge(
    movies[["movieId", "title"]],
    on="movieId",
    how="left"
)



# 8. CREATE THE RATINGS MATRIX


ratings_matrix = selected_ratings.pivot(
    index="userId",
    columns="title",
    values="rating"
)

print("\nOriginal Ratings Matrix:")
print(ratings_matrix)



# 9. CALCULATE MOVIE AVERAGES


movie_averages = ratings_matrix.mean()

print("\nAverage Rating for Each Movie:")
print(movie_averages)



# 10. REPLACE NaN WITH MOVIE AVERAGES


ratings_matrix = ratings_matrix.fillna(movie_averages)

# Round values to 2 decimal places
ratings_matrix = ratings_matrix.round(2)

print("\nCompleted Ratings Matrix:")
print(ratings_matrix)

print("\nRatings Matrix Shape:")
print(ratings_matrix.shape)



# 11. CREATE FINAL DATASET


final_dataset = ratings_matrix.reset_index()

final_dataset = final_dataset.rename(
    columns={"userId": "User"}
)



# 12. SAVE FINAL DATASET


final_dataset.to_csv(
    "data/movie_ratings.csv",
    index=False
)

print("\nFinal movie_ratings.csv created successfully!")



# 13. VERIFY FINAL DATASET


final_check = pd.read_csv(
    "data/movie_ratings.csv"
)

print("\nFinal Dataset:")
print(final_check.head())

print("\nFinal Dataset Shape:")
print(final_check.shape)

print("\nNumber of missing values:")
print(final_check.isna().sum().sum())