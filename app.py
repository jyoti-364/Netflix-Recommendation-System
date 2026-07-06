import streamlit as st
import pickle
import requests

from recommendation import recommend
from config import TMDB_API_KEY

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Netflix Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# -----------------------------
# Load Data
# -----------------------------
movies = pickle.load(open("netflix.pkl", "rb"))

# -----------------------------
# TMDb Function
# -----------------------------
@st.cache_data(show_spinner=False)
def fetch_movie_details(movie_name):

    try:
        search_url = "https://api.themoviedb.org/3/search/multi"

        params = {
            "api_key": TMDB_API_KEY,
            "query": movie_name
        }

        response = requests.get(
            search_url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if not data.get("results"):
            return None

        movie = data["results"][0]

        poster = ""

        if movie.get("poster_path"):
            poster = (
                "https://image.tmdb.org/t/p/w500"
                + movie["poster_path"]
            )

        title = movie.get("title") or movie.get("name")

        date = movie.get("release_date") or movie.get("first_air_date") or ""

        return {
            "title": title,
            "poster": poster,
            "overview": movie.get("overview", "Overview not available."),
            "rating": movie.get("vote_average", "N/A"),
            "year": date[:4]
        }

    except requests.exceptions.RequestException:
        return None


# -----------------------------
# Title
# -----------------------------
st.title("🎬 Netflix Recommendation System")

st.write(
    "Find movies and TV Shows similar to your favourites using "
    "Content-Based Recommendation and TMDb."
)

st.divider()

# -----------------------------
# Movie Selection
# -----------------------------
selected_movie = st.selectbox(
    "Choose a Movie",
    movies["title"].values
)

# -----------------------------
# Recommend Button
# -----------------------------
if st.button("Recommend Movies"):

    recommendations = recommend(selected_movie)

    st.subheader("Recommended For You")

    if len(recommendations) == 0:
        st.error("Movie not found.")
    else:

        cols = st.columns(5)

        for col, movie in zip(cols, recommendations):

            with col:

                details = fetch_movie_details(movie)

                if details:

                    if details["poster"]:
                        st.image(details["poster"])

                    st.markdown(f"### {details['title']}")

                    st.write(f"⭐ {details['rating']}")

                    st.write(f"📅 {details['year']}")

                    with st.expander("Overview"):
                        st.write(details["overview"])

                else:

                    st.write(movie)