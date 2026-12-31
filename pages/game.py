import random
import streamlit as st

# 1. Retro Arcade Styling (Pure CSS inside Python)
st.markdown(
    """
    <style>
    @import url('https://googleapis.com');

    .crt-box {
        background-color: #050508;
        border: 4px solid #00FF41;
        box-shadow: 0 0 18px rgba(0, 255, 65, 0.45);
        padding: 14px;
        border-radius: 6px;
        font-family: 'Press Start 2P', monospace;
        color: #00FF41;
        text-align: center;
        margin-bottom: 10px;
    }
    .crt-title {
        color: #FFE600;
        font-size: 14px;
        margin-bottom: 8px;
        text-shadow: 2px 2px #FF0055;
    }
    .crt-hud {
        color: #00F0FF;
        font-size: 10px;
        margin-bottom: 8px;
    }
    .crt-arena {
        background-color: #0D1117;
        border: 2px dashed #30363D;
        padding: 10px;
        margin: 10px 0;
        font-family: monospace;
        font-size: 16px;
        line-height: 1.4;
        color: #FFE600;
    }
    .crt-msg {
        color: #FFFFFF;
        font-size: 10px;
        line-height: 1.5;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# 2. 8 Progressive Stages
STAGES = {
    1: 12,
    2: 16,
    3: 18,
    4: 20,
    5: 24,
    6: 28,
    7: 30,
    8: 36,
}

LANES = 5
ROWS = 5

def get_factors(n):
  return sorted([d for d in range(1, n + 1) if n % d == 0])

def spawn_falling_number(target, found_set):
  factors = get_factors(target)
  unfound = [f for f in factors if f not in found_set]
  non_factors = [d for d in range(2, target) if target % d != 0]

  if unfound and (random.random() < 0.65 or not non_factors):
    val = random.choice(unfound)
  else:
    val = random.choice(non_factors)

  st.session_state.sl_orb_val = val
  st.session_state.sl_orb_lane = random.randint(1, LANES)
  st.session_state.sl_orb_row = 0

def reset_slider_game():
  st.session_state.sl_stage = 1
  st.session_state.sl_score = 0
  st.session_state.sl_lives = 3
  st.session_state.sl_found = set()
  st.session_state.sl_stopped = False
  st.session_state.sl_msg = f"STAGE 1: CATCH ALL FACTORS OF {STAGES[1]}!"
  spawn_falling_number(STAGES[1], set())

# 3. Initialize Game Memory
if "sl_stage" not in st.session_state:
  reset_slider_game()

stage = st.session_state.sl_stage
target = STAGES[stage]
actual_factors = get_factors(target)
hearts = "♥ " * st.session_state.sl_lives + "♡ " * (3 - st.session_state.sl_lives)
slots_display = " ".join(
    [f"[{f}]" if f in st.session_state.sl_found else "[?]" for f in actual_factors]
)

# 4. Top Mobile Touch Buttons: STOP and RESTART (Always accessible on phones!)
top_b1, top_b2 = st.columns(2)
if top_b1.button("🛑 STOP GAME", key="top_stop_btn", use_container_width=True):
  st.session_state.sl_stopped = True
  st.rerun()

if top_b2.button("🔄 RESTART GAME", key="top_restart_btn", use_container_width=True):
  reset_slider_game()
  st.rerun()

# 5. Stopped State
if st.session_state.sl_stopped:
  st.warning(
      f"**GAME STOPPED AT STAGE {stage}** | FINAL SCORE:"
      f" **{st.session_state.sl_score:04d}** | FACTORS OF {target}:"
      f" **{actual_factors}**"
  )
  if st.button(
      "▶️ TAP HERE TO START AGAIN",
      key="sl_restart_stop",
      type="primary",
      use_container_width=True,
  ):
    reset_slider_game()
    st.rerun()

# 6. Game Over State
elif st.session_state.sl_lives <= 0:
  st.error(
      f"**GAME OVER!** FINAL SCORE: **{st.session_state.sl_score:04d}** |"
      f" FACTORS OF {target} WERE: **{actual_factors}**"
  )
  if st.button(
      "🔄 TAP HERE TO RESTART",
      key="sl_restart_over",
      type="primary",
      use_container_width=True,
  ):
    reset_slider_game()
    st.rerun()

# 7. Stage Complete State
elif len(st.session_state.sl_found) == len(actual_factors):
  st.balloons()
  if stage < len(STAGES):
    st.success(
        f"⭐ **STAGE {stage} CLEAR!** ALL FACTORS OF {target} CAUGHT:"
        f" **{actual_factors}**"
    )
    c1, c2 = st.columns(2)
    if c1.button(
        f"▶️ STAGE {stage + 1}",
        key="sl_next_stage",
        type="primary",
        use_container_width=True,
    ):
      st.session_state.sl_stage += 1
      next_t = STAGES[st.session_state.sl_stage]
      st.session_state.sl_found = set()
      st.session_state.sl_msg = (
          f"STAGE {st.session_state.sl_stage}: CATCH FACTORS OF {next_t}!"
      )
      spawn_falling_number(next_t, set())
      st.rerun()

    if c2.button("🛑 STOP HERE", key="sl_stop_stage", use_container_width=True):
      st.session_state.sl_stopped = True
      st.rerun()
  else:
    st.success(
        f"🏆 **ALL 8 STAGES CLEARED! FINAL SCORE: {st.session_state.sl_score:04d}**"
    )
    if st.button(
        "🔄 TAP TO PLAY AGAIN FROM STAGE 1",
        key="sl_win_restart",
        type="primary",
        use_container_width=True,
    ):
      reset_slider_game()
      st.rerun()

# 8. Active Slider Gameplay
else:
  paddle_lane = st.slider(
      "🕹️ SLIDE TO MOVE CATCHER (LANE 1 – 5):",
      min_value=1,
      max_value=LANES,
      value=3,
      key="sl_paddle_slider",
  )

  # Build 5-lane x 5-row visual arcade grid
  grid_lines = []
  for r in range(ROWS - 1):
    row_cells = []
    for c in range(1, LANES + 1):
      if r == st.session_state.sl_orb_row and c == st.session_state.sl_orb_lane:
        row_cells.append(f"[{st.session_state.sl_orb_val:^3}]")
      else:
        row_cells.append("  .  ")
    grid_lines.append("".join(row_cells))

  paddle_cells = [
      "[===]" if c == paddle_lane else "  _  " for c in range(1, LANES + 1)
  ]
  grid_lines.append("".join(paddle_cells))
  arena_text = "<br>".join(grid_lines)

  st.markdown(
      f"""
      <div class="crt-box">
          <div class="crt-title">🕹️ FACTOR CATCHER 1985 🕹️</div>
          <div class="crt-hud">
              STAGE {stage}/{len(STAGES)} &nbsp;|&nbsp; 1UP: {st.session_state.sl_score:04d} &nbsp;|&nbsp; {hearts}
          </div>
          <div style="color:#FFE600; font-size:12px; margin:6px 0;">
              TARGET: {target} &nbsp; {slots_display}
          </div>
          <div class="crt-arena">{arena_text}</div>
          <div class="crt-msg">{st.session_state.sl_msg}</div>
      </div>
      """,
      unsafe_allow_html=True,
  )

  # Mobile Action Buttons
  b1, b2 = st.columns(2)
  step_clicked = b1.button(
      "⬇️ DROP 1 STEP", key="sl_step_btn", use_container_width=True
  )
  catch_clicked = b2.button(
      "⚡ DROP ALL THE WAY",
      key="sl_drop_btn",
      type="primary",
      use_container_width=True,
  )

  if step_clicked or catch_clicked:
    if catch_clicked:
      st.session_state.sl_orb_row = ROWS - 1
    else:
      st.session_state.sl_orb_row += 1

    if st.session_state.sl_orb_row >= ROWS - 1:
      val = st.session_state.sl_orb_val
      q, r = divmod(target, val)

      if st.session_state.sl_orb_lane == paddle_lane:
        if r == 0:
          if val not in st.session_state.sl_found:
            st.session_state.sl_found.add(val)
            st.session_state.sl_score += 100
            st.session_state.sl_msg = (
                f"CAUGHT {val}! {target} / {val} = {q} (REM 0) -> FACTOR!"
            )
          else:
            st.session_state.sl_score += 20
            st.session_state.sl_msg = f"ALREADY CAUGHT {val}! +20 BONUS"
        else:
          st.session_state.sl_lives -= 1
          st.session_state.sl_msg = (
              f"OUCH! {target} / {val} = {q} REM {r} (NOT A FACTOR!)"
          )
      else:
        if r == 0:
          st.session_state.sl_msg = (
              f"MISSED FACTOR {val}! SLIDE UNDER IT NEXT TIME."
          )
        else:
          st.session_state.sl_score += 10
          st.session_state.sl_msg = (
              f"GOOD DODGE! {val} IS NOT A FACTOR OF {target} (+10)"
          )

      spawn_falling_number(target, st.session_state.sl_found)

    st.rerun()

