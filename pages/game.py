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
    font-size: 11px;
    color: #00FF41;
  }
  .hud-box {
    background: #14181F;
    border: 2px solid #00FF41;
    padding: 6px 8px;
  }
  #stopBtn {
    background: #FF0055;
    color: #FFFFFF;
    border: 2px solid #FFFFFF;
    padding: 6px 10px;
    font-family: 'Press Start 2P', monospace;
    font-size: 10px;
    cursor: pointer;
  }
  #stopBtn:active { transform: translateY(2px); }
  canvas {
    width: 100%;
    height: auto;
    display: block;
    background: #050508;
    border: 2px solid #333;
    touch-action: none;
    image-rendering: pixelated;
  }
  .arcade-btns {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    margin-top: 10px;
  }
  .pad-btn {
    flex: 1;
    background: #1A1A2E;
    color: #00F0FF;
    border: 3px solid #00F0FF;
    padding: 14px 8px;
    font-family: 'Press Start 2P', monospace;
    font-size: 13px;
    cursor: pointer;
    box-shadow: 0 4px 0 #007799;
  }
  .pad-btn:active {
    background: #00F0FF;
    color: #050508;
    transform: translateY(3px);
    box-shadow: 0 1px 0 #007799;
  }
</style>
</head>
<body>
<div id="cabinet">
  <div class="hud">
    <div class="hud-box" id="lvlHud">LVL 1/8</div>
    <div class="hud-box" id="scrHud">1UP: 0000</div>
    <div class="hud-box" id="livHud">♥♥♥</div>
    <button id="stopBtn" onclick="stopGame()">STOP</button>
  </div>
  <canvas id="game" width="680" height="420" tabindex="1"></canvas>
  <div class="arcade-btns">
    <button class="pad-btn" id="leftBtn">◄ LEFT</button>
    <button class="pad-btn" id="rightBtn">RIGHT ►</button>
  </div>
</div>

