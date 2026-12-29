import pandas as pd
import streamlit as st

st.title("Primary Mathematics")
st.header("Welcome to Mathematics")
st.write(
    "In this website you are going to get your chapters according to your class"
    " in a simple way."
)
st.write("Let's go ahead")

pages = {
    "home": "streamlit_app.py",
    "quiz": "pages/quiz.py",
}

# index=None prevents automatic selection on page load
selected = st.selectbox(
    "go to:",
    options=list(pages.keys()),
    index=None,
    placeholder="select a page...",
)

# Run st.switch_page in the main script flow instead of inside a callback
if selected:
  st.switch_page(pages[selected])
