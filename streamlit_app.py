import streamlit as st


def welcome_screen():
  st.title("Welcome to Mathematics")
  st.write("In this website we are going to learn maths for class 5")
  st.write("Choose your respective chapter")

  selected = st.selectbox(
      "go to:",
      options=["Factors and Multiples", "Volume", "Profit and Loss"],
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

  st.divider(50)

welcome_page = st.Page(welcome_screen, title="Home / Chapters", default=True)
factors_page = st.Page("pages/home.py", title="Factors and Multiples")
volume_page = st.Page("pages/quiz1.py", title="Volume")
profit_loss_page = st.Page("pages/quiz.py", title="Profit and Loss")

pg = st.navigation([welcome_page, factors_page, volume_page, profit_loss_page])
pg.run()


  # Dark blue box at the end showing all details
st.markdown(
      """
        <div style="
            background-color: #0B3D91;
            color: #FFFFFF;
            padding: 20px 25px;
            border-radius: 10px;
            border-left: 6px solid #60A5FA;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);
        ">
            <h3 style="margin-top: 0; color: #FFFFFF;">📘 Class 5 Mathematics — Chapter Guide</h3>
            <ul style="line-height: 1.7; margin-bottom: 0;">
                <li><b>Grade Level:</b> Class 5</li>
                <li><b>Factors and Multiples:</b> Learn how to find factors, multiples, and common multiples.</li>
                <li><b>Volume:</b> Understand and calculate the volume of 3D shapes.</li>
                <li><b>Profit and Loss:</b> Practice Cost Price (CP), Selling Price (SP), profit, and loss.</li>
                <li><b>How to Start:</b> Choose any chapter from the dropdown above or the left sidebar.</li>
            </ul>
        </div>
        """,
      unsafe_allow_html=True,
  )

