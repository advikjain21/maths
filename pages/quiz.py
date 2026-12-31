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
  st.subheader("1. Important Terms")
  st.write(
      "- **Cost Price (CP):** The price at which an item is bought by a"
      " shopkeeper or buyer."
  )
  st.write(
      "- **Selling Price (SP):** The price at which an item is sold to a"
      " customer."
  )
  st.write(
      "- **Overhead Expenses:** Extra money spent on transport, repairs, or"
      " labour after buying an item. Overhead expenses are always added to the"
      " Cost Price (`Total CP = Buying Price + Overhead Expenses`)."
  )

  st.subheader("2. Profit (Gain)")
  st.write(
      "When the **Selling Price is greater than the Cost Price (`SP > CP`)**,"
      " there is a **Profit**."
  )
  st.write("- `Profit = SP - CP`")
  st.write("- `SP = CP + Profit`")
  st.write("- `CP = SP - Profit`")

  st.subheader("3. Loss")
  st.write(
      "When the **Cost Price is greater than the Selling Price (`CP > SP`)**,"
      " there is a **Loss**."
  )
  st.write("- `Loss = CP - SP`")
  st.write("- `SP = CP - Loss`")
  st.write("- `CP = SP + Loss`")

  st.subheader("4. No Profit, No Loss")
  st.write(
      "When **Cost Price equals Selling Price (`CP = SP`)**, there is neither"
      " profit nor loss."
  )

elif category == "Examples":
  st.subheader("Examples")

  st.write("**1. Finding Profit:**")
  st.write("A school bag is bought for ₹350 (CP) and sold for ₹420 (SP).")
  st.write("- Since SP > CP, Profit = ₹420 - ₹350 = **₹70**")

  st.write("**2. Finding Loss:**")
  st.write("A toy car is bought for ₹250 (CP) and sold for ₹215 (SP).")
  st.write("- Since CP > SP, Loss = ₹250 - ₹215 = **₹35**")

  st.write("**3. Example with Overhead Expenses:**")
  st.write(
      "Rohan bought an old bicycle for ₹1,200 and spent ₹300 on its repair. He"
      " then sold it for ₹1,700."
  )
  st.write("- Total CP = ₹1,200 + ₹300 = ₹1,500")
  st.write("- Since SP (₹1,700) > Total CP (₹1,500), Profit = ₹1,700 - ₹1,500 = **₹200**")

