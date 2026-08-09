import streamlit as st
import pandas as pd
import requests


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MovieMatch",
    page_icon="🎬",
    layout="wide"
)


# ==========================================
# GET MOVIE POSTER FROM TMDB
# ==========================================

@st.cache_data
def get_movie_poster(title):

    api_key = st.secrets["TMDB_API_KEY"]

    # Fix MovieLens alternative-title names
    title_fixes = {
        "Independence Day (a.k.a. ID4) (1996)": "Independence Day",
        "Seven (a.k.a. Se7en) (1995)": "Se7en"
    }

    search_title = title_fixes.get(
        title,
        title.rsplit(" (", 1)[0]
    )

    url = "https://api.themoviedb.org/3/search/movie"

    params = {
        "api_key": api_key,
        "query": search_title
    }

    try:

        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        if response.status_code != 200:
            return None

        results = response.json().get("results", [])

        if not results:
            return None

        # Find a result with a poster
        for result in results:

            poster_path = result.get("poster_path")

            if poster_path:

                return (
                    f"https://image.tmdb.org/t/p/w500"
                    f"{poster_path}"
                )

        return None

    except requests.RequestException:

        return None


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown(
    """
    <style>

    .stApp {
        background-color: #0b0b0f;
        color: white;
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    .movie-title {
        font-size: 16px;
        font-weight: 600;
        margin-top: 8px;
        color: white;
    }

    .movie-genre {
        font-size: 12px;
        color: #999999;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# LOAD DATA
# ==========================================

data = pd.read_csv(
    "data/clean_movie_ratings.csv"
)

movies = pd.read_csv(
    "data/movies.csv"
)
# Calculate the average rating for each movie
movie_average_ratings = data.iloc[:, 1:].mean()


# ==========================================
# GET THE EXACT 20 MOVIES USED
# ==========================================

selected_movie_titles = data.columns[1:]

frontend_movies = movies[
    movies["title"].isin(selected_movie_titles)
].copy()
for title in selected_movie_titles:
    poster = get_movie_poster(title)

    if poster is None:
        print("Missing poster:", title)

# ==========================================
# NAVIGATION
# ==========================================

col1, col2 = st.columns([3, 1])

with col1:

    st.markdown("# 🎬 MovieMatch")

with col2:

    st.write(
        "🏠 Home  |  🔎 Discover  |  ⭐ My Ratings"
    )


# ==========================================
# HERO SECTION
# ==========================================

st.title(
    "Find Your Next Favorite 🎬"
)

st.write(
    "Rate movies you know and discover movies "
    "recommended based on people who share your taste."
)


# ==========================================
# MOVIE SEARCH
# ==========================================

st.markdown("## 🔎 Discover Movies")

search = st.text_input(
    "Search",
    placeholder="Search for a movie..."
)


if search:

    filtered_movies = frontend_movies[
        frontend_movies["title"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

else:

    filtered_movies = frontend_movies


# ==========================================
# MOVIE CARDS
# ==========================================

st.markdown("## 🔥 Popular Movies")

cols = st.columns(5)


for index, (_, movie) in enumerate(
    filtered_movies.iterrows()
):

    with cols[index % 5]:

        title = movie["title"]

        # Get poster
        poster = get_movie_poster(title)

        # Get average rating for this movie
        average_rating = movie_average_ratings.get(title, 0)

        st.markdown(
        f"""
        <div class="movie-rating">
        ⭐ {average_rating:.2f}
        </div>
        """,
        unsafe_allow_html=True
        )

        # Display poster if available
        if poster:

            st.image(
                poster,
                width="stretch"
            )

        else:

            st.markdown(
                """
                <div style="
                    height: 300px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    background-color: #1c1c24;
                    border-radius: 8px;
                    color: #888888;
                    text-align: center;
                ">
                    🎬<br>
                    Poster unavailable
                </div>
                """,
                unsafe_allow_html=True
            )

        # Movie title
        st.markdown(
            f"**{title}**"
        )

        # Movie genres
        genres = movie["genres"].replace(
            "|",
            " • "
        )

        st.caption(genres)


# ==========================================
# GET STARTED
# ==========================================

st.divider()

st.subheader(
    "✨ Ready to discover something new?"
)


if st.button(
    "🎯 Start Rating Movies",
    type="primary",
    width="stretch"
):

    st.session_state["start_rating"] = True


# ==========================================
# RATING SECTION
# ==========================================

if st.session_state.get(
    "start_rating",
    False
):

    st.divider()

    st.header(
        "⭐ Tell us what you like"
    )

    st.write(
        "Rate some movies you've watched. "
        "We'll use your preferences to find similar users."
    )

    movie_names = data.columns[1:]

    user_ratings = {}

    cols = st.columns(4)


    for index, movie in enumerate(
        movie_names
    ):

        with cols[index % 4]:

            rating = st.slider(
                movie,
                min_value=0.0,
                max_value=5.0,
                value=0.0,
                step=0.5,
                key=f"rating_{movie}"
            )

            user_ratings[movie] = rating


    # ======================================
    # FIND MATCHES BUTTON
    # ======================================

    if st.button(
        "🧠 Find My Matches",
        type="primary",
        width="stretch"
    ):

        rated_movies = {
            movie: rating
            for movie, rating in user_ratings.items()
            if rating > 0
        }


        if len(rated_movies) == 0:

            st.warning(
                "Please rate at least one movie."
            )

        else:

            st.success(
                f"You rated {len(rated_movies)} movie(s)!"
            )

            st.write(
                rated_movies
            )