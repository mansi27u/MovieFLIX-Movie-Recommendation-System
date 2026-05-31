import streamlit as st
import pandas as pd

from branding import show_header

show_header()

movies = pd.read_csv(
    "movies.csv"
)

st.subheader(
    "Browse By Genre"
)

genres = sorted(
    movies["genres"]
    .unique()
)

selected = st.selectbox(
    "Select Genre",
    genres
)

filtered = movies[
    movies["genres"] == selected
]

st.write(
    f"{len(filtered)} movies found"
)

for movie in filtered[
    "title"
].head(50):

    st.markdown(
        f"- {movie}"
    )