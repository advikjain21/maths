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

  # Question 1
  st.write("**Question 1: What is the volume of a cube with side 2 cm?**")
  q1_opt1 = st.checkbox("6 cm³", key="vol_q1_opt1")
  q1_opt2 = st.checkbox("8 cm³", key="vol_q1_opt2")
  q1_opt3 = st.checkbox("4 cm³", key="vol_q1_opt3")
  q1_opt4 = st.checkbox("12 cm³", key="vol_q1_opt4")

  st.divider()

  # Question 2
  st.write("**Question 2: What is the standard unit for measuring volume?**")
  q2_opt1 = st.checkbox("Square centimetre (cm²)", key="vol_q2_opt1")
  q2_opt2 = st.checkbox("Centimetre (cm)", key="vol_q2_opt2")
  q2_opt3 = st.checkbox("Cubic centimetre (cm³)", key="vol_q2_opt3")
  q2_opt4 = st.checkbox("Kilogram (kg)", key="vol_q2_opt4")

  st.divider()

  # Question 3
  st.write(
      "**Question 3: Find the volume of a cuboid with Length = 5 cm, Breadth ="
      " 3 cm, and Height = 2 cm.**"
  )
  q3_opt1 = st.checkbox("10 cm³", key="vol_q3_opt1")
  q3_opt2 = st.checkbox("25 cm³", key="vol_q3_opt2")
  q3_opt3 = st.checkbox("30 cm³", key="vol_q3_opt3")
  q3_opt4 = st.checkbox("15 cm³", key="vol_q3_opt4")

  st.divider()

  # Question 4
  st.write("**Question 4: Which of the following objects has the shape of a cube? (Select all that apply)**")
  q4_opt1 = st.checkbox("A standard playing dice", key="vol_q4_opt1")
  q4_opt2 = st.checkbox("A shoebox", key="vol_q4_opt2")
  q4_opt3 = st.checkbox("A Rubik's cube", key="vol_q4_opt3")
  q4_opt4 = st.checkbox("A pencil", key="vol_q4_opt4")

  st.divider()

  # Question 5
  st.write("**Question 5: What is the volume of a cube of side 4 m?**")
  q5_opt1 = st.checkbox("16 m³", key="vol_q5_opt1")
  q5_opt2 = st.checkbox("48 m³", key="vol_q5_opt2")
  q5_opt3 = st.checkbox("64 m³", key="vol_q5_opt3")
  q5_opt4 = st.checkbox("12 m³", key="vol_q5_opt4")

  st.divider()

  # Question 6
  st.write("**Question 6: How many cubic centimetres (cm³) are equal to 1 Litre?**")
  q6_opt1 = st.checkbox("100 cm³", key="vol_q6_opt1")
  q6_opt2 = st.checkbox("500 cm³", key="vol_q6_opt2")
  q6_opt3 = st.checkbox("1,000 cm³", key="vol_q6_opt3")
  q6_opt4 = st.checkbox("10,000 cm³", key="vol_q6_opt4")

  st.divider()

  # Question 7
  st.write(
      "**Question 7: A cuboid has a volume of 60 cm³. If its length is 5 cm and"
      " breadth is 4 cm, what is its height?**"
  )
  q7_opt1 = st.checkbox("2 cm", key="vol_q7_opt1")
  q7_opt2 = st.checkbox("3 cm", key="vol_q7_opt2")
  q7_opt3 = st.checkbox("4 cm", key="vol_q7_opt3")
  q7_opt4 = st.checkbox("5 cm", key="vol_q7_opt4")

  st.divider()

  # Question 8
  st.write(
      "**Question 8: If you stack 10 unit cubes (each of volume 1 cm³) together,"
      " what is the total volume?**"
  )
  q8_opt1 = st.checkbox("1 cm³", key="vol_q8_opt1")
  q8_opt2 = st.checkbox("10 cm³", key="vol_q8_opt2")
  q8_opt3 = st.checkbox("100 cm³", key="vol_q8_opt3")
  q8_opt4 = st.checkbox("1,000 cm³", key="vol_q8_opt4")

  st.divider()

  # Question 9
  st.write(
      "**Question 9: Which cuboid has a greater volume: Box A (4 cm × 3 cm × 2"
      " cm) or Box B (5 cm × 2 cm × 2 cm)?**"
  )
  q9_opt1 = st.checkbox("Box A (24 cm³)", key="vol_q9_opt1")
  q9_opt2 = st.checkbox("Box B (20 cm³)", key="vol_q9_opt2")
  q9_opt3 = st.checkbox("Both have the same volume", key="vol_q9_opt3")
  q9_opt4 = st.checkbox("Cannot be determined", key="vol_q9_opt4")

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

    if q4_opt1 and q4_opt3 and not q4_opt2 and not q4_opt4:
      st.success("Question 4: Correct! Both a dice and a Rubik's cube are cubes.")
      score += 1
    else:
      st.error("Question 4: Incorrect. A playing dice and a Rubik's cube are both cubes.")

    if q5_opt3 and not q5_opt1 and not q5_opt2 and not q5_opt4:
      st.success("Question 5: Correct! 4 × 4 × 4 = 64 m³.")
      score += 1
    else:
      st.error("Question 5: Incorrect. Volume = 4 × 4 × 4 = 64 m³.")

    if q6_opt3 and not q6_opt1 and not q6_opt2 and not q6_opt4:
      st.success("Question 6: Correct! 1 Litre = 1,000 cm³.")
      score += 1
    else:
      st.error("Question 6: Incorrect. 1 Litre is equal to 1,000 cm³.")

    if q7_opt2 and not q7_opt1 and not q7_opt3 and not q7_opt4:
      st.success("Question 7: Correct! 60 ÷ (5 × 4) = 3 cm.")
      score += 1
    else:
      st.error("Question 7: Incorrect. Height = 60 ÷ 20 = 3 cm.")

    if q8_opt2 and not q8_opt1 and not q8_opt3 and not q8_opt4:
      st.success("Question 8: Correct! 10 cubes × 1 cm³ = 10 cm³.")
      score += 1
    else:
      st.error("Question 8: Incorrect. The total volume is 10 cm³.")
elif category == "Game":
  v_game = st.radio(
      "Select Volume Arcade Game:",
      ["🎮 Volume Builder Arcade", "🕹️ Volume Catcher 1985 (Retro)"],
      horizontal=True,
      key="vol_game_selector",
  )
  if v_game == "🎮 Volume Builder Arcade":
    with open("vol_game.html", "r", encoding="utf-8") as f:
      components.html(f.read(), height=540)
  else:
    with open("vol_retro.html", "r", encoding="utf-8") as f:
      components.html(f.read(), height=500

    if q9_opt1 and not q9_opt2 and not q9_opt3 and not q9_opt4:
      st.success("Question 9: Correct! Box A (24 cm³) > Box B (20 cm³).")
      score += 1
    else:
      st.error("Question 9: Incorrect. Box A has a greater volume (24 cm³ vs 20 cm³).")

    st.info(f"**Your Final Score: {score} / 9**")
