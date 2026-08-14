import streamlit as st
from recommender import load_movies, recommend_movies

st.set_page_config(
    page_title="AI Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 AI Movie Recommendation System")
st.write(
    "Select your preferred genre, language, and minimum rating. "
    "Only movies matching all selected conditions are recommended."
)

movies = load_movies()

genres = sorted(movies["genre"].unique().tolist())
languages = sorted(movies["language"].unique().tolist())

selected_genres = st.multiselect(
    "Choose your favorite genre(s):",
    genres
)

selected_language = st.selectbox(
    "Choose your preferred language:",
    languages
)

min_rating = st.slider(
    "Minimum rating:",
    min_value=0.0,
    max_value=10.0,
    value=7.0,
    step=0.1
)

top_n = st.slider(
    "Number of recommendations:",
    min_value=1,
    max_value=10,
    value=5
)

if st.button("Get Recommendations"):
    if not selected_genres:
        st.warning("Please select at least one genre.")
    else:
        recommendations = recommend_movies(
            movies,
            selected_genres,
            selected_language,
            min_rating,
            top_n
        )

        if recommendations.empty:
            st.warning(
                "No movies match all your selected preferences at this rating."
            )
        else:
            st.subheader("Recommended Movies")
            st.caption(
                f"{len(recommendations)} matching movie(s) found."
            )

            for _, movie in recommendations.iterrows():
                st.markdown(
                    f"### {movie['title']} ({int(movie['year'])})"
                )
                st.write(
                    f"Genre: {movie['genre']} | "
                    f"Language: {movie['language']} | "
                    f"Rating: ⭐ {movie['rating']} | "
                    f"Similarity Score: {movie['similarity_score']}%"
                )
                st.divider()
