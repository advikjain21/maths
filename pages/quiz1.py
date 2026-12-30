import streamlit as st

st.header("Profit and Loss")

st.sidebar.divider()
st.sidebar.subheader("Chapter Sections")
category = st.sidebar.radio(
    "Choose Category:",
    ["Explanation", "Examples", "Quiz"],
    key="pl_category_radio",
)

if category == "Explanation":
  st.subheader("Explanation")
  st.write(
      "When Selling Price (SP) is greater than Cost Price (CP), there is a Profit (Profit = SP - CP). "
      "When Cost Price (CP) is greater than Selling Price (SP), there is a Loss (Loss = CP - SP)."
  )

elif category == "Examples":
  st.subheader("Examples")
  st.write("A book is bought for ₹120 (CP) and sold for ₹150 (SP).")
  st.write("Since SP > CP, Profit = ₹150 - ₹120 = ₹30.")

elif category == "Quiz":
  st.subheader("Quiz")
  st.write(
      "**Question 1: If Cost Price (CP) = ₹200 and Selling Price (SP) = ₹175, what is the result?**"
  )

  opt1 = st.checkbox("Profit of ₹25", key="pl_q1_opt1")
  opt2 = st.checkbox("Loss of ₹25", key="pl_q1_opt2")
  opt3 = st.checkbox("Profit of ₹375", key="pl_q1_opt3")
  opt4 = st.checkbox("No Profit, No Loss", key="pl_q1_opt4")

  if st.button("Check Answer", key="pl_q1_btn"):
    if opt2 and not opt1 and not opt3 and not opt4:
      st.success("Correct! Since CP > SP, Loss = ₹200 - ₹175 = ₹25.")
    else:
      st.error("Incorrect. Try again! (Hint: Compare CP and SP first)")
