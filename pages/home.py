import streamlit as st
import streamlit.components.v1 as components

st.header("🔢 Factors and Multiples")

st.sidebar.divider()
st.sidebar.subheader("Chapter Sections")
category = st.sidebar.radio(
    "Choose Category:",
    ["Explanation", "Examples", "Quiz", "Game"],
    key="factors_category_radio",
)

if category == "Explanation":
  st.subheader("1. Factors")
  st.write(
      "A **factor** is a number that divides another number completely without"
      " leaving any remainder."
  )
  st.write("- **1** is a factor of every number.")
  st.write("- Every number is a factor of itself.")

  st.subheader("2. Multiples")
  st.write(
      "A **multiple** is the product obtained when a number is multiplied by a"
      " counting number (1, 2, 3, 4, ...)."
  )
  st.write("- Every number is a multiple of itself.")
  st.write(
      "- A number has **unlimited (infinite)** multiples, and every multiple"
      " is greater than or equal to the number itself."
  )

  st.subheader("3. Prime and Composite Numbers")
  st.write(
      "- **Prime Numbers:** Numbers greater than 1 that have **only two"
      " factors**—1 and the number itself (e.g., 2, 3, 5, 7, 11, 13)."
  )
  st.write(
      "- **Composite Numbers:** Numbers greater than 1 that have **more than"
      " two factors** (e.g., 4, 6, 8, 9, 10, 12)."
  )
  st.write(
      "- **Special Note:** **1** is neither prime nor composite. **2** is the"
      " smallest and only even prime number."
  )
  st.write(
      "- **Twin Primes:** Two prime numbers with a difference of 2 (e.g., 3"
      " and 5, 5 and 7, 11 and 13)."
  )
  st.write(
      "- **Co-prime Numbers:** Two numbers that have **only 1** as their common"
      " factor (e.g., 4 and 9, 8 and 15)."
  )

  st.subheader("4. HCF and LCM")
  st.write(
      "- **HCF (Highest Common Factor):** The greatest number that divides two"
      " or more given numbers completely without leaving a remainder."
  )
  st.write(
      "- **LCM (Lowest Common Multiple):** The smallest common multiple of two"
      " or more given numbers."
  )

  st.subheader("5. Rules of Divisibility")
  st.write(
      "- **Divisible by 2:** The last digit is even (0, 2, 4, 6, or 8). *Example:"
      " 48, 130*"
  )
  st.write(
      "- **Divisible by 3:** The sum of all digits is divisible by 3. *Example:"
      " 123 (1 + 2 + 3 = 6, divisible by 3)*"
  )
  st.write(
      "- **Divisible by 4:** The number formed by the last two digits is"
      " divisible by 4. *Example: 516 (16 is divisible by 4)*"
  )
  st.write(
      "- **Divisible by 5:** The last digit is either **0 or 5**. *Example: 75,"
      " 240*"
  )
  st.write(
      "- **Divisible by 6:** The number is divisible by **both 2 and 3**."
      " *Example: 18, 42*"
  )
  st.write(
      "- **Divisible by 8:** The number formed by the last three digits is"
      " divisible by 8. *Example: 3,120 (120 is divisible by 8)*"
  )
  st.write(
      "- **Divisible by 9:** The sum of all digits is divisible by 9. *Example:"
      " 729 (7 + 2 + 9 = 18, divisible by 9)*"
  )
  st.write("- **Divisible by 10:** The last digit is **0**. *Example: 90, 450*")

elif category == "Examples":
  st.subheader("Examples")
  st.write("**1. Factors & Multiples:**")
  st.write("- Factors of 12: 1, 2, 3, 4, 6, 12")
  st.write("- First five multiples of 6: 6, 12, 18, 24, 30")

  st.write("**2. HCF & LCM of 12 and 18:**")
  st.write("- Common factors of 12 and 18: 1, 2, 3, 6 → **HCF = 6**")
  st.write(
      "- Multiples of 12 (12, 24, 36...) and 18 (18, 36...) → **LCM = 36**"
  )

  st.write("**3. Divisibility Check for 234:**")
  st.write(
      "- Ends in 4 (even) → Divisible by 2. Sum of digits = 2 + 3 + 4 = 9 →"
      " Divisible by 3 and 9. Since it is divisible by both 2 and 3, it is also"
      " divisible by 6."
  )

