import streamlit as st
import streamlit.components.v1 as components

st.title("🕹️ Factor Catcher 1985")
st.write(
    "Choose your **Number of Levels**, press **START**, and slide the catcher"
    " to collect all factors!"
)

components.html(
    """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<link href="https://googleapis.com" rel="stylesheet">
<style>
  * { box-sizing: border-box; user-select: none; -webkit-user-select: none; }
  body { margin: 0; padding: 0; display: flex; flex-direction: column; align-items: center; background: transparent; font-family: 'Press Start 2P', monospace; }
  #cabinet { width: 100%; max-width: 720px; background: #0B0C10; border: 4px solid #00FF41; box-shadow: 0 0 18px rgba(0, 255, 65, 0.45); padding: 10px; }
  .hud { display: flex; justify-content: space-between; align-items: center; gap: 6px; margin-bottom: 8px; flex-wrap: wrap; font-size: 10px; color: #00FF41; }
  .hud-box { background: #14181F; border: 2px solid #00FF41; padding: 6px 8px; }
  .btn-group { display: flex; gap: 6px; }
  .action-btn { color: #FFFFFF; border: 2px solid #FFFFFF; padding: 6px 9px; font-family: 'Press Start 2P', monospace; font-size: 9px; cursor: pointer; }
  .action-btn:active { transform: translateY(2px); }
  #startBtn { background: #00AA44; }
  #stopBtn { background: #FF0055; }
  #restartBtn { background: #0088CC; }
  canvas { width: 100%; height: auto; display: block; background: #050508; border: 2px solid #333; touch-action: none; image-rendering: pixelated; }
  .slider-panel { margin-top: 10px; background: #14181F; border: 2px solid #00F0FF; padding: 10px 14px; text-align: center; }
  .slider-label { color: #00F0FF; font-size: 10px; margin-bottom: 8px; display: block; }
  input[type=range] { -webkit-appearance: none; width: 100%; background: transparent; }
  input[type=range]::-webkit-slider-runnable-track { width: 100%; height: 14px; background: #1A1A2E; border: 2px solid #00FF41; }
  input[type=range]::-webkit-slider-thumb { -webkit-appearance: none; height: 28px; width: 44px; background: #FFE600; border: 3px solid #FF0055; cursor: pointer; margin-top: -9px; }
</style>
</head>
<body>
<div id="cabinet">
  <div class="hud">
    <div class="hud-box" id="lvlHud">LEVEL: 1 / 5</div>
    <div class="hud-box" id="scrHud">1UP: 0000</div>
    <div class="hud-box" id="livHud">♥♥♥</div>
    <div class="btn-group">
      <button class="action-btn" id="startBtn" onclick="startGame()">START</button>
      <button class="action-btn" id="stopBtn" onclick="stopGame()">STOP</button>
      <button class="action-btn" id="restartBtn" onclick="goToSetup()">RESTART</button>
    </div>
  </div>
  <canvas id="game" width="680" height="410" tabindex="1"></canvas>
  <div class="slider-panel">
    <span class="slider-label">◄ SLIDE TO MOVE CATCHER ►</span>
    <input type="range" id="paddleSlider" min="10" max="550" value="280">
  </div>
</div>

<script>
  const canvas = document.getElementById("game"), ctx = canvas.getContext("2d"), slider = document.getElementById("paddleSlider");
  const ALL_LEVELS = [
    { level: 1, target: 12, speed: 2.4 }, { level: 2, target: 16, speed: 2.7 },
    { level: 3, target: 18, speed: 3.0 }, { level: 4, target: 20, speed: 3.3 },
    { level: 5, target: 24, speed: 3.6 }, { level: 6, target: 28, speed: 3.9 },
    { level: 7, target: 30, speed: 4.2 }, { level: 8, target: 36, speed: 4.5 }
  ];
  const stars = Array.from({ length: 30 }, () => ({ x: Math.random() * 680, y: Math.random() * 410, s: Math.random() < 0.5 ? 2 : 3, v: 0.4 + Math.random() * 0.7 }));

  let totalLevels = 5, levelIdx = 0, score = 0, lives = 3, state = "SETUP", blink = 0;
  let factors = [], found = new Set(), orb = null, msg = "", msgColor = "#00FF41";
  const paddle = { x: 280, y: 365, w: 120, h: 20, speed: 8 }, keys = { left: false, right: false };

  function getFactors(n) { const arr = []; for (let d = 1; d <= n; d++) if (n % d === 0) arr.push(d); return arr; }

  function updateHud() {
    document.getElementById("lvlHud").innerText = "LEVEL: " + Math.min(levelIdx + 1, totalLevels) + " / " + totalLevels;
    document.getElementById("scrHud").innerText = "1UP:" + String(score).padStart(4, "0");
    document.getElementById("livHud").innerText = "♥".repeat(Math.max(0, lives)) + "♡".repeat(Math.max(0, 3 - lives));
  }

  function spawnOrb() {
    const target = ALL_LEVELS[levelIdx].target, unfound = factors.filter(f => !found.has(f)), nonFactors = [];
    for (let d = 2; d < target; d++) if (target % d !== 0) nonFactors.push(d);
    const val = (unfound.length > 0 && (Math.random() < 0.6 || nonFactors.length === 0))
      ? unfound[Math.floor(Math.random() * unfound.length)] : nonFactors[Math.floor(Math.random() * nonFactors.length)];
    orb = { x: Math.floor(Math.random() * (canvas.width - 90)) + 45, y: 112, r: 20, val: val, speed: ALL_LEVELS[levelIdx].speed };
  }

  function loadLevel(idx) {
    levelIdx = idx; const target = ALL_LEVELS[levelIdx].target;
    factors = getFactors(target); found = new Set(); state = "PLAYING";
    msg = "LEVEL " + (levelIdx + 1) + " OF " + totalLevels + ": CATCH FACTORS OF " + target; msgColor = "#00F0FF";
    updateHud(); spawnOrb();
  }

  function startGame() { score = 0; lives = 3; loadLevel(0); }
  function stopGame() { if (state === "PLAYING" || state === "LEVEL_STOP") state = "STOPPED"; }
  function goToSetup() { score = 0; lives = 3; levelIdx = 0; state = "SETUP"; updateHud(); }

  slider.addEventListener("input", () => { paddle.x = Number(slider.value); });
  window.addEventListener("keydown", (e) => { if (e.key === "ArrowLeft") { e.preventDefault(); keys.left = true; } if (e.key === "ArrowRight") { e.preventDefault(); keys.right = true; } });
  window.addEventListener("keyup", (e) => { if (e.key === "ArrowLeft") keys.left = false; if (e.key === "ArrowRight") keys.right = false; });

  function movePaddle(clientX) {
    const rect = canvas.getBoundingClientRect(), x = (clientX - rect.left) * (canvas.width / rect.width);
    paddle.x = Math.max(10, Math.min(canvas.width - paddle.w - 10, x - paddle.w / 2)); slider.value = Math.round(paddle.x);
  }
  canvas.addEventListener("mousemove", (e) => { if (state === "PLAYING") movePaddle(e.clientX); });
  canvas.addEventListener("touchmove", (e) => { e.preventDefault(); if (state === "PLAYING" && e.touches.length > 0) movePaddle(e.touches[0].clientX); }, { passive: false });

  function handleCanvasTap(clientX, clientY) {
    const rect = canvas.getBoundingClientRect(), tapX = (clientX - rect.left) * (canvas.width / rect.width), tapY = (clientY - rect.top) * (canvas.height / rect.height);
    if (state === "SETUP") {
      for (let i = 1; i <= 8; i++) {
        const bx = 95 + (i - 1) * 62, by = 185;
        if (tapX >= bx && tapX <= bx + 50 && tapY >= by && tapY <= by + 46) { totalLevels = i; updateHud(); return; }
      }
      if (tapY >= 265 && tapY <= 330) startGame();
      return;
    }
    if (state === "STOPPED" || state === "GAME_OVER" || state === "WON") { goToSetup(); return; }
    if (state === "LEVEL_STOP") { if (tapY > 265) stopGame(); else loadLevel(levelIdx + 1); }
  }
  canvas.addEventListener("click", (e) => handleCanvasTap(e.clientX, e.clientY));
  canvas.addEventListener("touchstart", (e) => {
    if (state !== "PLAYING" && e.touches.length > 0) { e.preventDefault(); handleCanvasTap(e.touches[0].clientX, e.touches[0].clientY); }
    else if (e.touches.length > 0) movePaddle(e.touches[0].clientX);
  }, { passive: false });

  function update() {
    blink = (blink + 1) % 60;
    stars.forEach(st => { st.y += st.v; if (st.y > canvas.height) { st.y = 0; st.x = Math.random() * canvas.width; } });
    if (state !== "PLAYING") return;

    if (keys.left && paddle.x > 10) { paddle.x -= paddle.speed; slider.value = Math.round(paddle.x); }
    if (keys.right && paddle.x + paddle.w < canvas.width - 10) { paddle.x += paddle.speed; slider.value = Math.round(paddle.x); }

    orb.y += orb.speed;
    if (orb.x + orb.r > paddle.x && orb.x - orb.r < paddle.x + paddle.w && orb.y + orb.r > paddle.y && orb.y - orb.r < paddle.y + paddle.h) {
      const target = ALL_LEVELS[levelIdx].target, val = orb.val, q = Math.floor(target / val), r = target % val;
      if (r === 0) {
        if (!found.has(val)) { found.add(val); score += 100; msg = "HIT! " + target + " / " + val + " = " + q + " (REM 0)"; msgColor = "#00FF41"; }
        else { score += 20; msg = "BONUS! " + val + " ALREADY LOCKED +20"; msgColor = "#FFE600"; }
      } else { lives -= 1; msg = "MISS! " + target + " / " + val + " = " + q + " REM " + r; msgColor = "#FF0055"; }
      updateHud();
      if (lives <= 0) { state = "GAME_OVER"; return; }
      if (found.size === factors.length) { score += 250; updateHud(); state = (levelIdx + 1 < totalLevels) ? "LEVEL_STOP" : "WON"; return; }
      spawnOrb();
    } else if (orb.y - orb.r > canvas.height) spawnOrb();
  }

  function draw() {
    ctx.fillStyle = "#050508"; ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#445566"; stars.forEach(st => ctx.fillRect(st.x, st.y, st.s, st.s));

    if (state === "SETUP") {
      ctx.textAlign = "center"; ctx.textBaseline = "alphabetic";
      ctx.fillStyle = "#FFE600"; ctx.font = "20px 'Press Start 2P', monospace"; ctx.fillText("FACTOR CATCHER 1985", canvas.width / 2, 75);
      ctx.fillStyle = "#00F0FF"; ctx.font = "13px 'Press Start 2P', monospace"; ctx.fillText("SELECT NUMBER OF LEVELS:", canvas.width / 2, 145);
      for (let i = 1; i <= 8; i++) {
        const bx = 95 + (i - 1) * 62, by = 185, ok = (i === totalLevels);
        ctx.fillStyle = ok ? "#00FF41" : "#1A1A2E"; ctx.fillRect(bx, by, 50, 46);
        ctx.strokeStyle = ok ? "#FFFFFF" : "#00F0FF"; ctx.lineWidth = 2; ctx.strokeRect(bx, by, 50, 46);
import streamlit as st
import streamlit.components.v1 as components

st.title("🕹️ Factor Catcher 1985")
st.write(
    "Choose your **Number of Levels**, press **START**, and slide the catcher"
    " to collect all factors!"
)

arcade_html = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<link href="https://googleapis.com" rel="stylesheet">
<style>
  * { box-sizing: border-box; user-select: none; -webkit-user-select: none; }
  body {
    margin: 0;
    padding: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    background: transparent;
    font-family: 'Press Start 2P', monospace;
  }
  #cabinet {
    width: 100%;
    max-width: 720px;
    background: #0B0C10;
    border: 4px solid #00FF41;
    box-shadow: 0 0 18px rgba(0, 255, 65, 0.45);
    padding: 10px;
  }
  .hud {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
    margin-bottom: 8px;
    flex-wrap: wrap;
    font-size: 10px;
    color: #00FF41;
  }
  .hud-box {
    background: #14181F;
    border: 2px solid #00FF41;
    padding: 6px 8px;
  }
  .btn-group {
    display: flex;
    gap: 6px;
  }
  .action-btn {
    color: #FFFFFF;
    border: 2px solid #FFFFFF;
    padding: 6px 9px;
    font-family: 'Press Start 2P', monospace;
    font-size: 9px;
    cursor: pointer;
  }
  .action-btn:active { transform: translateY(2px); }
  #startBtn { background: #00AA44; }
  #stopBtn { background: #FF0055; }
  #restartBtn { background: #0088CC; }

  canvas {
    width: 100%;
    height: auto;
    display: block;
    background: #050508;
    border: 2px solid #333;
    touch-action: none;
    image-rendering: pixelated;
  }
  .slider-panel {
    margin-top: 10px;
    background: #14181F;
    border: 2px solid #00F0FF;
    padding: 10px 14px;
    text-align: center;
  }
  .slider-label {
    color: #00F0FF;
    font-size: 10px;
    margin-bottom: 8px;
    display: block;
  }
  input[type=range] {
    -webkit-appearance: none;
    width: 100%;
    background: transparent;
  }
  input[type=range]::-webkit-slider-runnable-track {
    width: 100%;
    height: 14px;
    background: #1A1A2E;
    border: 2px solid #00FF41;
  }
  input[type=range]::-webkit-slider-thumb {
    -webkit-appearance: none;
    height: 28px;
    width: 44px;
    background: #FFE600;
    border: 3px solid #FF0055;
    cursor: pointer;
    margin-top: -9px;
  }
</style>
</head>
<body>
<div id="cabinet">
  <div class="hud">
    <div class="hud-box" id="lvlHud">LEVEL: 1 / 5</div>
    <div class="hud-box" id="scrHud">1UP: 0000</div>
    <div class="hud-box" id="livHud">♥♥♥</div>
    <div class="btn-group">
      <button class="action-btn" id="startBtn" onclick="startGame()">START</button>
      <button class="action-btn" id="stopBtn" onclick="stopGame()">STOP</button>
      <button class="action-btn" id="restartBtn" onclick="goToSetup()">RESTART</button>
    </div>
  </div>

  <canvas id="game" width="680" height="410" tabindex="1"></canvas>

  <div class="slider-panel">
    <span class="slider-label">◄ SLIDE TO MOVE CATCHER ►</span>
    <input type="range" id="paddleSlider" min="10" max="550" value="280">
  </div>
</div>

<script>
  const canvas = document.getElementById("game");
  const ctx = canvas.getContext("2d");
  const slider = document.getElementById("paddleSlider");

  const ALL_LEVELS = [
    { level: 1, target: 12, speed: 2.4 },
    { level: 2, target: 16, speed: 2.7 },
    { level: 3, target: 18, speed: 3.0 },
    { level: 4, target: 20, speed: 3.3 },
    { level: 5, target: 24, speed: 3.6 },
    { level: 6, target: 28, speed: 3.9 },
    { level: 7, target: 30, speed: 4.2 },
    { level: 8, target: 36, speed: 4.5 }
  ];

  const stars = Array.from({ length: 30 }, () => ({
    x: Math.random() * 680,
    y: Math.random() * 410,
    s: Math.random() < 0.5 ? 2 : 3,
    v: 0.4 + Math.random() * 0.7
  }));

  let totalLevels = 5;
  let levelIdx = 0;
  let score = 0;
  let lives = 3;
  let state = "SETUP"; // SETUP, PLAYING, LEVEL_STOP, STOPPED, GAME_OVER, WON
  let blink = 0;
  let factors = [];
  let found = new Set();
  let orb = null;
  let msg = "";
  let msgColor = "#00FF41";

  const paddle = { x: 280, y: 365, w: 120, h: 20, speed: 8 };
  const keys = { left: false, right: false };

  function getFactors(n) {
    const arr = [];
    for (let d = 1; d <= n; d++) if (n % d === 0) arr.push(d);
    return arr;
  }

  function updateHud() {
    const currentNum = Math.min(levelIdx + 1, totalLevels);
    document.getElementById("lvlHud").innerText = "LEVEL: " + currentNum + " / " + totalLevels;
    document.getElementById("scrHud").innerText = "1UP:" + String(score).padStart(4, "0");
    document.getElementById("livHud").innerText = "♥".repeat(Math.max(0, lives)) + "♡".repeat(Math.max(0, 3 - lives));
  }

  function spawnOrb() {
    const target = ALL_LEVELS[levelIdx].target;
    const unfound = factors.filter(f => !found.has(f));
    const nonFactors = [];
    for (let d = 2; d < target; d++) if (target % d !== 0) nonFactors.push(d);
    const val = (unfound.length > 0 && (Math.random() < 0.6 || nonFactors.length === 0))
      ? unfound[Math.floor(Math.random() * unfound.length)]
      : nonFactors[Math.floor(Math.random() * nonFactors.length)];
    orb = { x: Math.floor(Math.random() * (canvas.width - 90)) + 45, y: 112, r: 20, val: val, speed: ALL_LEVELS[levelIdx].speed };
  }

  function loadLevel(idx) {
    levelIdx = idx;
    const target = ALL_LEVELS[levelIdx].target;
    factors = getFactors(target);
    found = new Set();
    state = "PLAYING";
    msg = "LEVEL " + (levelIdx + 1) + " OF " + totalLevels + ": CATCH FACTORS OF " + target;
    msgColor = "#00F0FF";
    updateHud();
    spawnOrb();
  }

  function startGame() {
    score = 0;
    lives = 3;
    loadLevel(0);
  }

  function stopGame() {
    if (state === "PLAYING" || state === "LEVEL_STOP") {
      state = "STOPPED";
    }
  }

  function goToSetup() {
    score = 0;
    lives = 3;
    levelIdx = 0;
    state = "SETUP";
    updateHud();
  }

  slider.addEventListener("input", () => {
    paddle.x = Number(slider.value);
  });

  window.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") { e.preventDefault(); keys.left = true; }
    if (e.key === "ArrowRight") { e.preventDefault(); keys.right = true; }
  });
  window.addEventListener("keyup", (e) => {
    if (e.key === "ArrowLeft") keys.left = false;
    if (e.key === "ArrowRight") keys.right = false;
  });

  function movePaddle(clientX) {
    const rect = canvas.getBoundingClientRect();
    const x = (clientX - rect.left) * (canvas.width / rect.width);
    paddle.x = Math.max(10, Math.min(canvas.width - paddle.w - 10, x - paddle.w / 2));
    slider.value = Math.round(paddle.x);
  }

  canvas.addEventListener("mousemove", (e) => { if (state === "PLAYING") movePaddle(e.clientX); });
  canvas.addEventListener("touchmove", (e) => {
    e.preventDefault();
    if (state === "PLAYING" && e.touches.length > 0) movePaddle(e.touches[0].clientX);
  }, { passive: false });

  function handleCanvasTap(clientX, clientY) {
    const rect = canvas.getBoundingClientRect();
    const tapX = (clientX - rect.left) * (canvas.width / rect.width);
    const tapY = (clientY - rect.top) * (canvas.height / rect.height);

    if (state === "SETUP") {
      // Check if user tapped one of the 1..8 Level boxes
      for (let i = 1; i <= 8; i++) {
        const bx = 95 + (i - 1) * 62;
        const by = 185;
        if (tapX >= bx && tapX <= bx + 50 && tapY >= by && tapY <= by + 46) {
          totalLevels = i;
          updateHud();
          return;
        }
      }
      // Check if user tapped the START GAME button on screen
      if (tapY >= 265 && tapY <= 330) {
        startGame();
      }
      return;
    }

    if (state === "STOPPED" || state === "GAME_OVER" || state === "WON") {
      goToSetup();
      return;
    }

    if (state === "LEVEL_STOP") {
      if (tapY > 265) {
        stopGame();
      } else {
        loadLevel(levelIdx + 1);
      }
    }
  }

  canvas.addEventListener("click", (e) => handleCanvasTap(e.clientX, e.clientY));
  canvas.addEventListener("touchstart", (e) => {
    if (state !== "PLAYING" && e.touches.length > 0) {
      e.preventDefault();
      handleCanvasTap(e.touches[0].clientX, e.touches[0].clientY);
    } else if (e.touches.length > 0) {
      movePaddle(e.touches[0].clientX);
    }
  }, { passive: false });

  function update() {
    blink = (blink + 1) % 60;
    stars.forEach(st => { st.y += st.v; if (st.y > canvas.height) { st.y = 0; st.x = Math.random() * canvas.width; } });

    if (state !== "PLAYING") return;

    if (keys.left && paddle.x > 10) { paddle.x -= paddle.speed; slider.value = Math.round(paddle.x); }
    if (keys.right && paddle.x + paddle.w < canvas.width - 10) { paddle.x += paddle.speed; slider.value = Math.round(paddle.x); }

    orb.y += orb.speed;
    const hitX = orb.x + orb.r > paddle.x && orb.x - orb.r < paddle.x + paddle.w;
    const hitY = orb.y + orb.r > paddle.y && orb.y - orb.r < paddle.y + paddle.h;

    if (hitX && hitY) {
      const target = ALL_LEVELS[levelIdx].target, val = orb.val, q = Math.floor(target / val), r = target % val;
      if (r === 0) {
        if (!found.has(val)) {
          found.add(val);
          score += 100;
          msg = "HIT! " + target + " / " + val + " = " + q + " (REM 0)";
          msgColor = "#00FF41";
        } else {
          score += 20;
          msg = "BONUS! " + val + " ALREADY LOCKED +20";
          msgColor = "#FFE600";
        }
      } else {
        lives -= 1;
        msg = "MISS! " + target + " / " + val + " = " + q + " REM " + r;
        msgColor = "#FF0055";
      }

      updateHud();
      if (lives <= 0) { state = "GAME_OVER"; return; }
      if (found.size === factors.length) {