<script>
  const canvas = document.getElementById("game");
  const ctx = canvas.getContext("2d");

  // Retro 8-bit Web Audio Synthesizer (No external sound files needed!)
  const AudioCtx = window.AudioContext || window.webkitAudioContext;
  let audioCtx = null;
  function beep(freq, duration, type = "square") {
    try {
      if (!audioCtx) audioCtx = new AudioCtx();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = type;
      osc.frequency.value = freq;
      gain.gain.setValueAtTime(0.08, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + duration);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start();
      osc.stop(audioCtx.currentTime + duration);
    } catch (e) {}
  }

  const LEVELS = [
    { level: 1, target: 12, speed: 2.5 },
    { level: 2, target: 16, speed: 2.8 },
    { level: 3, target: 18, speed: 3.1 },
    { level: 4, target: 20, speed: 3.4 },
    { level: 5, target: 24, speed: 3.7 },
    { level: 6, target: 28, speed: 4.0 },
    { level: 7, target: 30, speed: 4.3 },
    { level: 8, target: 36, speed: 4.6 }
  ];

  // Retro starfield background
  const stars = Array.from({ length: 35 }, () => ({
    x: Math.random() * 680,
    y: Math.random() * 420,
    s: Math.random() < 0.5 ? 2 : 3,
    v: 0.4 + Math.random() * 0.8
  }));

  let levelIdx = 0, score = 0, lives = 3, state = "PLAYING", blink = 0;
  let factors = [], found = new Set(), orb = null, msg = "", msgColor = "#00FF41";
  const paddle = { x: 280, y: 372, w: 120, h: 20, speed: 8 };
  const keys = { left: false, right: false };

  function getFactors(n) {
    const arr = [];
    for (let d = 1; d <= n; d++) if (n % d === 0) arr.push(d);
    return arr;
  }

  function updateHud() {
    document.getElementById("lvlHud").innerText = "LVL " + LEVELS[levelIdx].level + "/" + LEVELS.length;
    document.getElementById("scrHud").innerText = "1UP:" + String(score).padStart(4, "0");
    document.getElementById("livHud").innerText = "♥".repeat(Math.max(0, lives)) + "♡".repeat(Math.max(0, 3 - lives));
  }

  function spawnOrb() {
    const target = LEVELS[levelIdx].target;
    const unfound = factors.filter(f => !found.has(f));
    const nonFactors = [];
    for (let d = 2; d < target; d++) if (target % d !== 0) nonFactors.push(d);
    const val = (unfound.length > 0 && (Math.random() < 0.6 || nonFactors.length === 0))
      ? unfound[Math.floor(Math.random() * unfound.length)]
      : nonFactors[Math.floor(Math.random() * nonFactors.length)];
    orb = { x: Math.floor(Math.random() * (canvas.width - 90)) + 45, y: 105, r: 20, val: val, speed: LEVELS[levelIdx].speed };
  }

  function loadLevel(idx) {
    levelIdx = idx;
    const target = LEVELS[levelIdx].target;
    factors = getFactors(target);
    found = new Set();
    state = "PLAYING";
    msg = "CATCH ALL " + factors.length + " FACTORS OF " + target;
    msgColor = "#00F0FF";
    updateHud();
    spawnOrb();
  }

  function restartGame() {
    beep(523, 0.1);
    score = 0;
    lives = 3;
    loadLevel(0);
  }

  function stopGame() {
    if (state === "PLAYING" || state === "LEVEL_STOP") {
      beep(220, 0.2, "sawtooth");
      state = "STOPPED";
    }
  }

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
  }

  canvas.addEventListener("mousemove", (e) => { if (state === "PLAYING") movePaddle(e.clientX); });
  canvas.addEventListener("touchmove", (e) => {
    e.preventDefault();
    if (state === "PLAYING" && e.touches.length > 0) movePaddle(e.touches[0].clientX);
  }, { passive: false });

  function handleTap(clientX, clientY) {
    if (state === "STOPPED" || state === "GAME_OVER" || state === "WON") {
      restartGame();
      return;
    }
    if (state === "LEVEL_STOP") {
      const rect = canvas.getBoundingClientRect();
      const tapY = (clientY - rect.top) * (canvas.height / rect.height);
      if (tapY > 275) {
        stopGame();
      } else {
        beep(660, 0.12);
        loadLevel(levelIdx + 1);
      }
    }
  }

  canvas.addEventListener("click", (e) => handleTap(e.clientX, e.clientY));
  canvas.addEventListener("touchstart", (e) => {
    if (state !== "PLAYING" && e.touches.length > 0) {
      e.preventDefault();
      handleTap(e.touches[0].clientX, e.touches[0].clientY);
    } else if (e.touches.length > 0) {
      movePaddle(e.touches[0].clientX);
    }
  }, { passive: false });

  const lBtn = document.getElementById("leftBtn"), rBtn = document.getElementById("rightBtn");
  lBtn.addEventListener("mousedown", () => keys.left = true);
  lBtn.addEventListener("mouseup", () => keys.left = false);
  lBtn.addEventListener("mouseleave", () => keys.left = false);
  lBtn.addEventListener("touchstart", (e) => { e.preventDefault(); keys.left = true; });
  lBtn.addEventListener("touchend", () => keys.left = false);

  rBtn.addEventListener("mousedown", () => keys.right = true);
  rBtn.addEventListener("mouseup", () => keys.right = false);
  rBtn.addEventListener("mouseleave", () => keys.right = false);
  rBtn.addEventListener("touchstart", (e) => { e.preventDefault(); keys.right = true; });
  rBtn.addEventListener("touchend", () => keys.right = false);

  function update() {
    blink = (blink + 1) % 60;
    stars.forEach(st => { st.y += st.v; if (st.y > canvas.height) { st.y = 0; st.x = Math.random() * canvas.width; } });

    if (state !== "PLAYING") return;

    if (keys.left && paddle.x > 10) paddle.x -= paddle.speed;
    if (keys.right && paddle.x + paddle.w < canvas.width - 10) paddle.x += paddle.speed;

    orb.y += orb.speed;
    const hitX = orb.x + orb.r > paddle.x && orb.x - orb.r < paddle.x + paddle.w;
    const hitY = orb.y + orb.r > paddle.y && orb.y - orb.r < paddle.y + paddle.h;

    if (hitX && hitY) {
      const target = LEVELS[levelIdx].target, val = orb.val, q = Math.floor(target / val), r = target % val;
      if (r === 0) {
        if (!found.has(val)) {
          found.add(val);
          score += 100;
          msg = "HIT! " + target + " / " + val + " = " + q + " (REM 0)";
          msgColor = "#00FF41";
          beep(880, 0.12);
        } else {
          score += 20;
          msg = "BONUS! " + val + " ALREADY LOCKED +20";
          msgColor = "#FFE600";
          beep(660, 0.08);
        }
      } else {
        lives -= 1;
        msg = "MISS! " + target + " / " + val + " = " + q + " REM " + r;
        msgColor = "#FF0055";
        beep(150, 0.25, "sawtooth");
      }

      updateHud();
      if (lives <= 0) { state = "GAME_OVER"; return; }
      if (found.size === factors.length) {
        score += 250;
        updateHud();
        beep(1046, 0.25);
        state = (levelIdx + 1 < LEVELS.length) ? "LEVEL_STOP" : "WON";
        return;
      }
      spawnOrb();
    } else if (orb.y - orb.r > canvas.height) {
      spawnOrb();
    }
  }

  function draw() {
    const target = LEVELS[levelIdx].target;
    ctx.fillStyle = "#050508";
