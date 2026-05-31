import streamlit as st
import pandas as pd
from branding import show_header

st.set_page_config(
    page_title="MovieFLIX",
    layout="wide"
)

movies = pd.read_csv("movies.csv")

show_header()

col1,col2,col3 = st.columns(3)

with col1:
    st.info("Browse Movies")

with col2:
    st.info("Get Recommendations")

with col3:
    st.info("Explore Genres")

st.divider()

st.subheader("Featured Movies")

featured = movies["title"].sample(9)

cols = st.columns(3)

for i,movie in enumerate(featured):

    with cols[i % 3]:

        st.markdown(
        f"""
        <div style="
        background:#1e1e1e;
        padding:15px;
        border-radius:10px;
        min-height:80px;
        ">
        {movie}
        </div>
        """,
        unsafe_allow_html=True
        )

st.divider()

st.subheader("Popular Categories")

c1,c2,c3,c4 = st.columns(4)

c1.success("Action")
c2.success("Comedy")
c3.success("Drama")
c4.success("Sci-Fi")