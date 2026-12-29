import streamlit as st

st.header("Profit and Loss")

st.sidebar.title("Filters")

category = st.sidebar.selectbox(
    "Choose Category",
    ["Explanation", "Examples", "Quiz"]
)

st.write("Selected:", category)