elif category == "Quiz":
  st.subheader("Quiz: Profit and Loss")

  # Question 1
  st.write(
      "**Question 1: If Cost Price (CP) = ₹200 and Selling Price (SP) = ₹175,"
      " what is the result?**"
  )
  q1_opt1 = st.checkbox("Profit of ₹25", key="pl_q1_opt1")
  q1_opt2 = st.checkbox("Loss of ₹25", key="pl_q1_opt2")
  q1_opt3 = st.checkbox("Profit of ₹375", key="pl_q1_opt3")
  q1_opt4 = st.checkbox("No Profit, No Loss", key="pl_q1_opt4")

  st.divider()

  # Question 2
  st.write("**Question 2: When does a shopkeeper make a Profit?**")
  q2_opt1 = st.checkbox("When CP > SP", key="pl_q2_opt1")
  q2_opt2 = st.checkbox("When SP > CP", key="pl_q2_opt2")
  q2_opt3 = st.checkbox("When CP = SP", key="pl_q2_opt3")
  q2_opt4 = st.checkbox("When SP = 0", key="pl_q2_opt4")

  st.divider()

  # Question 3
  st.write(
      "**Question 3: A watch was bought for ₹500 and sold for ₹620. Find the"
      " Profit.**"
  )
  q3_opt1 = st.checkbox("₹100", key="pl_q3_opt1")
  q3_opt2 = st.checkbox("₹120", key="pl_q3_opt2")
  q3_opt3 = st.checkbox("₹1,120", key="pl_q3_opt3")
  q3_opt4 = st.checkbox("₹80", key="pl_q3_opt4")

  st.divider()

  # Question 4
  st.write("**Question 4: Which formulas are correct? (Select all that apply)**")
  q4_opt1 = st.checkbox("Profit = SP - CP", key="pl_q4_opt1")
  q4_opt2 = st.checkbox("Loss = SP - CP", key="pl_q4_opt2")
  q4_opt3 = st.checkbox("Loss = CP - SP", key="pl_q4_opt3")
  q4_opt4 = st.checkbox("Profit = CP + SP", key="pl_q4_opt4")

  st.divider()

  # Question 5
  st.write(
      "**Question 5: A book costs ₹180 (CP) and was sold at a profit of ₹40."
      " What is its Selling Price (SP)?**"
  )
  q5_opt1 = st.checkbox("₹140", key="pl_q5_opt1")
  q5_opt2 = st.checkbox("₹200", key="pl_q5_opt2")
  q5_opt3 = st.checkbox("₹220", key="pl_q5_opt3")
  q5_opt4 = st.checkbox("₹240", key="pl_q5_opt4")

  st.divider()

  # Question 6
  st.write(
      "**Question 6: A chair was sold for ₹450 at a loss of ₹50. What was its"
      " Cost Price (CP)?**"
  )
  q6_opt1 = st.checkbox("₹400", key="pl_q6_opt1")
  q6_opt2 = st.checkbox("₹450", key="pl_q6_opt2")
  q6_opt3 = st.checkbox("₹500", key="pl_q6_opt3")
  q6_opt4 = st.checkbox("₹550", key="pl_q6_opt4")

  st.divider()

  # Question 7
  st.write(
      "**Question 7: A fruit seller bought apples for ₹300 and sold all of"
      " them for ₹300. What happened?**"
  )
  q7_opt1 = st.checkbox("Profit of ₹300", key="pl_q7_opt1")
  q7_opt2 = st.checkbox("Loss of ₹300", key="pl_q7_opt2")
  q7_opt3 = st.checkbox("No Profit, No Loss", key="pl_q7_opt3")
  q7_opt4 = st.checkbox("Profit of ₹600", key="pl_q7_opt4")

  st.divider()

  # Question 8
  st.write(
      "**Question 8: Meera bought a table for ₹800 and spent ₹100 on"
      " transport. What is her Total Cost Price?**"
  )
  q8_opt1 = st.checkbox("₹700", key="pl_q8_opt1")
  q8_opt2 = st.checkbox("₹800", key="pl_q8_opt2")
  q8_opt3 = st.checkbox("₹900", key="pl_q8_opt3")
  q8_opt4 = st.checkbox("₹1,000", key="pl_q8_opt4")

  st.divider()

  # Question 9
  st.write(
      "**Question 9: If Total CP = ₹900 and SP = ₹1,050, how much profit did"
      " Meera make?**"
  )
  q9_opt1 = st.checkbox("₹100", key="pl_q9_opt1")
  q9_opt2 = st.checkbox("₹150", key="pl_q9_opt2")
  q9_opt3 = st.checkbox("₹250", key="pl_q9_opt3")
  q9_opt4 = st.checkbox("₹50", key="pl_q9_opt4")

  st.divider()

  if st.button("Check Answers", key="pl_quiz_btn"):
    score = 0

    if q1_opt2 and not q1_opt1 and not q1_opt3 and not q1_opt4:
      st.success("Question 1: Correct! CP (₹200) > SP (₹175), so Loss = ₹25.")
      score += 1
    else:
      st.error("Question 1: Incorrect. Loss = ₹200 - ₹175 = ₹25.")

    if q2_opt2 and not q2_opt1 and not q2_opt3 and not q2_opt4:
      st.success("Question 2: Correct! Profit happens when SP > CP.")
      score += 1
    else:
      st.error("Question 2: Incorrect. A profit occurs when Selling Price (SP) > Cost Price (CP).")

    if q3_opt2 and not q3_opt1 and not q3_opt3 and not q3_opt4:
      st.success("Question 3: Correct! ₹620 - ₹500 = ₹120.")
      score += 1
    else:
      st.error("Question 3: Incorrect. Profit = ₹620 - ₹500 = ₹120.")

    if q4_opt1 and q4_opt3 and not q4_opt2 and not q4_opt4:
      st.success("Question 4: Correct! Profit = SP - CP and Loss = CP - SP.")
      score += 1
    else:
      st.error("Question 4: Incorrect. The correct formulas are Profit = SP - CP and Loss = CP - SP.")

    if q5_opt3 and not q5_opt1 and not q5_opt2 and not q5_opt4:
      st.success("Question 5: Correct! SP = ₹180 + ₹40 = ₹220.")
      score += 1
    else:
      st.error("Question 5: Incorrect. SP = CP + Profit = ₹180 + ₹40 = ₹220.")

    if q6_opt3 and not q6_opt1 and not q6_opt2 and not q6_opt4:
      st.success("Question 6: Correct! CP = ₹450 + ₹50 = ₹500.")
      score += 1
    else:
      st.error("Question 6: Incorrect. CP = SP + Loss = ₹450 + ₹50 = ₹500.")

    if q7_opt3 and not q7_opt1 and not q7_opt2 and not q7_opt4:
      st.success("Question 7: Correct! Since CP = SP, there is No Profit, No Loss.")
      score += 1
    else:
      st.error("Question 7: Incorrect. When CP = SP, there is No Profit, No Loss.")

    if q8_opt3 and not q8_opt1 and not q8_opt2 and not q8_opt4:
      st.success("Question 8: Correct! Total CP = ₹800 + ₹100 = ₹900.")
      score += 1
    else:
      st.error("Question 8: Incorrect. Overhead expenses are added to CP: ₹800 + ₹100 = ₹900.")

    if q9_opt2 and not q9_opt1 and not q9_opt3 and not q9_opt4:
      st.success("Question 9: Correct! ₹1,050 - ₹900 = ₹150.")
      score += 1
    else:
      st.error("Question 9: Incorrect. Profit = ₹1,050 - ₹900 = ₹150.")

    st.info(f"**Your Final Score: {score} / 9**")
elif category == "Game":
  pl_game = st.radio(
      "Select Profit & Loss Arcade Game:",
      ["🎮 Profit & Loss Builder Arcade", "🕹️ Profit & Loss 1985 (Retro)"],
      horizontal=True,
      key="pl_game_selector",
  )
  if pl_game == "🎮 Profit & Loss Builder Arcade":
    with open("pl_game.html", "r", encoding="utf-8") as f:
      components.html(f.read(), height=540)
  else:
    with open("pl_retro.html", "r", encoding="utf-8") as f:
      components.html(f.read(), height=500)

