import streamlit as st

st.header("Factors and Multiples")

st.sidebar.divider()
st.sidebar.subheader("Chapter Sections")
category = st.sidebar.radio(
    "Choose Category:",
    ["Explanation", "Examples", "Quiz"],
    key="factors_category_radio",
)

if category == "Explanation":
  st.subheader("Explanation")
  st.write("A factor divides a number completely without leaving a remainder.")

elif category == "Examples":
  st.subheader("Examples")
  st.write("Factors of 12 are: 1, 2, 3, 4, 6, and 12.")

elif category == "Quiz":
  st.subheader("Quiz")
  st.write("Question 1: What are the factors of 8?")
