import streamlit as st

st.header("Factors and Multiples")

# Sidebar or main dropdown to switch between Explanation, Examples, and Quiz
category = st.selectbox(
    "Choose Section:", ["Explanation", "Examples", "Quiz"]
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
