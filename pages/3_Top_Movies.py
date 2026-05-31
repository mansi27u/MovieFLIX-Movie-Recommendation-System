import streamlit as st
import pandas as pd

from branding import show_header

show_header()

movies = pd.read_csv(
    "movies.csv"
)

st.subheader(
    "Top Movies"
)

top = movies["title"].sample(18)

cols = st.columns(3)

for i,movie in enumerate(top):

    with cols[i % 3]:

        st.markdown(
        f"""
        <div style="
        background:#1e1e1e;
        padding:15px;
        border-radius:12px;
        min-height:100px;
        ">
        <h4>{movie}</h4>
        </div>
        """,
        unsafe_allow_html=True
        )