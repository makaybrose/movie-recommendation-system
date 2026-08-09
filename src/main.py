import pandas as pd
from similarity import find_similar_users
from recommendation import generate_recommendations
from visualization import plot_visualizations, plot_average_ratings

raw_df = pd.read_csv("data/raw_movie_ratings.csv", index_col="User")
clean_df = pd.read_csv("data/clean_movie_ratings.csv", index_col="User")

target_user = 477

similarities = find_similar_users(clean_df, target_user)

print("\nTop 3 Similar Users and Their Ratings:")

for result in similarities[:3]:
    user_id = result["peer_user_id"]
    similarity = result["similarity_score"]
    print(f"\nUser {user_id} | Similarity: {similarity:.4f}")

predictions = generate_recommendations(target_user, raw_df, clean_df, similarities, k=3, top_n=None)

print("\nPredicted Ratings:")

for prediction in predictions:
    print(
        f"- {prediction['movie']}: "
        f"{prediction['predicted_rating']:.2f}"
    )

top_movies = predictions[:3]

print(f"Top Recommendations for {target_user}:")
for rec in top_movies:
    print(f"- {rec['movie']} (Predicted Rating: {rec['predicted_rating']:.2f})")

plot_visualizations(clean_df, predictions, target_user)
plot_average_ratings(clean_df)