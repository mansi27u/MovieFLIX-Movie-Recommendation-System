import streamlit as st
import pandas as pd

from branding import show_header

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

show_header()

movies = pd.read_csv("movies.csv")

movies["genres"] = movies["genres"].fillna("")

tfidf = TfidfVectorizer(stop_words="english")

tfidf_matrix = tfidf.fit_transform(
    movies["genres"]
)

indices = pd.Series(
    movies.index,
    index=movies["title"]
)

def recommend(movie):

    idx = indices[movie]

    sim = cosine_similarity(
        tfidf_matrix[idx],
        tfidf_matrix
    ).flatten()

    scores = list(enumerate(sim))

    scores = sorted(
        scores,
        key=lambda x:x[1],
        reverse=True
    )[1:7]

    return [
        movies.iloc[i[0]]["title"]
        for i in scores
    ]

st.subheader("Movie Search")

search = st.text_input(
    "",
    placeholder="Search a movie..."
)

movie_names = sorted(
    movies["title"].unique()
)

filtered = [
    m for m in movie_names
    if search.lower() in m.lower()
]

if filtered:

    selected = st.selectbox(
        "Choose Movie",
        filtered
    )

    if st.button(
        "Recommend"
    ):

        recs = recommend(selected)

        cols = st.columns(3)

        for i,movie in enumerate(recs):

            with cols[i % 3]:

                st.markdown(
                f"""
                <div style="
                background:#1e1e1e;
                padding:20px;
                border-radius:15px;
                border-left:5px solid red;
                min-height:130px;
                ">
                <h4>{movie}</h4>
                </div>
                """,
                unsafe_allow_html=True
                )