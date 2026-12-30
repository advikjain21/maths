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
  st.write("**Question 1: Which of the following are factors of 8?**")

  opt1 = st.checkbox("2", key="fm_q1_opt1")
  opt2 = st.checkbox("3", key="fm_q1_opt2")
  opt3 = st.checkbox("4", key="fm_q1_opt3")
  opt4 = st.checkbox("5", key="fm_q1_opt4")

  if st.button("Check Answer", key="fm_q1_btn"):
    if opt1 and opt3 and not opt2 and not opt4:
      st.success("Correct! 2 and 4 are factors of 8.")
    else:
      st.error("Incorrect. Try again! (Hint: Factors of 8 are 1, 2, 4, and 8)")
