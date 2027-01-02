import streamlit as st
import streamlit.components.v1 as components

st.header("📤 Volume")

st.sidebar.divider()
st.sidebar.subheader("Chapter Sections")
category = st.sidebar.radio(
    "Choose Category:",
    ["Explanation", "Examples", "Quiz", "Game"],
    key="volume_category_radio",
)

if category == "Explanation":
  st.subheader("1. What is Volume?")
  st.write(
      "**Volume** is the amount of 3D space occupied by a solid object or the"
      " capacity of a container."
  )
  st.write(
      "- Volume is always measured in **cubic units** such as **cubic"
      " centimetres (cm³)** or **cubic metres (m³)**."
  )
  st.write(
      "- Liquid capacity is measured in **litres (L)** and **millilitres"
      " (mL)**, where **1 L = 1,000 mL = 1,000 cm³**."
  )

  st.subheader("2. Volume of a Cuboid")
  st.write(
      "A **cuboid** is a box-shaped solid with length, breadth (width), and"
      " height (e.g., a brick, matchbox, or book)."
  )
  st.write("- **Formula:** `Volume of Cuboid = Length × Breadth × Height`")

  st.subheader("3. Volume of a Cube")
  st.write(
      "A **cube** is a special cuboid where all edges (sides) are equal in"
      " length (e.g., a dice or Rubik's cube)."
  )
  st.write("- **Formula:** `Volume of Cube = Side × Side × Side`")

  st.subheader("4. Finding a Missing Dimension")
  st.write("When the volume and two sides of a cuboid are given:")
  st.write("- `Height = Volume ÷ (Length × Breadth)`")
  st.write("- `Breadth = Volume ÷ (Length × Height)`")
  st.write("- `Length = Volume ÷ (Breadth × Height)`")

elif category == "Examples":
  st.subheader("Examples")

  st.write("**1. Volume of a Cuboid:**")
  st.write(
      "Find the volume of a box with Length = 6 cm, Breadth = 4 cm, and Height"
      " = 3 cm."
  )
  st.write("- Volume = 6 × 4 × 3 = **72 cm³**")

  st.write("**2. Volume of a Cube:**")
  st.write("Find the volume of a cube whose side is 5 m.")
  st.write("- Volume = 5 × 5 × 5 = **125 m³**")

  st.write("**3. Finding Missing Height:**")
  st.write(
      "The volume of a cuboid is 120 cm³. If its length is 6 cm and breadth is"
      " 5 cm, find its height."
  )
  st.write("- Height = 120 ÷ (6 × 5) = 120 ÷ 30 = **4 cm**")

elif category == "Quiz":
  st.subheader("Quiz: Volume")

  st.write("**Question 1: What is the volume of a cube with side 2 cm?**")
  q1_opt1 = st.checkbox("6 cm³", key="vol_q1_opt1")
  q1_opt2 = st.checkbox("8 cm³", key="vol_q1_opt2")
  q1_opt3 = st.checkbox("4 cm³", key="vol_q1_opt3")
  q1_opt4 = st.checkbox("12 cm³", key="vol_q1_opt4")

  st.divider()

  st.write("**Question 2: What is the standard unit for measuring volume?**")
  q2_opt1 = st.checkbox("Square centimetre (cm²)", key="vol_q2_opt1")
  q2_opt2 = st.checkbox("Centimetre (cm)", key="vol_q2_opt2")
  q2_opt3 = st.checkbox("Cubic centimetre (cm³)", key="vol_q2_opt3")
  q2_opt4 = st.checkbox("Kilogram (kg)", key="vol_q2_opt4")

  st.divider()

  st.write(
      "**Question 3: Find the volume of a cuboid with Length = 5 cm, Breadth ="
      " 3 cm, and Height = 2 cm.**"
  )
  q3_opt1 = st.checkbox("10 cm³", key="vol_q3_opt1")
  q3_opt2 = st.checkbox("25 cm³", key="vol_q3_opt2")
  q3_opt3 = st.checkbox("30 cm³", key="vol_q3_opt3")
  q3_opt4 = st.checkbox("15 cm³", key="vol_q3_opt4")

  st.divider()

  if st.button("Check Answers", key="vol_quiz_btn"):
    score = 0
    if q1_opt2 and not q1_opt1 and not q1_opt3 and not q1_opt4:
      st.success("Question 1: Correct! 2 × 2 × 2 = 8 cm³.")
      score += 1
    else:
      st.error("Question 1: Incorrect. Volume = 2 × 2 × 2 = 8 cm³.")

    if q2_opt3 and not q2_opt1 and not q2_opt2 and not q2_opt4:
      st.success("Question 2: Correct! Volume is measured in cubic units (cm³).")
      score += 1
    else:
      st.error("Question 2: Incorrect. Cubic centimetre (cm³) is the unit of volume.")

    if q3_opt3 and not q3_opt1 and not q3_opt2 and not q3_opt4:
      st.success("Question 3: Correct! 5 × 3 × 2 = 30 cm³.")
      score += 1
    else:
      st.error("Question 3: Incorrect. Volume = 5 × 3 × 2 = 30 cm³.")

    st.info(f"**Your Final Score: {score} / 3**")

elif category == "Game":
  v_game = st.radio(
      "Select Volume Arcade Game:",
      [
          "🎮 Volume Builder Arcade",
          "📦 Object & Shape Volume Challenge",
          "▦ Volume Tambola Game",
      ],
      horizontal=True,
      key="vol_game_selector",
  )

  if v_game == "🎮 Volume Builder Arcade":
    with open("vol_game.html", "r", encoding="utf-8") as f:
      components.html(f.read(), height=540)

  elif v_game == "📦 Object & Shape Volume Challenge":
    with open("vol_retro.html", "r", encoding="utf-8") as f:
      components.html(f.read(), height=620)

  elif "Volume Tambola Game" in v_game:
    st.subheader("▦ Volume — Tambola Game")
    with open("volume_tambola.html", "r", encoding="utf-8") as f:
      components.html(f.read(), height=680, scrolling=True)
