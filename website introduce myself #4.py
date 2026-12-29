"""Personal profile website.
Install : pip install flask
Run     : python run_profil.py
Open    : http://127.0.0.1:5000
"""
import os
import webbrowser
from threading import Timer

from flask import Flask, send_from_directory

FOLDER = os.path.dirname(os.path.abspath(__file__))

HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Marcellinus Kevin Anggasana Marbun</title>
<link href="https://fonts.googleapis.com/css2?family=Exo+2:wght@400;800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Exo 2',sans-serif;color:#eaf4ff;line-height:1.6;min-height:100vh;
 background:radial-gradient(circle at 70% 10%,#12408f,#06153d 45%,#020818) fixed}
canvas{position:fixed;inset:0;z-index:-1}
#gate{position:fixed;inset:0;z-index:9;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;
 background:radial-gradient(circle,#0e2e6e,#020612);transition:opacity .7s,visibility .7s}
#gate.terbuka{opacity:0;visibility:hidden}
#scanner{position:relative;width:150px;height:150px;border-radius:50%;overflow:hidden;cursor:pointer;
 border:2px solid #7fd4ff66;background:#0a2355;touch-action:none;user-select:none;-webkit-user-select:none}
#scanner svg{width:96px;margin-top:25px;fill:none;stroke:#7fd4ff;stroke-width:3.2;stroke-linecap:round}
#scanner.scan{box-shadow:0 0 55px #7fd4ffaa}
#scanner.scan::after{content:"";position:absolute;left:0;right:0;height:4px;background:#fff;box-shadow:0 0 18px #7fd4ff;animation:pindai 1s infinite alternate}
@keyframes pindai{from{top:8%}to{top:88%}}
.bar{width:220px;height:6px;background:#7fd4ff33;border-radius:9px;overflow:hidden}
#isi{height:100%;width:0;background:#7fd4ff}
main{max-width:860px;margin:auto;padding:40px 20px}
header{min-height:80vh;display:flex;flex-wrap:wrap;gap:48px;align-items:center;justify-content:center}
h1{font-size:clamp(2rem,6vw,3.4rem);line-height:1.15;margin-bottom:16px}
h2{color:#7fd4ff;margin-bottom:24px}
.teks{flex:1 1 300px}
.foto{width:240px;height:240px;border-radius:50%;overflow:hidden;border:4px solid #7fd4ff;box-shadow:0 0 50px #2d8cff;
 background:#0b2a6b;display:grid;place-items:center;font-size:4rem;font-weight:800;position:relative}
.foto img{position:absolute;width:100%;height:100%;object-fit:cover}
ol{list-style:none;border-left:2px solid #2d6fd6}
li{position:relative;padding:0 0 32px 28px}
li::before{content:"";position:absolute;left:-10px;top:4px;width:18px;height:18px;border-radius:50%;background:#7fd4ff;box-shadow:0 0 16px #7fd4ff}
.sosmed{display:flex;flex-wrap:wrap;gap:16px}
.sosmed a{color:#eaf4ff;text-decoration:none;border:2px solid #7fd4ff;border-radius:99px;padding:8px 24px}
.sosmed a:hover,.sosmed a:focus-visible{background:#7fd4ff;color:#06153d}
</style>
</head>
<body>
<div id="gate">
  <div id="scanner" role="button" tabindex="0" aria-label="Hold to scan your fingerprint">
    <svg viewBox="0 0 100 100"><path d="M50 18C32 18 18 32 18 50c0 14 4 24 10 32M50 18c18 0 32 14 32 32 0 8-2 15-5 22M27 50c0-13 10-23 23-23s23 10 23 23c0 12-4 21-9 29M36 50c0-8 6-14 14-14s14 6 14 14c0 12-5 23-12 31M45 50c0-7 10-7 10 0 0 10-4 21-10 30"/></svg>
  </div>
  <div class="bar"><div id="isi"></div></div>
  <p id="status">Hold the fingerprint to open the profile</p>
</div>
<canvas id="angkasa" aria-hidden="true"></canvas>
<main>
  <header>
    <div class="foto">MK
      <img src="foto.jpg" alt="Photo of Marcellinus Kevin" referrerpolicy="no-referrer"
        onerror="if(!this.dataset.c){this.dataset.c=1;this.src='https://lh3.googleusercontent.com/d/1opIya-MgzGYcPdNa4EWwMQG8EHzNyS7_=w800'}else{this.remove()}">
    </div>
    <div class="teks">
      <h1>Marcellinus Kevin Anggasana Marbun</h1>
      <p>Halo! I am Marcellinus Kevin, you can call me Kevin. I am an undergraduate student of Data Science at Sumatera Institute of Technology.</p>
      <p>Born in Bekasi, June 6, 2007 (<span id="umur"></span> years old)</p>
    </div>
  </header>
  <section>
    <h2>Education history</h2>
    <ol>
      <li><h3>STRADA Budi Luhur Elementary School, Bekasi</h3><p>2013 - 2019</p></li>
      <li><h3>STRADA Budi Luhur Junior High School, Bekasi</h3><p>2019 - 2022</p></li>
      <li><h3>Yadika 13 Senior High School</h3><p>2022 - 2025</p></li>
      <li><h3>Sumatera Institute of Technology</h3><p>Present</p></li>
    </ol>
  </section>
  <section>
    <h2>Social media</h2>
    <p class="sosmed">
      <a href="https://www.instagram.com/superr_kev1n" target="_blank" rel="noopener noreferrer" referrerpolicy="no-referrer">Instagram</a>
      <a href="https://www.linkedin.com/in/marcellinuskev1n" target="_blank" rel="noopener noreferrer" referrerpolicy="no-referrer">LinkedIn</a>
      <a href="https://github.com/kevinmarbun" target="_blank" rel="noopener noreferrer" referrerpolicy="no-referrer">GitHub</a>
    </p>
  </section>
</main>
<script>
const $=id=>document.getElementById(id);
const n=new Date();
$('umur').textContent=n.getFullYear()-2007-(n<new Date(n.getFullYear(),5,6)?1:0);

let p=0,timer=null,selesai=false;
function mulai(e){
  e.preventDefault();
  if(selesai||timer)return;
  $('scanner').classList.add('scan');$('status').textContent='Scanning fingerprint...';
  timer=setInterval(()=>{
    p+=2.5;$('isi').style.width=p+'%';
    if(p>=100){selesai=true;clearInterval(timer);$('status').textContent='Access granted ✓';
      setTimeout(()=>$('gate').classList.add('terbuka'),450);}
  },35);
}
function batal(){
  if(selesai)return;
  clearInterval(timer);timer=null;p=0;$('isi').style.width='0';
  $('scanner').classList.remove('scan');$('status').textContent='Hold the fingerprint to open the profile';
}
$('scanner').addEventListener('pointerdown',mulai);
$('scanner').addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' ')mulai(e)});
['pointerup','pointercancel','keyup'].forEach(t=>addEventListener(t,batal));
$('scanner').addEventListener('contextmenu',e=>e.preventDefault());

const c=$('angkasa'),x=c.getContext('2d');
const diam=matchMedia('(prefers-reduced-motion: reduce)').matches;
const bintang=Array.from({length:160},()=>[Math.random(),Math.random(),Math.random()*1.5+.3]);
const benda=['🚀','🛸','🪐','🛰️','☄️','🌍'].map((i,k)=>[i,k/6,Math.random()]);
function gambar(t){
  const W=c.width=innerWidth,H=c.height=innerHeight;
  x.fillStyle='#cfe8ff';
  for(const [a,b,r] of bintang){x.globalAlpha=.6+.4*Math.sin(t/700+a*50);x.beginPath();x.arc(a*W,(b*H+t*r*.008)%H,r,0,7);x.fill();}
  x.globalAlpha=.8;x.font='34px serif';
  for(const [i,a,b] of benda)x.fillText(i,(a*W+t*.02)%(W+60)-40,b*H+Math.sin(t/900+a*9)*20);
  if(!diam)requestAnimationFrame(gambar);
}
gambar(0);
</script>
</body>
</html>
"""

app = Flask(__name__)


@app.route("/")
def home():
    return HTML


@app.route("/foto.jpg")
def photo():
    return send_from_directory(FOLDER, "foto.jpg")


if __name__ == "__main__":
    Timer(1.2, webbrowser.open, ["http://127.0.0.1:5000"]).start()
    app.run(debug=False)