def calculate_weighted_average(movie_id,similarity_results,clean_matrix,k=3):
    """ calculates the weighted average rating for a given movie based on the ratings of similar users """

    weighted_sum = 0
    total_weight = 0

    for result in similarity_results[:k]:
        peer_user_id = result["peer_user_id"]
        similarity_score = result["similarity_score"]

        peer_rating = clean_matrix.loc[peer_user_id, movie_id]

        
        weighted_sum += similarity_score * peer_rating
        total_weight += similarity_score

    if total_weight == 0:
        return 0.0

    return weighted_sum / total_weight

def generate_recommendations(target_user_id, raw_matrix, clean_matrix, similarity_results,k=3,top_n = 3):
    """ loops through unseen movies, predicts their ratings, and returns the top N recommendations """
    user_raw_ratings = raw_matrix.loc[target_user_id]
    unseen_movies = user_raw_ratings[user_raw_ratings.isnull()].index

    predictions = []
    for movie_id in unseen_movies:
        predicted_rating = calculate_weighted_average(movie_id, similarity_results, clean_matrix, k)
        predictions.append({"movie": movie_id, "predicted_rating": predicted_rating})

    predictions.sort(key=lambda x: x["predicted_rating"], reverse=True)
    return predictions[:top_n]