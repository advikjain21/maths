import streamlit as st
import streamlit.components.v1 as components

st.header("Factors and Multiples")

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
  st.subheader("🎮 Factor Builder Arcade Game")

  # Streamlit Controls above the game (Mobile & Desktop friendly!)
  c1, c2, c3 = st.columns([2, 1, 1])
  max_levels = c1.selectbox(
      "Number of Levels:", options=[1, 2, 3, 4, 5, 6, 7, 8], index=4, key="fb_max_lvl"
  )
  if "fb_run_id" not in st.session_state:
    st.session_state.fb_run_id = 0
  if "fb_stopped" not in st.session_state:
    st.session_state.fb_stopped = False

  if c2.button("🛑 Stop", key="fb_stop_btn", use_container_width=True):
    st.session_state.fb_stopped = True
    st.rerun()

  if c3.button("🔄 Restart", key="fb_restart_btn", use_container_width=True):
    st.session_state.fb_stopped = False
    st.session_state.fb_run_id += 1
    st.rerun()

  if st.session_state.fb_stopped:
    st.warning("🛑 **Game Stopped.** Tap **🔄 Restart** above to play again!")
  else:
    st.write(
        "Use **Left (←) / Right (→) arrow keys** or **touch/drag** to catch"
        " all factors!"
    )
    game_html = f"""<!DOCTYPE html><html><head><style>
  body {{ margin: 0; display: flex; justify-content: center; background: transparent; font-family: Arial, sans-serif; }}
  canvas {{ border-radius: 14px; box-shadow: 0 6px 18px rgba(0,0,0,0.35); outline: none; max-width: 100%; touch-action: none; }}
</style></head><body>
<canvas id="game" width="760" height="540" tabindex="1" data-run="{st.session_state.fb_run_id}"></canvas>
<script>
  const canvas = document.getElementById("game"), ctx = canvas.getContext("2d");
  canvas.focus();
  const BG_TOP = "#161C2E", PANEL_BG = "#222B45", SLOT_EMPTY = "#344163", SLOT_FOUND = "#2ECC71";
  const BASKET_COLOR = "#3498DB", BASKET_TRIM = "#85C1E9", ORB_COLOR = "#F1C40F", ORB_SHADOW = "#B7950B";
  const WHITE = "#FFFFFF", TEXT_MUTED = "#BDC3C7", GOOD_GREEN = "#2ECC71", BAD_RED = "#E74C3C";
  const MAX_LEVELS = {max_levels};
  const LEVEL_TARGETS =;
  let level = 1, score = 0, lives = 3, won = false, target = 12, usedTargets = [], factors = [], found = new Set(), orbs = [], popups = [], spawnTimer = 0, feedback = "", feedbackColor = WHITE;
  const basket = {{ x: canvas.width / 2 - 75, y: canvas.height - 52, w: 150, h: 34 }}, keys = {{ ArrowLeft: false, ArrowRight: false }};

  function getFactors(n) {{ const res = []; for (let d = 1; d <= n; d++) {{ if (n % d === 0) res.push(d); }} return res; }}
  function startRound() {{
    let available = LEVEL_TARGETS.filter(t => !usedTargets.includes(t));
    if (available.length === 0) {{ usedTargets = []; available = [...LEVEL_TARGETS]; }}
    target = available[Math.floor(Math.random() * available.length)]; usedTargets.push(target);
    factors = getFactors(target); found = new Set(); orbs = []; popups = []; spawnTimer = 0;
    feedback = "Level " + level + " of " + MAX_LEVELS + ": Catch all " + factors.length + " factors of " + target + "!"; feedbackColor = WHITE;
  }}
  function resetGame() {{ level = 1; score = 0; lives = 3; won = false; usedTargets = []; startRound(); }}
  function spawnOrb() {{
    const unfound = factors.filter(f => !found.has(f)), nonFactors = [];
    for (let d = 2; d < target; d++) {{ if (target % d !== 0) nonFactors.push(d); }}
    let val = (unfound.length > 0 && (Math.random() < 0.65 || nonFactors.length === 0)) ? unfound[Math.floor(Math.random() * unfound.length)] : nonFactors[Math.floor(Math.random() * nonFactors.length)];
    orbs.push({{ x: Math.floor(Math.random() * (canvas.width - 120)) + 60, y: 150, r: 24, val: val, speed: 2.2 + Math.random() * 0.8 + (level * 0.15) }});
  }}
  window.addEventListener("keydown", (e) => {{
    if (e.key === "ArrowLeft" || e.key === "ArrowRight") {{ e.preventDefault(); keys[e.key] = true; }}
    if ((e.key === "r" || e.key === "R") && (lives <= 0 || won)) resetGame();
  }});
  window.addEventListener("keyup", (e) => {{ if (e.key === "ArrowLeft" || e.key === "ArrowRight") keys[e.key] = false; }});
  function moveBasket(clientX) {{
    const rect = canvas.getBoundingClientRect(), mouseX = (clientX - rect.left) * (canvas.width / rect.width);
    basket.x = Math.max(20, Math.min(canvas.width - basket.w - 20, mouseX - basket.w / 2));
  }}
  canvas.addEventListener("mousemove", (e) => moveBasket(e.clientX));
  canvas.addEventListener("touchmove", (e) => {{ e.preventDefault(); if (e.touches.length > 0) moveBasket(e.touches[0].clientX); }}, {{ passive: false }});
  canvas.addEventListener("click", () => {{ if (lives <= 0 || won) resetGame(); }});
  canvas.addEventListener("touchstart", (e) => {{ if (lives <= 0 || won) {{ e.preventDefault(); resetGame(); }} else if (e.touches.length > 0) moveBasket(e.touches[0].clientX); }}, {{ passive: false }});

  function update() {{
    if (lives <= 0 || won) return;
    if (keys.ArrowLeft && basket.x > 20) basket.x -= 8;
    if (keys.ArrowRight && basket.x + basket.w < canvas.width - 20) basket.x += 8;
    if (++spawnTimer >= 65) {{ spawnOrb(); spawnTimer = 0; }}
    for (let i = popups.length - 1; i >= 0; i--) {{ popups[i].y -= 1.2; if (--popups[i].timer <= 0) popups.splice(i, 1); }}
    for (let i = orbs.length - 1; i >= 0; i--) {{
      const orb = orbs[i]; orb.y += orb.speed;
      if (orb.x + orb.r > basket.x && orb.x - orb.r < basket.x + basket.w && orb.y + orb.r > basket.y && orb.y - orb.r < basket.y + basket.h) {{
        const val = orb.val, q = Math.floor(target / val), r = target % val;
        if (r === 0) {{
          if (!found.has(val)) {{ found.add(val); score += 10; feedback = "Great! " + val + " × " + q + " = " + target; feedbackColor = GOOD_GREEN; popups.push({{ x: orb.x, y: orb.y - 20, text: "+10", color: GOOD_GREEN, timer: 45 }}); }}
          else {{ score += 2; feedback = "Already found " + val + "! +2 bonus"; feedbackColor = ORB_COLOR; popups.push({{ x: orb.x, y: orb.y - 20, text: "+2", color: ORB_COLOR, timer: 45 }}); }}
        }} else {{ lives -= 1; feedback = "Oops! " + target + " ÷ " + val + " leaves remainder " + r; feedbackColor = BAD_RED; popups.push({{ x: orb.x, y: orb.y - 20, text: "Wrong!", color: BAD_RED, timer: 45 }}); }}
        orbs.splice(i, 1);
        if (found.size === factors.length) {{
          score += 25;
          if (level >= MAX_LEVELS) {{ won = true; }}
          else {{ level += 1; startRound(); feedback = "Level " + level + " of " + MAX_LEVELS + "! Catch factors of " + target + "."; feedbackColor = GOOD_GREEN; }}
        }}
      }} else if (orb.y - orb.r > canvas.height) orbs.splice(i, 1);
    }}
  }}
  function draw() {{
    ctx.fillStyle = BG_TOP; ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = PANEL_BG; ctx.beginPath(); ctx.roundRect(15, 12, canvas.width - 30, 125, 14); ctx.fill();
    ctx.fillStyle = ORB_COLOR; ctx.font = "bold 26px Arial"; ctx.textAlign = "left"; ctx.textBaseline = "alphabetic"; ctx.fillText("Target Number: " + target, 32, 44);
    const hearts = "♥ ".repeat(Math.max(0, lives)) + "♡ ".repeat(Math.max(0, 3 - lives));
    ctx.fillStyle = WHITE; ctx.font = "bold 19px Arial"; ctx.textAlign = "right"; ctx.fillText("Level: " + level + "/" + MAX_LEVELS + "  |  Score: " + score + "  |  " + hearts, canvas.width - 32, 42);
    const slotW = 42, slotH = 32, gap = 8; ctx.fillStyle = TEXT_MUTED; ctx.font = "16px Arial"; ctx.textAlign = "left"; ctx.fillText("Factors Found:", 32, 85);
    factors.forEach((f, idx) => {{
      const rx = 150 + idx * (slotW + gap), isFound = found.has(f);
      ctx.fillStyle = isFound ? SLOT_FOUND : SLOT_EMPTY; ctx.beginPath(); ctx.roundRect(rx, 63, slotW, slotH, 8); ctx.fill();
      ctx.fillStyle = WHITE; ctx.font = "bold 18px Arial"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText(isFound ? f : "?", rx + slotW / 2, 63 + slotH / 2);
    }});
    ctx.fillStyle = feedbackColor; ctx.font = "16px Arial"; ctx.textAlign = "left"; ctx.textBaseline = "alphabetic"; ctx.fillText(feedback, 32, 120);
    if (lives > 0 && !won) {{
      orbs.forEach(orb => {{
        ctx.fillStyle = ORB_SHADOW; ctx.beginPath(); ctx.arc(orb.x, orb.y + 4, orb.r, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = ORB_COLOR; ctx.beginPath(); ctx.arc(orb.x, orb.y, orb.r, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = BG_TOP; ctx.font = "bold 22px Arial"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText(orb.val, orb.x, orb.y);
      }});
      ctx.fillStyle = BASKET_COLOR; ctx.beginPath(); ctx.roundRect(basket.x, basket.y, basket.w, basket.h, 12); ctx.fill();
      ctx.strokeStyle = BASKET_TRIM; ctx.lineWidth = 3; ctx.stroke();
      ctx.fillStyle = WHITE; ctx.font = "bold 15px Arial"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText("CATCH FACTORS", basket.x + basket.w / 2, basket.y + basket.h / 2);
      popups.forEach(p => {{ ctx.fillStyle = p.color; ctx.font = "bold 20px Arial"; ctx.textAlign = "center"; ctx.fillText(p.text, p.x, p.y); }});
    }} else {{
      ctx.fillStyle = "rgba(15, 20, 35, 0.88)"; ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = won ? GOOD_GREEN : BAD_RED; ctx.font = "bold 30px Arial"; ctx.textAlign = "center";
      ctx.fillText(won ? "🎉 All " + MAX_LEVELS + " Levels Complete!" : "Game Over!", canvas.width / 2, canvas.height / 2 - 55);
      ctx.fillStyle = WHITE; ctx.font = "bold 20px Arial"; ctx.fillText("Final Score: " + score + "   |   Level: " + level + " of " + MAX_LEVELS, canvas.width / 2, canvas.height / 2 - 15);
      ctx.fillStyle = ORB_COLOR; ctx.font = "17px Arial"; ctx.fillText("All factors of " + target + " were: [" + factors.join(", ") + "]", canvas.width / 2, canvas.height / 2 + 22);
      ctx.fillStyle = GOOD_GREEN; ctx.font = "bold 20px Arial"; ctx.fillText("Tap Screen or Press R to Play Again", canvas.width / 2, canvas.height / 2 + 65);
    }}
  }}
  function loop() {{ update(); draw(); requestAnimationFrame(loop); }}
  startRound(); loop();
</script></body></html>"""

    components.html(game_html, height=560)
