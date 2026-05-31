import streamlit as st

def show_header():

    st.markdown("""
    <div style="
    background:linear-gradient(90deg,#111,#E50914);
    padding:25px;
    border-radius:15px;
    text-align:center;
    margin-bottom:20px;
    ">

    <h1 style="
    color:white;
    margin:0;
    font-size:55px;
    ">
    MovieFLIX
    </h1>

    <p style="
    color:white;
    font-size:18px;
    margin:0;
    ">
    Discover Your Next Favorite Movie like never before.
    </p>

    </div>
    """,
    unsafe_allow_html=True)