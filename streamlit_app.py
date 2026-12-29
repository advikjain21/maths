import streamlit as st

# 1. Define all pages explicitly using st.Page
"factors and multiples" = st.Page("pages/home.py", title="Welcome", default=True)
"Volume" = st.Page("pages/quiz1.py", title="Home")
"Profit asnd Loss"= st.Page("pages/quiz.py", title="Quiz")

# 2. Register them in st.navigation (position="hidden" hides the default sidebar menu if you only want your selectbox)
pg = st.navigation(
    [welcome_page, home_page, quiz_page],
    position="hidden",
)

# 3. Map your selectbox options directly to the st.Page objects
pages = {
    "welcome": welcome_page,
    "home": home_page,
    "quiz": quiz_page,
}

st.title("Welcome to Mathematics")
st.write("In this website we are going to learn maths for class 5")\
st.write("Choose your respective chapter")

selected = st.selectbox(
    "go to:",
    options=list(pages.keys()),
    index=None,
    placeholder="select a page...",
)

if selected:
  st.switch_page(pages[selected])

# 4. Render the selected page
pg.run()