elif category == "Quiz":
  st.subheader("Quiz: Factors and Multiples")

  st.write("**Question 1: Which of the following are factors of 8? (Select all that apply)**")
  q1_opt1 = st.checkbox("2", key="fm_q1_opt1")
  q1_opt2 = st.checkbox("3", key="fm_q1_opt2")
  q1_opt3 = st.checkbox("4", key="fm_q1_opt3")
  q1_opt4 = st.checkbox("5", key="fm_q1_opt4")

  st.divider()

  st.write("**Question 2: Which of the following is a prime number?**")
  q2_opt1 = st.checkbox("1", key="fm_q2_opt1")
  q2_opt2 = st.checkbox("2", key="fm_q2_opt2")
  q2_opt3 = st.checkbox("9", key="fm_q2_opt3")
  q2_opt4 = st.checkbox("15", key="fm_q2_opt4")

  st.divider()

  st.write("**Question 3: Which number is divisible by both 2 and 3 (i.e., divisible by 6)?**")
  q3_opt1 = st.checkbox("14", key="fm_q3_opt1")
  q3_opt2 = st.checkbox("18", key="fm_q3_opt2")
  q3_opt3 = st.checkbox("21", key="fm_q3_opt3")
  q3_opt4 = st.checkbox("25", key="fm_q3_opt4")

  st.divider()

  st.write("**Question 4: Which of the following are multiples of 7? (Select all that apply)**")
  q4_opt1 = st.checkbox("14", key="fm_q4_opt1")
  q4_opt2 = st.checkbox("22", key="fm_q4_opt2")
  q4_opt3 = st.checkbox("28", key="fm_q4_opt3")
  q4_opt4 = st.checkbox("36", key="fm_q4_opt4")

  st.divider()

  st.write("**Question 5: Which pair of numbers is a Twin Prime pair?**")
  q5_opt1 = st.checkbox("2 and 3", key="fm_q5_opt1")
  q5_opt2 = st.checkbox("5 and 7", key="fm_q5_opt2")
  q5_opt3 = st.checkbox("7 and 11", key="fm_q5_opt3")
  q5_opt4 = st.checkbox("9 and 11", key="fm_q5_opt4")

  st.divider()

  st.write("**Question 6: Which pair of numbers is Co-prime (has only 1 as a common factor)?**")
  q6_opt1 = st.checkbox("4 and 6", key="fm_q6_opt1")
  q6_opt2 = st.checkbox("6 and 9", key="fm_q6_opt2")
  q6_opt3 = st.checkbox("8 and 15", key="fm_q6_opt3")
  q6_opt4 = st.checkbox("10 and 12", key="fm_q6_opt4")

  st.divider()

  st.write("**Question 7: What is the HCF (Highest Common Factor) of 16 and 24?**")
  q7_opt1 = st.checkbox("4", key="fm_q7_opt1")
  q7_opt2 = st.checkbox("6", key="fm_q7_opt2")
  q7_opt3 = st.checkbox("8", key="fm_q7_opt3")
  q7_opt4 = st.checkbox("12", key="fm_q7_opt4")

  st.divider()

  st.write("**Question 8: What is the LCM (Lowest Common Multiple) of 4 and 6?**")
  q8_opt1 = st.checkbox("10", key="fm_q8_opt1")
  q8_opt2 = st.checkbox("12", key="fm_q8_opt2")
  q8_opt3 = st.checkbox("18", key="fm_q8_opt3")
  q8_opt4 = st.checkbox("24", key="fm_q8_opt4")

  st.divider()

  st.write("**Question 9: Which number is divisible by 9?**")
  q9_opt1 = st.checkbox("235", key="fm_q9_opt1")
  q9_opt2 = st.checkbox("342", key="fm_q9_opt2")
  q9_opt3 = st.checkbox("412", key="fm_q9_opt3")
  q9_opt4 = st.checkbox("514", key="fm_q9_opt4")

  st.divider()

  if st.button("Check Answers", key="fm_quiz_btn"):
    score = 0

    if q1_opt1 and q1_opt3 and not q1_opt2 and not q1_opt4:
      st.success("Question 1: Correct! 2 and 4 are factors of 8.")
      score += 1
    else:
      st.error("Question 1: Incorrect. Factors of 8 are 1, 2, 4, and 8.")

    if q2_opt2 and not q2_opt1 and not q2_opt3 and not q2_opt4:
      st.success("Question 2: Correct! 2 is the smallest and only even prime number.")
      score += 1
    else:
      st.error("Question 2: Incorrect. 2 is the correct prime number (1 is neither prime nor composite).")

    if q3_opt2 and not q3_opt1 and not q3_opt3 and not q3_opt4:
      st.success("Question 3: Correct! 18 is divisible by both 2 and 3.")
      score += 1
    else:
      st.error("Question 3: Incorrect. 18 is divisible by both 2 and 3.")

    if q4_opt1 and q4_opt3 and not q4_opt2 and not q4_opt4:
      st.success("Question 4: Correct! 14 (7×2) and 28 (7×4) are multiples of 7.")
      score += 1
    else:
      st.error("Question 4: Incorrect. 14 and 28 are the multiples of 7.")

    if q5_opt2 and not q5_opt1 and not q5_opt3 and not q5_opt4:
      st.success("Question 5: Correct! 5 and 7 are prime numbers with a difference of 2.")
      score += 1
    else:
      st.error("Question 5: Incorrect. 5 and 7 are Twin Primes.")

    if q6_opt3 and not q6_opt1 and not q6_opt2 and not q6_opt4:
      st.success("Question 6: Correct! 8 and 15 share only 1 as a common factor.")
      score += 1
    else:
      st.error("Question 6: Incorrect. 8 and 15 are Co-prime numbers.")

    if q7_opt3 and not q7_opt1 and not q7_opt2 and not q7_opt4:
      st.success("Question 7: Correct! The HCF of 16 and 24 is 8.")
      score += 1
    else:
      st.error("Question 7: Incorrect. The HCF of 16 and 24 is 8.")

    if q8_opt2 and not q8_opt1 and not q8_opt3 and not q8_opt4:
      st.success("Question 8: Correct! The LCM of 4 and 6 is 12.")
      score += 1
    else:
      st.error("Question 8: Incorrect. The LCM of 4 and 6 is 12.")

    if q9_opt2 and not q9_opt1 and not q9_opt3 and not q9_opt4:
      st.success("Question 9: Correct! 3 + 4 + 2 = 9, which is divisible by 9.")
      score += 1
    else:
      st.error("Question 9: Incorrect. 342 is divisible by 9 (3 + 4 + 2 = 9).")

    st.info(f"**Your Final Score: {score} / 9**")

