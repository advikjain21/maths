import os
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame
import streamlit as st

import random
import streamlit as st
import streamlit.components.v1 as components

st.subheader("Factor Catcher - Class 5 Maths")
st.write(
    "Use your **Left (←) and Right (→) arrow keys** (or click/tap inside the"
    " box) to catch factors of the target number!"
)

game_html = """
<!DOCTYPE html>
<html>
<head>
<style>
  body {
    margin: 0;
    display: flex;
    justify-content: center;
    background-color: transparent;
    font-family: Arial, sans-serif;
  }
  canvas {
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    outline: none;
  }
</style>
</head>
<body>
<canvas id="gameCanvas" width="640" height="520" tabindex="1"></canvas>

<script>
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");
  canvas.focus();

  // Colors matching your Pygame code
  const WHITE = "#FFFFFF";
  const BG_COLOR = "#192030";
  const PLAYER_COLOR = "#46BE78";
  const ORB_COLOR = "#F0BE3C";
  const TEXT_COLOR = "#F0F0F0";
  const GOOD_COLOR = "#5AE682";
  const BAD_COLOR = "#F05A5A";

  // Game State
  const TARGETS =;
  let targetNum = TARGETS[Math.floor(Math.random() * TARGETS.length)];
  let score = 0;
  let lives = 3;
  let feedbackText = "Click game & use Left/Right arrows to catch factors!";
  let feedbackColor = TEXT_COLOR;

  // Player basket
  const player = { x: canvas.width / 2 - 55, y: canvas.height - 55, w: 110, h: 22, speed: 7 };
  const keys = { ArrowLeft: false, ArrowRight: false };

  function spawnOrb(target) {
    const factors = [];
    const nonFactors = [];
    for (let d = 1; d <= target; d++) {
      if (target % d === 0) factors.push(d);
      else if (d > 1) nonFactors.push(d);
    }
    let val;
    if (Math.random() < 0.5 || nonFactors.length === 0) {
      val = factors[Math.floor(Math.random() * factors.length)];
    } else {
      val = nonFactors[Math.floor(Math.random() * nonFactors.length)];
    }
    return {
      x: Math.floor(Math.random() * (canvas.width - 80)) + 40,
      y: -25,
      radius: 24,
      val: val,
      speed: 3.5
    };
  }

  let orb = spawnOrb(targetNum);

  // Keyboard & Mouse/Touch controls
  window.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft" || e.key === "ArrowRight") {
      e.preventDefault();
      keys[e.key] = true;
    }
    if ((e.key === "r" || e.key === "R") && lives <= 0) {
      score = 0;
      lives = 3;
      targetNum = TARGETS[Math.floor(Math.random() * TARGETS.length)];
      orb = spawnOrb(targetNum);
      feedbackText = "New game! Catch the factors.";
      feedbackColor = TEXT_COLOR;
    }
  });

  window.addEventListener("keyup", (e) => {
    if (e.key === "ArrowLeft" || e.key === "ArrowRight") {
      keys[e.key] = false;
    }
  });

  // Also allow moving basket with mouse/finger on mobile
  canvas.addEventListener("mousemove", (e) => {
    const rect = canvas.getBoundingClientRect();
    const mouseX = e.clientX - rect.left;
    player.x = Math.max(10, Math.min(canvas.width - player.w - 10, mouseX - player.w / 2));
  });

  function update() {
    if (lives <= 0) return;

    if (keys.ArrowLeft && player.x > 10) player.x -= player.speed;
    if (keys.ArrowRight && player.x + player.w < canvas.width - 10) player.x += player.speed;

    orb.y += orb.speed;

    // Collision check
    const hitX = orb.x + orb.radius > player.x && orb.x - orb.radius < player.x + player.w;
    const hitY = orb.y + orb.radius > player.y && orb.y - orb.radius < player.y + player.h;

    if (hitX && hitY) {
      const val = orb.val;
      const q = Math.floor(targetNum / val);
      const r = targetNum % val;

      if (r === 0) {
        score += 10;
        feedbackText = `Great! ${targetNum} ÷ ${val} = ${q} (remainder 0 → Factor!)`;
        feedbackColor = GOOD_COLOR;
        if (score % 30 === 0) {
          targetNum = TARGETS[Math.floor(Math.random() * TARGETS.length)];
        }
      } else {
        lives -= 1;
        feedbackText = `Oops! ${targetNum} ÷ ${val} = ${q} rem ${r} (Not a factor)`;
        feedbackColor = BAD_COLOR;
      }
      orb = spawnOrb(targetNum);
    } else if (orb.y - orb.radius > canvas.height) {
      orb = spawnOrb(targetNum);
    }
  }

  function draw() {
    ctx.fillStyle = BG_COLOR;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Header text
    ctx.fillStyle = WHITE;
    ctx.font = "bold 24px Arial";
    ctx.textAlign = "left";
    ctx.fillText(`Target Number: ${targetNum}`, 20, 38);

    ctx.font = "18px Arial";
    ctx.textAlign = "right";
    ctx.fillText(`Score: ${score}  |  Lives: ${lives}`, canvas.width - 20, 38);

    ctx.fillStyle = feedbackColor;
    ctx.textAlign = "left";
    ctx.fillText(feedbackText, 20, 72);

    if (lives > 0) {
      // Basket
      ctx.fillStyle = PLAYER_COLOR;
      ctx.beginPath();
      ctx.roundRect(player.x, player.y, player.w, player.h, 8);
      ctx.fill();

      // Falling number orb
      ctx.fillStyle = ORB_COLOR;
      ctx.beginPath();
      ctx.arc(orb.x, orb.y, orb.radius, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = BG_COLOR;
      ctx.font = "bold 22px Arial";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(orb.val, orb.x, orb.y);
    } else {
      ctx.fillStyle = BAD_COLOR;
      ctx.font = "bold 28px Arial";
      ctx.textAlign = "center";
      ctx.fillText(`Game Over! Final Score: ${score}`, canvas.width / 2, canvas.height / 2 - 15);

      ctx.fillStyle = WHITE;
      ctx.font = "20px Arial";
      ctx.fillText("Press R to play again", canvas.width / 2, canvas.height / 2 + 25);
    }
  }

  function loop() {
    update();
    draw();
    requestAnimationFrame(loop);
  }
  loop();
</script>
</body>
</html>
"""

components.html(game_html, height=540)
