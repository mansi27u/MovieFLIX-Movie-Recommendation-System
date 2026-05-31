import streamlit as st
import pandas as pd

from branding import show_header

show_header()

movies = pd.read_csv(
    "movies.csv"
)

st.subheader(
    "Movie Analytics"
)

genre_count = (
    movies["genres"]
    .value_counts()
    .head(10)
)

st.bar_chart(
    genre_count
)

st.line_chart(
    genre_count
)