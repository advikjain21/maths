import streamlit as st
import pandas as pd

st.title("Primary Mathematics")
st.header(" Welcome to Mathematics")
st.write("In this website you are going to get your chapters according to your class in a simple way.")
st.write("Let's go ahead")

# Map dropdown labels to your page file paths
pages = {
    "Class 1": "pages/class_1.py",
    "Class 2": "pages/class_2.py",
}

# index=None keeps the box empty until the user chooses an option
selected_class = st.selectbox(
    "Select a Class to view its page:",
    options=list(pages.keys()),
    index=None,
    placeholder="Choose a class...",
)

# Switch to the selected page immediately upon selection
if selected_class:
    st.switch_page(pages[selected_class])

clas1

st.write("hj")
