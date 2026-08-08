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

# Save the original matrix before filling missing values
raw_dataset = ratings_matrix.reset_index()
raw_dataset = raw_dataset.rename(columns={"userId": "User"})

raw_dataset.to_csv(
    "data/raw_movie_ratings.csv",
    index=False
)


# 9. CALCULATE USER AVERAGES

user_averages = ratings_matrix.mean(axis=1)


# 10. REPLACE NaN WITH USER AVERAGES

clean_ratings_matrix = ratings_matrix.T.fillna(user_averages).T

# Round values to 2 decimal places
clean_ratings_matrix = clean_ratings_matrix.round(2)


# 11. CREATE FINAL CLEAN DATASET

clean_dataset = clean_ratings_matrix.reset_index()

clean_dataset = clean_dataset.rename(
    columns={"userId": "User"}
)


# 12. SAVE FINAL CLEAN DATASET

clean_dataset.to_csv(
    "data/clean_movie_ratings.csv",
    index=False
)

print("\nClean movie ratings dataset created successfully!")


# 13. VERIFY FINAL DATASET

final_check = pd.read_csv(
    "data/clean_movie_ratings.csv"
)

print("\nClean Dataset:")
print(final_check.head())

print("\nClean Dataset Shape:")
print(final_check.shape)

print("\nNumber of missing values:")
print(final_check.isna().sum().sum())