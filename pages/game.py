import streamlit as st
import streamlit.components.v1 as components

st.title("🕹️ Factor Catcher 1985")
components.html("""<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<style>*{box-sizing:border-box;user-select:none}body{margin:0;background:transparent;font-family:monospace;color:#0f4;display:flex;justify-content:center}
#cab{width:100%;max-width:680px;background:#0b0c10;border:4px solid #0f4;padding:8px}
.hud{display:flex;justify-content:space-between;align-items:center;gap:4px;margin-bottom:6px;flex-wrap:wrap;font-size:13px;font-weight:bold}
.box{background:#14181f;border:2px solid #0f4;padding:4px 8px}
button{color:#fff;border:2px solid #fff;padding:5px 8px;font-family:monospace;font-weight:bold;cursor:pointer}
canvas{width:100%;height:auto;display:block;background:#050508;border:2px solid #333;touch-action:none}
.sld{margin-top:8px;background:#14181f;border:2px solid #0ff;padding:8px;text-align:center;color:#0ff;font-size:12px;font-weight:bold}
input[type=range]{width:100%;margin-top:6px;accent-color:#fe0}</style></head><body>
<div id="cab"><div class="hud"><div class="box" id="hL">LVL 1/5</div><div class="box" id="hS">SCORE:0</div><div class="box" id="hH">♥♥♥</div>
<div><button style="background:#0a4" onclick="startG()">START</button> <button style="background:#f05" onclick="stopG()">STOP</button> <button style="background:#08c" onclick="setupG()">RESTART</button></div></div>
<canvas id="c" width="640" height="380"></canvas>
<div class="sld">◄ SLIDE TO MOVE CATCHER ►<input type="range" id="sl" min="10" max="510" value="260"></div></div>
<script>
const c=document.getElementById("c"),x=c.getContext("2d"),sl=document.getElementById("sl");
const LVLS=[12,16,18,20,24,28,30,36];
let tot=5,idx=0,scr=0,liv=3,st="SETUP",fac=[],fnd=new Set(),orb=null,msg="",mc="#0f4";
const pad={x:260,y:340,w:120,h:18};
const getF=n=>{let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a};
function hud(){document.getElementById("hL").innerText="LVL "+(Math.min(idx+1,tot))+"/"+tot;document.getElementById("hS").innerText="SCORE:"+scr;document.getElementById("hH").innerText="♥".repeat(Math.max(0,liv))+"♡".repeat(Math.max(0,3-liv))}
function spn(){let t=LVLS[idx],u=fac.filter(f=>!fnd.has(f)),nf=[];for(let d=2;d<t;d++)if(t%d!==0)nf.push(d);
let v=(u.length&&(Math.random()<0.6||!nf.length))?u[Math.floor(Math.random()*u.length)]:nf[Math.floor(Math.random()*nf.length)];
orb={x:Math.random()*(c.width-80)+40,y:95,r:19,v:v,sp:2.3+idx*0.3}}
function load(i){idx=i;let t=LVLS[idx];fac=getF(t);fnd=new Set();st="PLAY";msg="GOING ON: LEVEL "+(idx+1)+"/"+tot+" - CATCH FACTORS OF "+t;mc="#0ff";hud();spn()}
function startG(){scr=0;liv=3;load(0)}
function stopG(){if(st==="PLAY"||st==="LSTOP")st="STOP"}
function setupG(){scr=0;liv=3;idx=0;st="SETUP";hud()}
sl.oninput=()=>pad.x=+sl.value;
function mv(cx){let r=c.getBoundingClientRect();pad.x=Math.max(10,Math.min(c.width-pad.w-10,(cx-r.left)*(c.width/r.width)-pad.w/2));sl.value=Math.round(pad.x)}
c.onmousemove=e=>{if(st==="PLAY")mv(e.clientX)};
c.ontouchmove=e=>{e.preventDefault();if(st==="PLAY"&&e.touches[0])mv(e.touches[0].clientX)};
function tap(cx,cy){let r=c.getBoundingClientRect(),tx=(cx-r.left)*(c.width/r.width),ty=(cy-r.top)*(c.height/r.height);
if(st==="SETUP"){for(let i=1;i<=8;i++){let bx=75+(i-1)*62;if(tx>=bx&&tx<=bx+50&&ty>=165&&ty<=210){tot=i;hud();return}}if(ty>=240&&ty<=300)startG();return}
if(st==="STOP"||st==="OVER"||st==="WON"){setupG();return}
if(st==="LSTOP"){if(ty>245)stopG();else load(idx+1)}}
c.onclick=e=>tap(e.clientX,e.clientY);
c.ontouchstart=e=>{if(st!=="PLAY"&&e.touches[0]){e.preventDefault();tap(e.touches[0].clientX,e.touches[0].clientY)}else if(e.touches[0])mv(e.touches[0].clientX)};
function upd(){if(st!=="PLAY")return;orb.y+=orb.sp;
if(orb.x+orb.r>pad.x&&orb.x-orb.r<pad.x+pad.w&&orb.y+orb.r>pad.y&&orb.y-orb.r<pad.y+pad.h){
let t=LVLS[idx],v=orb.v,q=Math.floor(t/v),r=t%v;
if(r===0){if(!fnd.has(v)){fnd.add(v);scr+=100;msg="HIT! "+t+"/"+v+"="+q+" (REM 0)";mc="#0f4"}else{scr+=20;msg="BONUS +20!";mc="#fe0"}}
else{liv--;msg="MISS! "+t+"/"+v+"="+q+" REM "+r;mc="#f05"}
hud();if(liv<=0){st="OVER";return}if(fnd.size===fac.length){scr+=250;hud();st=(idx+1<tot)?"LSTOP":"WON";return}spn()
}else if(orb.y-orb.r>c.height)spn()}
function drw(){x.fillStyle="#050508";x.fillRect(0,0,c.width,c.height);
if(st==="SETUP"){x.textAlign="center";x.fillStyle="#fe0";x.font="bold 24px monospace";x.fillText("FACTOR CATCHER 1985",320,65);
x.fillStyle="#0ff";x.font="bold 16px monospace";x.fillText("SELECT NUMBER OF LEVELS:",320,130);
for(let i=1;i<=8;i++){let bx=75+(i-1)*62,ok=i===tot;x.fillStyle=ok?"#0f4":"#1a1a2e";x.fillRect(bx,165,50,45);x.strokeStyle="#fff";x.strokeRect(bx,165,50,45);x.fillStyle=ok?"#000":"#fff";x.font="bold 20px monospace";x.fillText(i,bx+25,195)}
x.fillStyle="#0f4";x.fillRect(160,245,320,50);x.fillStyle="#000";x.font="bold 20px monospace";x.fillText("► START ("+tot+" LEVELS)",320,277)
}else if(st==="PLAY"){let t=LVLS[idx];x.strokeStyle="#0f4";x.strokeRect(10,8,620,76);
x.textAlign="left";x.fillStyle="#fe0";x.font="bold 18px monospace";x.fillText("TARGET: "+t,20,32);
x.textAlign="right";x.fillStyle="#0f4";x.font="bold 15px monospace";x.fillText("GOING ON: LVL "+(idx+1)+"/"+tot,620,32);
let sx=165;fac.forEach(f=>{let ok=fnd.has(f);x.fillStyle=ok?"#0f4":"#1a1a2e";x.fillRect(sx,15,28,22);x.fillStyle=ok?"#000":"#0ff";x.textAlign="center";x.font="bold 14px monospace";x.fillText(ok?f:"?",sx+14,31);sx+=33});
x.textAlign="left";x.fillStyle=mc;x.font="bold 14px monospace";x.fillText(msg,20,72);
x.fillStyle="#fe0";x.fillRect(orb.x-orb.r,orb.y-orb.r,orb.r*2,orb.r*2);x.fillStyle="#000";x.textAlign="center";x.font="bold 18px monospace";x.fillText(orb.v,orb.x,orb.y+6);
x.fillStyle="#0ff";x.fillRect(pad.x,pad.y,pad.w,pad.h)
}else if(st==="LSTOP"){x.textAlign="center";x.fillStyle="#0f4";x.font="bold 22px monospace";x.fillText("LEVEL "+(idx+1)+" OF "+tot+" CLEAR!",320,115);
x.fillStyle="#fe0";x.font="15px monospace";x.fillText("FACTORS: ["+fac.join(", ")+"]",320,150);
x.fillStyle="#0f4";x.fillRect(150,180,340,46);x.fillStyle="#000";x.font="bold 16px monospace";x.fillText("► TAP FOR LEVEL "+(idx+2)+"/"+tot,320,209);
x.fillStyle="#f05";x.fillRect(150,245,340,44);x.fillStyle="#fff";x.fillText("■ STOP GAME HERE",320,273)
}else{x.textAlign="center";x.fillStyle=st==="WON"?"#0f4":(st==="STOP"?"#fe0":"#f05");x.font="bold 24px monospace";
x.fillText(st==="WON"?"ALL "+tot+" LEVELS CLEAR!":(st==="STOP"?"GAME STOPPED":"GAME OVER"),320,120);
x.fillStyle="#fff";x.font="bold 16px monospace";x.fillText("FINAL SCORE: "+scr+" | LEVEL "+(idx+1)+"/"+tot,320,165);
x.fillStyle="#0ff";x.fillRect(140,215,360,50);x.fillStyle="#000";x.font="bold 16px monospace";x.fillText("🔄 TAP TO CHOOSE LEVELS & RESTART",320,246)}}
function loop(){upd();drw();requestAnimationFrame(loop)}hud();loop();
</script></body></html>""", height=510)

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
