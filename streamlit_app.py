import streamlit as st


def welcome_screen():
  # 1. Title & Chapter Selectbox Part
  st.title("📘 Welcome to Mathematics")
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

  st.divider()

  # 2. Understanding Level Part
  st.subheader("Understanding Level in the website")
  st.write("Read & Understand — Clear, easy chapter explanations.")
  st.write("Examples & Test — Easy examples and Simple questions.")
  st.write(
      "Games — These Fun Educational Games help your child learn topics in a"
      " new and a friendly way."
  )

  st.divider()

  # 3. What is the website about
  st.subheader("What is the website about")
  st.write(
      "The website is related to Maths of class 5 which includes Factors and"
      " Multiples, Volume and Profit and Loss."
  )

  # Adds vertical space before the summary box
  st.markdown('<div style="margin-top: 60px;"></div>', unsafe_allow_html=True)
  st.divider()

  # 4. Last Summary (Dark Blue Box)
  st.markdown(
      """
        <div style="
            background-color: #0B3D91;
            color: #FFFFFF;
            padding: 20px 25px;
            border-radius: 10px;
            border-left: 6px solid #60A5FA;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);
            margin-top: 20px;
            margin-bottom: 40px;
        ">
            <ul style="line-height: 1.7; margin-bottom: 0;">
                <li><b>Mentor:</b> Nishant Jain.</li>
                <li><b>Developer:</b> Advik Jain.</li>
                <li><b>📞 Mobile no.:</b> 7895451577 / 9927516722.</li>
                <li><b>✉ Email ID:</b> advik21.jain@gmail.com.</li>
            </ul>
        </div>
        """,
      unsafe_allow_html=True,
  )


welcome_page = st.Page(welcome_screen, title="Home / Chapters", default=True)
factors_page = st.Page("pages/Factors and multiples.py", title="Factors and Multiples")
volume_page = st.Page("pages/Profit and loss.py", title="Volume")
profit_loss_page = st.Page("pages/Profit and loss.py", title="Profit and Loss")

pg = st.navigation([welcome_page, factors_page, volume_page, profit_loss_page])
pg.run()
