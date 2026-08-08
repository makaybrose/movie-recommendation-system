import pandas as pd
from similarity import find_similar_users
from recommendation import generate_recommendations


raw_df = pd.read_csv("data/raw_movie_ratings.csv", index_col="User")
clean_df = pd.read_csv("data/clean_movie_ratings.csv", index_col="User")

target_user = 28


similarities = find_similar_users(clean_df, target_user)


top_movies = generate_recommendations(target_user, raw_df, clean_df, similarities, k=3, top_n=3)


print(f"Top Recommendations for {target_user}:")
for rec in top_movies:
    print(f"- {rec['movie']} (Predicted Rating: {rec['predicted_rating']:.2f})")