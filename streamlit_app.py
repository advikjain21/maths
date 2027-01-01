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

    st.divider()

    # Blue box at the end showing all website/chapter details
    st.info(
        "### 📘 Class 5 Mathematics — Chapter Guide\n"
        "- **Grade Level:** Class 5\n"
        "- **Chapters Included:**\n"
        "  - **Factors and Multiples:** Learn how to find factors, multiples, and common multiples.\n"
        "  - **Volume:** Understand and calculate the volume of 3D shapes.\n"
        "  - **Profit and Loss:** Practice Cost Price (CP), Selling Price (SP), profit, and loss.\n"
        "- **How to Start:** Choose any chapter from the dropdown above or the left sidebar."
    )


welcome_page = st.Page(welcome_screen, title="Home / Chapters", default=True)
factors_page = st.Page("pages/home.py", title="Factors and Multiples")
volume_page = st.Page("pages/quiz1.py", title="Volume")
profit_loss_page = st.Page("pages/quiz.py", title="Profit and Loss")

pg = st.navigation([welcome_page, factors_page, volume_page, profit_loss_page])
pg.run()
