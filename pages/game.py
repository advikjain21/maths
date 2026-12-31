import random
import streamlit as st

st.title("🎮 Factor Builder Game")
st.write(
    "Tap all the numbers that divide the **Target Number** cleanly (remainder"
    " 0) to unlock all the factor slots!"
)

# 1. Initialize Game Memory
LEVEL_TARGETS = [12, 16, 18, 20, 24, 28, 30, 36]

if "g_level" not in st.session_state:
  st.session_state.g_level = 1
  st.session_state.g_score = 0
  st.session_state.g_lives = 3
  st.session_state.g_target = random.choice(LEVEL_TARGETS)
  st.session_state.g_found = set()
  st.session_state.g_wrong = set()
  st.session_state.g_msg = (
      "Pick a number below to test if it is a factor!"
  )
  st.session_state.g_status = "info"

target = st.session_state.g_target
actual_factors = sorted([d for d in range(1, target + 1) if target % d == 0])

# 2. Top Scoreboard
c1, c2, c3, c4 = st.columns(4)
c1.metric("🎯 Target Number", target)
c2.metric("🏆 Score", st.session_state.g_score)
c3.metric("⭐ Level", st.session_state.g_level)
hearts = "❤️ " * st.session_state.g_lives + "🤍 " * (3 - st.session_state.g_lives)
c4.metric("Lives", hearts)

# 3. Visual Factor Slots (Shows ? until unlocked)
st.write("**Factors Unlocked:**")
slot_cols = st.columns(len(actual_factors))
for idx, factor_val in enumerate(actual_factors):
  if factor_val in st.session_state.g_found:
    slot_cols[idx].success(f"**{factor_val}**")
  else:
    slot_cols[idx].info("**?**")

# 4. Feedback Banner
if st.session_state.g_status == "success":
  st.success(st.session_state.g_msg)
elif st.session_state.g_status == "error":
  st.error(st.session_state.g_msg)
else:
  st.info(st.session_state.g_msg)

st.divider()

# 5. Game Over Check
if st.session_state.g_lives <= 0:
  st.error(
      f"**Game Over!** Final Score: **{st.session_state.g_score}** | All"
      f" factors of {target} were: **{actual_factors}**"
  )
  if st.button("🔄 Play Again", key="g_restart_btn", use_container_width=True):
    st.session_state.g_level = 1
    st.session_state.g_score = 0
    st.session_state.g_lives = 3
    st.session_state.g_target = random.choice(LEVEL_TARGETS)
    st.session_state.g_found = set()
    st.session_state.g_wrong = set()
    st.session_state.g_msg = "New game started! Find all the factors."
    st.session_state.g_status = "info"
    st.rerun()

# 6. Round Complete Check
elif len(st.session_state.g_found) == len(actual_factors):
  st.balloons()
  st.success(
      f"🎉 **Level {st.session_state.g_level} Complete!** You found all"
      f" {len(actual_factors)} factors of {target}: **{actual_factors}**"
  )
  if st.button("Next Level ➡️", key="g_next_btn", use_container_width=True):
    choices = [n for n in LEVEL_TARGETS if n != target]
    st.session_state.g_level += 1
    st.session_state.g_target = random.choice(choices)
    st.session_state.g_found = set()
    st.session_state.g_wrong = set()
    st.session_state.g_msg = (
        f"Level {st.session_state.g_level}: Find all factors of"
        f" {st.session_state.g_target}!"
    )
    st.session_state.g_status = "info"
    st.rerun()

# 7. Number Buttons Grid (1 to Target)
else:
  st.write("**Tap the factors:**")
  cols = st.columns(6)
  for idx, num in enumerate(range(1, target + 1)):
    col = cols[idx % 6]

    if num in st.session_state.g_found:
      col.button(
          f"✅ {num}",
          key=f"g_btn_{target}_{num}",
          disabled=True,
          use_container_width=True,
      )
    elif num in st.session_state.g_wrong:
      col.button(
          f"❌ {num}",
          key=f"g_btn_{target}_{num}",
          disabled=True,
          use_container_width=True,
      )
    else:
      if col.button(
          str(num), key=f"g_btn_{target}_{num}", use_container_width=True
      ):
        q, r = divmod(target, num)
        if r == 0:
          st.session_state.g_found.add(num)
          st.session_state.g_score += 10
          st.session_state.g_msg = (
              f"Correct! {target} ÷ {num} = {q} (remainder 0) → Factor Pair:"
              f" {num} × {q} = {target}"
          )
          st.session_state.g_status = "success"
        else:
          st.session_state.g_wrong.add(num)
          st.session_state.g_lives -= 1
          st.session_state.g_msg = (
              f"Oops! {target} ÷ {num} = {q} with remainder {r} (Not a factor)"
          )
          st.session_state.g_status = "error"
        st.rerun()
