import streamlit as st

# 1. Define all pages using valid variable names
welcome_page = st.Page(
    "pages/home.py", title="Factors and Multiples", default=True
)
home_page = st.Page("pages/quiz1.py", title="Volume")
quiz_page = st.Page("pages/quiz.py", title="Profit and Loss")

# 2. Register the page variables in st.navigation
pg = st.navigation(
    [welcome_page, home_page, quiz_page],
    position="hidden",
)

# 3. Map your selectbox chapter labels to the page variables
pages = {
    "Factors and Multiples": welcome_page,
    "Volume": home_page,
    "Profit and Loss": quiz_page,
}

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
  st.switch_page(pages[selected])

# 4. Render the selected page
pg.run()
