import numpy as np
import pandas as pd

def calculate_cosine_similarity(target_vector, peer_vector):
    """ calculates the cosine similarity between two vectors """

    dot_product = np.dot(target_vector,peer_vector)
    target_norm = np.linalg.norm(target_vector)
    peer_norm = np.linalg.norm(peer_vector)

    if target_norm == 0 or peer_norm == 0:
        return 0.0

    return dot_product / (target_norm * peer_norm)

def find_similar_users(clean_matrix,target_user_id):
    """ finds and ranks all other users based on cosine similarity to the target user """

    target_vector = clean_matrix.loc[target_user_id].values
    similarity_scores = []
    

    for peer_id in clean_matrix.index:
        if peer_id == target_user_id:
            continue

        peer_vector = clean_matrix.loc[peer_id].values
        score = calculate_cosine_similarity(target_vector, peer_vector)

        similarity_scores.append({"peer_user_id": peer_id, "similarity_score": score})

    similarity_scores.sort(key=lambda x: x["similarity_score"], reverse=True)
    
    return similarity_scores
