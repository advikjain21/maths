import streamlit as st

factors_page = st.Page("pages/home.py", title="Factors and Multiples")
volume_page = st.Page("pages/quiz1.py", title="Volume")
profit_loss_page = st.Page("pages/quiz.py", title="Profit and Loss")

pg = st.navigation(
    [factors_page, volume_page, profit_loss_page], position="hidden"
)

pages = {
    "Factors and Multiples": factors_page,
    "Volume": volume_page,
    "Profit and Loss": profit_loss_page,
}

if "active_chapter" not in st.session_state:
  st.session_state.active_chapter = None

if st.session_state.active_chapter is None:
  st.title("Welcome to Mathematics")
  st.write("In this website we are going to learn maths for class 5")
  st.write("Choose your respective chapter")

  selected = st.selectbox(
      "go to:",
      options=list(pages.keys()),
      index=None,
      placeholder="select a chapter...",
  )

  if selected:
    st.session_state.active_chapter = selected
    st.switch_page(pages[selected])
else:
  with st.sidebar:
    st.title("Navigation")
    if st.button("← Change Chapter"):
      st.session_state.active_chapter = None
      st.rerun()
    st.divider()

  pg.run()
