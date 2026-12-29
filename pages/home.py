import streamlit as st

st.header("factors and multiples")

st.sidebar.title("Filters")

category = st.sidebar.selectbox(
    "Choose Category",
    ["Explanation", "Examples", "Quiz"]
)

st.write("Selected:", category)
