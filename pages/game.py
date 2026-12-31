import streamlit as st

st.title("🎮 Factor Builder Game")
st.write(
    "Tap all the numbers that divide the **Target Number** cleanly (remainder"
    " 0) to complete each level!"
)

# Fixed, progressive levels from easiest (Level 1) to hardest (Level 8)
LEVELS = {
    1: 12,
    2: 16,
    3: 18,
    4: 20,
    5: 24,
    6: 28,
    7: 30,
    8: 36,
}

# 1. Initialize Game Memory
if "g_level" not in st.session_state:
  st.session_state.g_level = 1
  st.session_state.g_score = 0
  st.session_state.g_lives = 3
  st.session_state.g_found = set()
  st.session_state.g_wrong = set()
  st.session_state.g_stopped = False
  st.session_state.g_msg = "Level 1: Tap all factors of 12!"
  st.session_state.g_status = "info"

def restart_game():
  st.session_state.g_level = 1
  st.session_state.g_score = 0
  st.session_state.g_lives = 3
  st.session_state.g_found = set()
  st.session_state.g_wrong = set()
  st.session_state.g_stopped = False
  st.session_state.g_msg = f"Level 1: Tap all factors of {LEVELS[1]}!"
  st.session_state.g_status = "info"

current_level = st.session_state.g_level
target = LEVELS[current_level]
actual_factors = sorted([d for d in range(1, target + 1) if target % d == 0])

# 2. Level Indicator & Stop Button Bar
top_col1, top_col2 = st.columns([3, 1])
top_col1.subheader(
    f"📍 Level {current_level} of {len(LEVELS)} — Target: {target}"
)
if not st.session_state.g_stopped and st.session_state.g_lives > 0:
  if top_col2.button("🛑 Stop Game", key="g_stop_btn", use_container_width=True):
    st.session_state.g_stopped = True
    st.rerun()

# 3. Mobile-Friendly Scoreboard (2x2 layout so it never squishes on phones)
m1, m2 = st.columns(2)
m1.metric("🏆 Score", st.session_state.g_score)
hearts = "❤️ " * st.session_state.g_lives + "🤍 " * (3 - st.session_state.g_lives)
m2.metric("Lives Left", hearts)

# 4. Visual Factor Slots (Shows ? until unlocked)
st.write(
    f"**Factors Unlocked ({len(st.session_state.g_found)} /"
    f" {len(actual_factors)}):**"
)
slot_cols = st.columns(len(actual_factors))
for idx, factor_val in enumerate(actual_factors):
  if factor_val in st.session_state.g_found:
    slot_cols[idx].success(f"**{factor_val}**")
  else:
    slot_cols[idx].info("**?**")

# 5. Feedback Banner
if st.session_state.g_status == "success":
  st.success(st.session_state.g_msg)
elif st.session_state.g_status == "error":
  st.error(st.session_state.g_msg)
else:
  st.info(st.session_state.g_msg)

st.divider()

# 6. Stopped State (When student clicks "Stop Game")
if st.session_state.g_stopped:
  st.warning(
      f"🛑 **Game Stopped at Level {current_level}!**\n\n"
      f"Final Score: **{st.session_state.g_score}** | Factors of {target}:"
      f" **{actual_factors}**"
  )
  if st.button(
      "▶️ Tap Here to Start Again",
      key="g_start_after_stop",
      type="primary",
      use_container_width=True,
  ):
    restart_game()
    st.rerun()

# 7. Game Over State (When lives reach 0)
elif st.session_state.g_lives <= 0:
  st.error(
      f"💔 **Game Over at Level {current_level}!**\n\n"
      f"Final Score: **{st.session_state.g_score}** | All factors of {target}"
      f" were: **{actual_factors}**"
  )
  if st.button(
      "🔄 Tap Here to Start Again",
      key="g_restart_btn",
      type="primary",
      use_container_width=True,
  ):
    restart_game()
    st.rerun()

# 8. Level Complete State
elif len(st.session_state.g_found) == len(actual_factors):
  st.balloons()
  if current_level < len(LEVELS):
    st.success(
        f"🎉 **Level {current_level} Complete!** You found all factors of"
        f" {target}: **{actual_factors}**"
    )
    col_next, col_end = st.columns(2)
    if col_next.button(
        f"Start Level {current_level + 1} ➡️",
        key="g_next_btn",
        type="primary",
        use_container_width=True,
    ):
      st.session_state.g_level += 1
      next_target = LEVELS[st.session_state.g_level]
      st.session_state.g_found = set()
      st.session_state.g_wrong = set()
      st.session_state.g_msg = (
          f"Level {st.session_state.g_level}: Tap all factors of {next_target}!"
      )
      st.session_state.g_status = "info"
      st.rerun()

    if col_end.button(
        "🛑 Stop Here", key="g_stop_between_levels", use_container_width=True
    ):
      st.session_state.g_stopped = True
      st.rerun()
  else:
    st.success(
        f"🏆 **Congratulations! You Beat All {len(LEVELS)} Levels!**\n\n"
        f"Final Score: **{st.session_state.g_score}**"
    )
    if st.button(
        "🔄 Tap Here to Play Again from Level 1",
        key="g_win_restart",
        type="primary",
        use_container_width=True,
    ):
      restart_game()
      st.rerun()

# 9. Mobile-Friendly 4-Column Number Grid (1 to Target)
else:
  st.write("**Tap the factors:**")
  cols = st.columns(4)
  for idx, num in enumerate(range(1, target + 1)):
    col = cols[idx % 4]

    if num in st.session_state.g_found:
      col.button(
          f"✅ {num}",
          key=f"g_btn_{current_level}_{num}",
          disabled=True,
          use_container_width=True,
      )
    elif num in st.session_state.g_wrong:
      col.button(
          f"❌ {num}",
          key=f"g_btn_{current_level}_{num}",
          disabled=True,
          use_container_width=True,
      )
    else:
      if col.button(
          str(num),
          key=f"g_btn_{current_level}_{num}",
          use_container_width=True,
      ):
        q, r = divmod(target, num)
        if r == 0:
          st.session_state.g_found.add(num)
          st.session_state.g_score += 10
          st.session_state.g_msg = (
              f"Correct! {target} ÷ {num} = {q} (rem 0) → Factor Pair:"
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
