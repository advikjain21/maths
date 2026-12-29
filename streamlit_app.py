import streamlit as st
import pandas as pd

st.title("Primary Mathematics")
st.header(" Welcome to Mathematics")
st.write("In this website you are going to get your chapters according to your class in a simple way.")
st.write("Let's go ahead")

pages = {
    "select a page...": None,
    "home": "home.py",
    "quiz": "pages/quiz.py",
}

def navigate():
    selected = (
      st.session_state.page_selector
      )
    target_page = pages.get(selected)
    if target_page:
        st.switch_page(target_page)

st.selectbox(
    "go to:",
    options=list(pages.keys()),
    key="page_selector",
    on_change=navigate
)

