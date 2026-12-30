import streamlit as st

st.subheader("Factor Factory Game")
target = st.number_input("Pick a number:", min_value=2, max_value=36, value=12, step=1, key="factor_game_target")

candidates = list(range(1, int(target) + 1))
picked = st.multiselect(
    f"Tap all numbers that divide {int(target)} with 0 remainder:",
    options=candidates,
    key="factor_game_picks",
)

if st.button("Check Machine", key="factor_game_check"):
  actual_factors = [n for n in candidates if int(target) % n == 0]
  picked_set = set(picked)
  actual_set = set(actual_factors)

  hits = sorted(picked_set & actual_set)
  misses = sorted(actual_set - picked_set)
  wrong = sorted(picked_set - actual_set)

  st.write(f"**Correct factors found:** {hits if hits else 'None yet'}")
  if misses:
    st.warning(f"**Still missing:** {misses}")
  if wrong:
    st.error(f"**Not factors (remainder left):** {wrong}")

  # Show the division proof for every number the student tested
  for n in sorted(picked_set):
    quotient, remainder = divmod(int(target), n)
    if remainder == 0:
      st.caption(f"✅ {target} ÷ {n} = {quotient} (remainder 0 → factor)")
    else:
      st.caption(f"❌ {target} ÷ {n} = {quotient} remainder {remainder}")

  if picked_set == actual_set:
    st.success(f"Factory complete! All {len(actual_factors)} factors of {target} found.")
