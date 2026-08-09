import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def create_similarity_matrix(clean_matrix):
    """ Calculate cosine similarity between every pair of users."""

    users = clean_matrix.index

    similarity_matrix = pd.DataFrame(index=users, columns=users, dtype=float)

    for user_a in users:
        vector_a = clean_matrix.loc[user_a].values
        norm_a = np.linalg.norm(vector_a)

        for user_b in users:
            vector_b = clean_matrix.loc[user_b].values
            norm_b = np.linalg.norm(vector_b)

            if norm_a == 0 or norm_b == 0:
                similarity = 0.0
            else:
                similarity = (np.dot(vector_a, vector_b) / (norm_a * norm_b))

            similarity_matrix.loc[user_a, user_b] = similarity

    return similarity_matrix

def plot_average_ratings(matrix):
    """ Plot the average rating for each movie. """

    average_ratings = matrix.mean(axis=0).sort_values()

    bars = plt.barh(average_ratings.index, average_ratings.values)

    plt.title("Average Movie Ratings")
    plt.xlabel("Average Rating")
    plt.ylabel("Movie")
    plt.xlim(0, 5)

    # Add rating values to the bars
    for bar, rating in zip(bars, average_ratings.values):
        plt.text(
            bar.get_width() + 0.03,
            bar.get_y() + bar.get_height() / 2,
            f"{rating:.2f}",
            va="center"
        )

    plt.show()

def plot_visualizations(clean_matrix, predictions, target_user):
    """ Display the user similarity heatmap and predicted ratings in one figure. """

    similarity_matrix = create_similarity_matrix(clean_matrix)

    fig, axes = plt.subplots(1, 2, figsize=(18, 8))

    # similarity heatmap

    similarity_values = similarity_matrix.values

    # Use the actual range of the data
    min_similarity = similarity_values.min()
    max_similarity = similarity_values.max()

    heatmap = axes[0].imshow(
        similarity_values,
        aspect="auto",
        interpolation="nearest",
        cmap="plasma",
        vmin=min_similarity,
        vmax=max_similarity
    )

    fig.colorbar(
        heatmap,
        ax=axes[0],
        label="Cosine Similarity",
        fraction=0.046,
        pad=0.04
    )

    axes[0].set_title("User-User Cosine Similarity")
    axes[0].set_xlabel("User")
    axes[0].set_ylabel("User")

    axes[0].set_xticks(range(len(similarity_matrix.columns)))
    axes[0].set_xticklabels(similarity_matrix.columns, rotation=90, fontsize=7)
    axes[0].set_yticks(range(len(similarity_matrix.index)))
    axes[0].set_yticklabels(similarity_matrix.index, fontsize=7)


    # horizontal barchart of predicted ratings

    predictions_df = pd.DataFrame(predictions)

    predictions_df = predictions_df.sort_values("predicted_rating", ascending=True)

    bars = axes[1].barh(predictions_df["movie"], predictions_df["predicted_rating"])

    axes[1].set_title(f"Predicted Ratings for User {target_user}")
    axes[1].set_xlabel("Predicted Rating")
    axes[1].set_ylabel("Movie")
    axes[1].set_xlim(0, 5)

    # Add numerical values to the bars
    for bar, rating in zip(bars, predictions_df["predicted_rating"]):
        axes[1].text(
            bar.get_width() + 0.03,
            bar.get_y() + bar.get_height() / 2,
            f"{rating:.2f}",
            va="center"
        )

    plt.suptitle("Recommendation System: Similarity & Prediction", fontsize=16)
    plt.tight_layout()
    plt.show()

    return similarity_matrix