import pandas as pd


def load_movies(path="data/movies.csv"):
    return pd.read_csv(path)


def recommend_movies(movies, genres, language, min_rating=7.0, top_n=5):
    selected_genres = {
        str(g).strip().casefold()
        for g in genres
        if str(g).strip()
    }
    selected_language = str(language).strip().casefold()

    results = movies.copy()
    results["_genre"] = results["genre"].astype(str).str.strip().str.casefold()
    results["_language"] = results["language"].astype(str).str.strip().str.casefold()
    results["rating"] = pd.to_numeric(results["rating"], errors="coerce")

    # STRICT: genre + language + minimum rating must all match.
    results = results[
        results["_genre"].isin(selected_genres)
        & (results["_language"] == selected_language)
        & (results["rating"] >= float(min_rating))
    ].copy()

    if results.empty:
        return results.drop(columns=["_genre", "_language"])

    # Rank only valid matches.
    results["similarity_score"] = (
        50 + 30 + (results["rating"] / 10 * 20)
    ).round(2)

    results = results.sort_values(
        ["similarity_score", "rating"],
        ascending=[False, False]
    )

    return results.drop(columns=["_genre", "_language"]).head(top_n)
