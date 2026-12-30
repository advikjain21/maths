import streamlit as st

st.header("factors and multiples")

st.sidebar.title("Filters")

category = st.sidebar.selectbox(
    "Choose Category",
    ["Explanation", "Examples", "Quiz"]
)

st.write("Selected:", category)

import streamlit as st

# 1. EDIT HERE: Add 3 new st.Page lines below your existing 3
welcome_page = st.Page(
    "pages/hhome/explanation.py", title="Explanation", default=True
)
home_page = st.Page("pages/hhome/example.py", title="example")
quiz_page = st.Page("pages/hhome/quiz.py", title="quiz")

# 2. EDIT HERE: Add page4, page5, page6 inside the brackets
pg = st.navigation(
    [welcome_page, home_page, quiz_page],  # <-- Edited
    position="hidden",
)

# 3. EDIT HERE: Add your 3 new chapter names and variables to the dictionary
pages = {
    "explanation": welcome_page,
    "example": home_page,
    "quiz": quiz_page,
   
}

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
