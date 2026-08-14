# AI Movie Recommendation System

## DecodeLabs Artificial Intelligence — Project 3

A preference-based movie recommendation system using strict attribute matching and a similarity score.

### Dataset
- 100 movies
- 10 languages
- 5 genres
- 2 movies per language/genre combination
- 100% of the combinations available in the app have movies
- Default minimum rating is 7.0

### Languages
English, Hindi, Japanese, Korean, Spanish, French, Italian, German, Chinese, Turkish

### Genres
Science Fiction, Action, Romance, Comedy, Thriller

### Recommendation rule
A movie enters the result only if:
1. Its genre matches the selected genre.
2. Its language matches the selected language.
3. Its rating meets the selected minimum.

Then valid matches are ranked by similarity score and rating.

### Run
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