elif category == "Game":
  game_choice = st.radio(
      "Select Arcade Game:",
      [
          "🎮 Factor Builder Arcade",
          "🕹️ Factor Catcher 1985 (Retro)",
          "🏎️ Road Multiple Game",
      ],
      horizontal=True,
  )

  if game_choice == "🎮 Factor Builder Arcade":
    st.subheader("🎮 Factor Builder Arcade")
    with open("game.html", "r", encoding="utf-8") as f:
      components.html(f.read(), height=600, scrolling=True)

  elif game_choice == "🕹️ Factor Catcher 1985 (Retro)":
    st.subheader("🕹️ Factor Catcher 1985 (Retro)")
    with open("retro_game.html", "r", encoding="utf-8") as f:
      components.html(f.read(), height=600, scrolling=True)

  elif "Road Multiple Game" in game_choice:
    import base64
    import json
    import urllib.request

    st.subheader("🏎️ Road Multiple Game")

    @st.cache_data(show_spinner="Loading real cars...")
    def get_real_car_images():
      cars = {
          "bugatti.jpg": "Bugatti_Chiron",
          "rolls.jpg": "Rolls-Royce_Phantom_VIII",
          "lambo.jpg": "Lamborghini_Aventador",
          "ferrari.jpg": "Ferrari_SF90_Stradale",
          "porsche.jpg": "Porsche_911",
          "bmw.jpg": "BMW_M4",
      }
      b64_map = {}
      headers = {"User-Agent": "Mozilla/5.0"}
      base_api = "https://" + "en.wikipedia.org/api/rest_v1/page/summary/"
      for filename, wiki_title in cars.items():
        try:
          req = urllib.request.Request(base_api + wiki_title, headers=headers)
          with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode())
            img_url = data["thumbnail"]["source"]
            img_req = urllib.request.Request(img_url, headers=headers)
            with urllib.request.urlopen(img_req, timeout=5) as img_resp:
              b64 = base64.b64encode(img_resp.read()).decode("utf-8")
              b64_map[filename] = f"data:image/jpeg;base64,{b64}"
        except Exception:
          pass
      return b64_map

    with open("road_multiples.html", "r", encoding="utf-8") as f:
      raw_html = f.read()

    for fname, data_uri in get_real_car_images().items():
      raw_html = raw_html.replace(fname, data_uri)

    components.html(raw_html, height=700, scrolling=True)
