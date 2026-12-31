import streamlit as st
import streamlit.components.v1 as components

st.title("🎮 Factor Catcher Arcade")
st.write(
    "Move the basket using **Left (←) / Right (→) arrow keys**, **touch/drag on"
    " mobile**, or the **on-screen buttons** to catch all factors of the"
    " Target Number!"
)

arcade_html = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
  * { box-sizing: border-box; user-select: none; -webkit-user-select: none; }
  body {
    margin: 0;
    padding: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    background: transparent;
    font-family: Arial, sans-serif;
  }
  #game-wrap {
    width: 100%;
    max-width: 720px;
    background: #161C2E;
    border-radius: 14px;
    padding: 10px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.35);
  }
  .top-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
    flex-wrap: wrap;
  }
  .badge {
    background: #222B45;
    color: #FFFFFF;
    padding: 6px 12px;
    border-radius: 8px;
    font-weight: bold;
    font-size: 15px;
  }
  #stopBtn {
    background: #E74C3C;
    color: white;
    border: none;
    padding: 7px 14px;
    border-radius: 8px;
    font-weight: bold;
    font-size: 14px;
    cursor: pointer;
  }
  #stopBtn:active { transform: scale(0.96); }
  canvas {
    width: 100%;
    height: auto;
    display: block;
    border-radius: 10px;
    background: #192030;
    touch-action: none;
  }
  .mobile-controls {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    margin-top: 10px;
  }
  .ctrl-btn {
    flex: 1;
    background: #2C3E50;
    color: white;
    border: 2px solid #3498DB;
    border-radius: 10px;
    padding: 12px;
    font-size: 18px;
    font-weight: bold;
    cursor: pointer;
  }
  .ctrl-btn:active { background: #3498DB; }
</style>
</head>
<body>
<div id="game-wrap">
  <div class="top-bar">
    <div class="badge" id="levelBadge">Level 1 / 8</div>
    <div class="badge" id="scoreBadge">Score: 0</div>
    <div class="badge" id="livesBadge">❤️❤️❤️</div>
    <button id="stopBtn" onclick="stopGame()">🛑 Stop Game</button>
  </div>
  <canvas id="game" width="700" height="440" tabindex="1"></canvas>
  <div class="mobile-controls">
    <button class="ctrl-btn" id="leftBtn">⬅️ Left</button>
    <button class="ctrl-btn" id="rightBtn">Right ➡️</button>
  </div>
</div>

<script>
  const canvas = document.getElementById("game");
  const ctx = canvas.getContext("2d");

  const LEVELS = [
    { level: 1, target: 12, speed: 2.6 },
    { level: 2, target: 16, speed: 2.9 },
    { level: 3, target: 18, speed: 3.2 },
    { level: 4, target: 20, speed: 3.5 },
    { level: 5, target: 24, speed: 3.8 },
    { level: 6, target: 28, speed: 4.1 },
    { level: 7, target: 30, speed: 4.4 },
    { level: 8, target: 36, speed: 4.7 }
  ];

  let levelIdx = 0;
  let score = 0;
  let lives = 3;
  let gameState = "PLAYING"; // PLAYING, LEVEL_STOP, STOPPED, GAME_OVER, WON
  let factors = [];
  let found = new Set();
  let orb = null;
  let feedback = "";
  let feedbackColor = "#FFFFFF";

  const basket = { x: 285, y: 385, w: 130, h: 28, speed: 8 };
  const keys = { left: false, right: false };

  function getFactors(n) {
    const arr = [];
    for (let d = 1; d <= n; d++) {
      if (n % d === 0) arr.push(d);
    }
    return arr;
  }

  function updateBadges() {
    const cur = LEVELS[levelIdx];
    document.getElementById("levelBadge").innerText = "Level " + cur.level + " / " + LEVELS.length;
    document.getElementById("scoreBadge").innerText = "Score: " + score;
    document.getElementById("livesBadge").innerText = "❤️".repeat(Math.max(0, lives)) + "🤍".repeat(Math.max(0, 3 - lives));
  }

  function spawnOrb() {
    const target = LEVELS[levelIdx].target;
    const unfound = factors.filter(f => !found.has(f));
    const nonFactors = [];
    for (let d = 2; d < target; d++) {
      if (target % d !== 0) nonFactors.push(d);
    }
    let val;
    if (unfound.length > 0 && (Math.random() < 0.6 || nonFactors.length === 0)) {
      val = unfound[Math.floor(Math.random() * unfound.length)];
    } else {
      val = nonFactors[Math.floor(Math.random() * nonFactors.length)];
    }
    orb = {
      x: Math.floor(Math.random() * (canvas.width - 100)) + 50,
      y: 115,
      r: 23,
      val: val,
      speed: LEVELS[levelIdx].speed
    };
  }

  function loadLevel(idx) {
    levelIdx = idx;
    const target = LEVELS[levelIdx].target;
    factors = getFactors(target);
    found = new Set();
    gameState = "PLAYING";
    feedback = "Catch all " + factors.length + " factors of " + target + "!";
    feedbackColor = "#FFFFFF";
    updateBadges();
    spawnOrb();
  }

  function restartFullGame() {
    score = 0;
    lives = 3;
    loadLevel(0);
  }

  function stopGame() {
    if (gameState === "PLAYING" || gameState === "LEVEL_STOP") {
      gameState = "STOPPED";
    }
  }

  // Keyboard Controls
  window.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") { e.preventDefault(); keys.left = true; }
    if (e.key === "ArrowRight") { e.preventDefault(); keys.right = true; }
  });
  window.addEventListener("keyup", (e) => {
    if (e.key === "ArrowLeft") keys.left = false;
    if (e.key === "ArrowRight") keys.right = false;
  });

  // Mobile Touch / Mouse Drag on Canvas
  function moveBasketToClientX(clientX) {
    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / rect.width;
    const x = (clientX - rect.left) * scaleX;
    basket.x = Math.max(10, Math.min(canvas.width - basket.w - 10, x - basket.w / 2));
  }

  canvas.addEventListener("mousemove", (e) => {
    if (gameState === "PLAYING") moveBasketToClientX(e.clientX);
  });

  canvas.addEventListener("touchmove", (e) => {
    e.preventDefault();
    if (gameState === "PLAYING" && e.touches.length > 0) {
      moveBasketToClientX(e.touches[0].clientX);
    }
  }, { passive: false });

  // Tap/Click on Canvas to Continue or Restart
  function handleCanvasTap(clientX, clientY) {
    if (gameState === "STOPPED" || gameState === "GAME_OVER" || gameState === "WON") {
      restartFullGame();
      return;
    }
    if (gameState === "LEVEL_STOP") {
      const rect = canvas.getBoundingClientRect();
      const scaleY = canvas.height / rect.height;
      const tapY = (clientY - rect.top) * scaleY;
      // Top half taps Next Level, bottom button stops game
      if (tapY > 285) {
        gameState = "STOPPED";
      } else {
        loadLevel(levelIdx + 1);
      }
    }
  }

  canvas.addEventListener("click", (e) => handleCanvasTap(e.clientX, e.clientY));
  canvas.addEventListener("touchstart", (e) => {
    if (gameState !== "PLAYING" && e.touches.length > 0) {
      e.preventDefault();
      handleCanvasTap(e.touches[0].clientX, e.touches[0].clientY);
    } else if (e.touches.length > 0) {
      moveBasketToClientX(e.touches[0].clientX);
    }
  }, { passive: false });

  // On-Screen Mobile Left/Right Buttons
  const leftBtn = document.getElementById("leftBtn");
  const rightBtn = document.getElementById("rightBtn");
  leftBtn.addEventListener("mousedown", () => keys.left = true);
  leftBtn.addEventListener("mouseup", () => keys.left = false);
  leftBtn.addEventListener("mouseleave", () => keys.left = false);
  leftBtn.addEventListener("touchstart", (e) => { e.preventDefault(); keys.left = true; });
  leftBtn.addEventListener("touchend", () => keys.left = false);

  rightBtn.addEventListener("mousedown", () => keys.right = true);
  rightBtn.addEventListener("mouseup", () => keys.right = false);
  rightBtn.addEventListener("mouseleave", () => keys.right = false);
  rightBtn.addEventListener("touchstart", (e) => { e.preventDefault(); keys.right = true; });
  rightBtn.addEventListener("touchend", () => keys.right = false);

  function update() {
    if (gameState !== "PLAYING") return;

    if (keys.left && basket.x > 10) basket.x -= basket.speed;
    if (keys.right && basket.x + basket.w < canvas.width - 10) basket.x += basket.speed;

    orb.y += orb.speed;
    const hitX = orb.x + orb.r > basket.x && orb.x - orb.r < basket.x + basket.w;
    const hitY = orb.y + orb.r > basket.y && orb.y - orb.r < basket.y + basket.h;

    if (hitX && hitY) {
      const target = LEVELS[levelIdx].target;
      const val = orb.val;
      const q = Math.floor(target / val);
      const r = target % val;

      if (r === 0) {
        if (!found.has(val)) {
          found.add(val);
          score += 10;
          feedback = "Correct! " + target + " ÷ " + val + " = " + q + " (rem 0)";
          feedbackColor = "#5AE682";
        } else {
          score += 2;
          feedback = "Already caught " + val + "! (+2 bonus)";
          feedbackColor = "#F1C40F";
        }
      } else {
        lives -= 1;
        feedback = "Oops! " + target + " ÷ " + val + " = " + q + " rem " + r + " (Not a factor)";
        feedbackColor = "#F05A5A";
      }

      updateBadges();

      if (lives <= 0) {
        gameState = "GAME_OVER";
        return;
      }

      if (found.size === factors.length) {
        score += 20;
        updateBadges();
        if (levelIdx + 1 < LEVELS.length) {
          gameState = "LEVEL_STOP"; // Pause at end of every level!
        } else {
          gameState = "WON";
        }
        return;
      }

      spawnOrb();
    } else if (orb.y - orb.r > canvas.height) {
      spawnOrb();
    }
  }

  function draw() {
    const target = LEVELS[levelIdx].target;
    ctx.fillStyle = "#192030";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Header Box
    ctx.fillStyle = "#222B45";
    ctx.fillRect(12, 10, canvas.width - 24, 92);

    ctx.fillStyle = "#F1C40F";
    ctx.font = "bold 24px Arial";
    ctx.textAlign = "left";
    ctx.textBaseline = "alphabetic";
