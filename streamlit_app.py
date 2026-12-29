import os
import streamlit as st

st.title("Primary Mathematics")
st.header("Welcome to Mathematics")
st.write(
    "In this website you are going to get your chapters according to your class"
    " in a simple way."
)
st.write("Let's go ahead")

pages = {
    "home": "pages/home.py",  # Points to home.py inside the pages folder
    "quiz": "pages/quiz.py",
}

selected = st.selectbox(
    "go to:",
    options=list(pages.keys()),
    index=None,
    placeholder="select a page...",
)

if selected:
  target = pages[selected]
  if os.path.exists(target):
    st.switch_page(target)
  else:
    st.error(
        f"File not found: `{target}`. Make sure `home.py` is inside the"
        " `pages` folder."
    )
