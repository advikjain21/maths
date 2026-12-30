import streamlit as st


def welcome_screen():
  st.title("Welcome to Mathematics")
  st.write("In this website we are going to learn maths for class 5")
  st.write("Choose your respective chapter")

  selected = st.selectbox(
      "go to:",
      options=["Factors and Multiples", "Volume", "Profit and Loss","game"],
      index=None,
      placeholder="select a chapter...",
      key="welcome_chapter_select",
  )

  if selected == "Factors and Multiples":
    st.switch_page(factors_page)
  elif selected == "Volume":
    st.switch_page(volume_page)
  elif selected == "Profit and Loss":
    st.switch_page(profit_loss_page)
  elif selected == "game":
    st.switch_page(game_page)


welcome_page = st.Page(welcome_screen, title="Welcome", default=True)
factors_page = st.Page("pages/home.py", title="Factors and Multiples")
volume_page = st.Page("pages/quiz1.py", title="Volume")
profit_loss_page = st.Page("pages/quiz.py", title="Profit and Loss")
game_page = st.Page("maths/game.py", title="Game")


pg = st.navigation([welcome_page, factors_page, volume_page, profit_loss_page,game_page])
pg.run()

