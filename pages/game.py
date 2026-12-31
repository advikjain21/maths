import streamlit as st
import streamlit.components.v1 as components

st.title("🎮 Factor Builder Arcade Game")
st.write(
    "Click inside the game screen and use **Left (←) / Right (→) arrow keys**"
    " or **move your mouse/finger** to catch all factors of the target number!"
)

game_html = """
<!DOCTYPE html>
<html>
<head>
<style>
  body { margin: 0; display: flex; justify-content: center; background: transparent; font-family: Arial, sans-serif; }
  canvas { border-radius: 14px; box-shadow: 0 6px 18px rgba(0,0,0,0.35); outline: none; max-width: 100%; }
</style>
</head>
<body>
<canvas id="game" width="760" height="540" tabindex="1"></canvas>
<script>
  const canvas = document.getElementById("game");
  const ctx = canvas.getContext("2d");
  canvas.focus();

  const BG_TOP = "#161C2E", PANEL_BG = "#222B45", SLOT_EMPTY = "#344163", SLOT_FOUND = "#2ECC71";
  const BASKET_COLOR = "#3498DB", BASKET_TRIM = "#85C1E9", ORB_COLOR = "#F1C40F", ORB_SHADOW = "#B7950B";
  const WHITE = "#FFFFFF", TEXT_MUTED = "#BDC3C7", GOOD_GREEN = "#2ECC71", BAD_RED = "#E74C3C";

  const LEVEL_TARGETS = [12, 16, 18, 20, 24, 28, 30, 36];
  let level = 1, score = 0, lives = 3, target = 12;
  let usedTargets = [], factors = [], found = new Set(), orbs = [], popups = [];
  let spawnTimer = 0, feedback = "", feedbackColor = WHITE;

  const basket = { x: canvas.width / 2 - 75, y: canvas.height - 52, w: 150, h: 34 };
  const keys = { ArrowLeft: false, ArrowRight: false };

  function getFactors(n) {
    const res = [];
    for (let d = 1; d <= n; d++) { if (n % d === 0) res.push(d); }
    return res;
  }

  function startRound() {
    let available = LEVEL_TARGETS.filter(t => !usedTargets.includes(t));
    if (available.length === 0) { usedTargets = []; available = [...LEVEL_TARGETS]; }
    target = available[Math.floor(Math.random() * available.length)];
    usedTargets.push(target);
    factors = getFactors(target);
    found = new Set(); orbs = []; popups = []; spawnTimer = 0;
    feedback = "Catch all " + factors.length + " factors of " + target + "!";
    feedbackColor = WHITE;
  }

  function resetGame() { level = 1; score = 0; lives = 3; usedTargets = []; startRound(); }

  function spawnOrb() {
    const unfound = factors.filter(f => !found.has(f));
    const nonFactors = [];
    for (let d = 2; d < target; d++) { if (target % d !== 0) nonFactors.push(d); }
    let val = (unfound.length > 0 && (Math.random() < 0.65 || nonFactors.length === 0))
      ? unfound[Math.floor(Math.random() * unfound.length)]
      : nonFactors[Math.floor(Math.random() * nonFactors.length)];
    orbs.push({ x: Math.floor(Math.random() * (canvas.width - 120)) + 60, y: 150, r: 24, val: val, speed: 2.2 + Math.random() * 0.8 + (level * 0.15) });
  }

  window.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft" || e.key === "ArrowRight") { e.preventDefault(); keys[e.key] = true; }
    if ((e.key === "r" || e.key === "R") && lives <= 0) resetGame();
  });
  window.addEventListener("keyup", (e) => { if (e.key === "ArrowLeft" || e.key === "ArrowRight") keys[e.key] = false; });
  canvas.addEventListener("mousemove", (e) => {
    const rect = canvas.getBoundingClientRect();
    const mouseX = (e.clientX - rect.left) * (canvas.width / rect.width);
    basket.x = Math.max(20, Math.min(canvas.width - basket.w - 20, mouseX - basket.w / 2));
  });

  function update() {
    if (lives <= 0) return;
    if (keys.ArrowLeft && basket.x > 20) basket.x -= 8;
    if (keys.ArrowRight && basket.x + basket.w < canvas.width - 20) basket.x += 8;

    if (++spawnTimer >= 65) { spawnOrb(); spawnTimer = 0; }

    for (let i = popups.length - 1; i >= 0; i--) {
      popups[i].y -= 1.2;
      if (--popups[i].timer <= 0) popups.splice(i, 1);
    }

    for (let i = orbs.length - 1; i >= 0; i--) {
      const orb = orbs[i];
      orb.y += orb.speed;
      const hitX = orb.x + orb.r > basket.x && orb.x - orb.r < basket.x + basket.w;
      const hitY = orb.y + orb.r > basket.y && orb.y - orb.r < basket.y + basket.h;

      if (hitX && hitY) {
        const val = orb.val, q = Math.floor(target / val), r = target % val;
        if (r === 0) {
          if (!found.has(val)) {
            found.add(val); score += 10;
            feedback = "Great! " + val + " × " + q + " = " + target;
            feedbackColor = GOOD_GREEN;
            popups.push({ x: orb.x, y: orb.y - 20, text: "+10", color: GOOD_GREEN, timer: 45 });
          } else {
            score += 2;
            feedback = "Already found " + val + "! +2 bonus";
            feedbackColor = ORB_COLOR;
            popups.push({ x: orb.x, y: orb.y - 20, text: "+2", color: ORB_COLOR, timer: 45 });
          }
        } else {
          lives -= 1;
          feedback = "Oops! " + target + " ÷ " + val + " leaves remainder " + r;
          feedbackColor = BAD_RED;
          popups.push({ x: orb.x, y: orb.y - 20, text: "Wrong!", color: BAD_RED, timer: 45 });
        }
        orbs.splice(i, 1);
        if (found.size === factors.length) {
          score += 25; level += 1; startRound();
          feedback = "Level " + level + "! Now catch factors of " + target + ".";
          feedbackColor = GOOD_GREEN;
        }
      } else if (orb.y - orb.r > canvas.height) {
        orbs.splice(i, 1);
      }
    }
  }
if level 10 == 10
    print("done")
else
    print("not done")
  function draw() {
    ctx.fillStyle = BG_TOP; ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = PANEL_BG; ctx.beginPath(); ctx.roundRect(15, 12, canvas.width - 30, 125, 14); ctx.fill();

    ctx.fillStyle = ORB_COLOR; ctx.font = "bold 26px Arial"; ctx.textAlign = "left"; ctx.textBaseline = "alphabetic";
    ctx.fillText("Target Number: " + target, 32, 44);

    const hearts = "♥ ".repeat(Math.max(0, lives)) + "♡ ".repeat(Math.max(0, 3 - lives));
    ctx.fillStyle = WHITE; ctx.font = "bold 19px Arial"; ctx.textAlign = "right";
    ctx.fillText("Level: " + level + "   |   Score: " + score + "   |   Lives: " + hearts, canvas.width - 32, 42);

    const slotW = 42, slotH = 32, gap = 8;
    ctx.fillStyle = TEXT_MUTED; ctx.font = "16px Arial"; ctx.textAlign = "left";
    ctx.fillText("Factors Found:", 32, 85);

    factors.forEach((f, idx) => {
      const rx = 150 + idx * (slotW + gap), isFound = found.has(f);
      ctx.fillStyle = isFound ? SLOT_FOUND : SLOT_EMPTY;
      ctx.beginPath(); ctx.roundRect(rx, 63, slotW, slotH, 8); ctx.fill();
      ctx.fillStyle = WHITE; ctx.font = "bold 18px Arial"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
      ctx.fillText(isFound ? f : "?", rx + slotW / 2, 63 + slotH / 2);
    });

    ctx.fillStyle = feedbackColor; ctx.font = "16px Arial"; ctx.textAlign = "left"; ctx.textBaseline = "alphabetic";
    ctx.fillText(feedback, 32, 120);

    if (lives > 0) {
      orbs.forEach(orb => {
        ctx.fillStyle = ORB_SHADOW; ctx.beginPath(); ctx.arc(orb.x, orb.y + 4, orb.r, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = ORB_COLOR; ctx.beginPath(); ctx.arc(orb.x, orb.y, orb.r, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = BG_TOP; ctx.font = "bold 22px Arial"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
        ctx.fillText(orb.val, orb.x, orb.y);
      });

      ctx.fillStyle = BASKET_COLOR; ctx.beginPath(); ctx.roundRect(basket.x, basket.y, basket.w, basket.h, 12); ctx.fill();
      ctx.strokeStyle = BASKET_TRIM; ctx.lineWidth = 3; ctx.stroke();
      ctx.fillStyle = WHITE; ctx.font = "bold 15px Arial"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
      ctx.fillText("CATCH FACTORS", basket.x + basket.w / 2, basket.y + basket.h / 2);

      popups.forEach(p => { ctx.fillStyle = p.color; ctx.font = "bold 20px Arial"; ctx.textAlign = "center"; ctx.fillText(p.text, p.x, p.y); });
    } else {
      ctx.fillStyle = "rgba(15, 20, 35, 0.85)"; ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = BAD_RED; ctx.font = "bold 30px Arial"; ctx.textAlign = "center";
      ctx.fillText("Game Over!", canvas.width / 2, canvas.height / 2 - 55);
      ctx.fillStyle = WHITE; ctx.font = "bold 20px Arial";
      ctx.fillText("Final Score: " + score + "   |   Reached Level: " + level, canvas.width / 2, canvas.height / 2 - 15);
      ctx.fillStyle = ORB_COLOR; ctx.font = "17px Arial";
      ctx.fillText("All factors of " + target + " were: [" + factors.join(", ") + "]", canvas.width / 2, canvas.height / 2 + 22);
      ctx.fillStyle = GOOD_GREEN; ctx.font = "bold 20px Arial";
      ctx.fillText("Press R to Play Again", canvas.width / 2, canvas.height / 2 + 65);
    }
  }

  function loop() { update(); draw(); requestAnimationFrame(loop); }
  startRound(); loop();
</script>
</body>
</html>
"""

components.html(game_html, height=560)
