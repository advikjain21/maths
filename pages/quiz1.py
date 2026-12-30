import streamlit as st

st.header("Volume")

st.sidebar.divider()
st.sidebar.subheader("Chapter Sections")
category = st.sidebar.radio(
    "Choose Category:",
    ["Explanation", "Examples", "Quiz"],
    key="volume_category_radio",
)

if category == "Explanation":
  st.subheader("Explanation")
  st.write(
      "Volume is the amount of 3D space occupied by a solid object. "
      "For a cuboid, Volume = Length × Breadth × Height."
  )

elif category == "Examples":
  st.subheader("Examples")
  st.write(
      "Find the volume of a cuboid with Length = 5 cm, Breadth = 4 cm, and Height = 3 cm."
  )
  st.write("Volume = 5 × 4 × 3 = 60 cubic cm (cm³).")

elif category == "Quiz":
  st.subheader("Quiz")
  st.write("**Question 1: What is the volume of a cube with side 2 cm?**")

  opt1 = st.checkbox("6 cm³", key="vol_q1_opt1")
  opt2 = st.checkbox("8 cm³", key="vol_q1_opt2")
  opt3 = st.checkbox("4 cm³", key="vol_q1_opt3")
  opt4 = st.checkbox("12 cm³", key="vol_q1_opt4")

  if st.button("Check Answer", key="vol_q1_btn"):
    if opt2 and not opt1 and not opt3 and not opt4:
      st.success("Correct! Volume of a cube = 2 × 2 × 2 = 8 cm³.")
    else:
      st.error("Incorrect. Try again! (Hint: Multiply side × side × side)")
CP and SP first)")
