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
    "pages/home.py", title="Factors and Multiples", default=True
)
home_page = st.Page("pages/quiz1.py", title="Volume")
quiz_page = st.Page("pages/quiz.py", title="Profit and Loss")
page4 = st.Page("pages/file4.py", title="Chapter 4")  # <-- Added
page5 = st.Page("pages/file5.py", title="Chapter 5")  # <-- Added
page6 = st.Page("pages/file6.py", title="Chapter 6")  # <-- Added

# 2. EDIT HERE: Add page4, page5, page6 inside the brackets
pg = st.navigation(
    [welcome_page, home_page, quiz_page, page4, page5, page6],  # <-- Edited
    position="hidden",
)

# 3. EDIT HERE: Add your 3 new chapter names and variables to the dictionary
pages = {
    "Factors and Multiples": welcome_page,
    "Volume": home_page,
    "Profit and Loss": quiz_page,
    "Chapter 4": page4,  # <-- Added
    "Chapter 5": page5,  # <-- Added
    "Chapter 6": page6,  # <-- Added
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
