"""So you're sure about… as a deck of flip cards, no sidebars.

Subjects and areas are chip rows across the top; each topic is a row of claim cards.
Tap a card to flip it to what the evidence shows, its caveat and its source.
Writes ../../index.html (or $OUTFILE).
"""
import json, os, sys, html
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from shell5 import FAMILY

P = json.load(open(os.path.join(here, 'sosureabout.json')))
S = []   # subjects → areas → topics → facts, compact
for f in P:
    areas = []
    for u in f['u']:
        topics = []
        for ti in u['t']:
            t = f['t'][ti]
            topics.append([t['t'], [[k['b'], k['f'], k.get('l', ''), k.get('src', ''), k.get('u', '')] for k in t['k']]])
        areas.append([u['n'], topics])
    S.append([f['n'], areas])
DATA = json.dumps(S, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
JERE = open(os.path.join(here, 'jere.txt')).read().strip()
base = os.environ.get('FAMBASE'); q = os.environ.get('FAMQ', '')
FAM = ''.join(f'<a href="{(base + fid + "/" + q) if base else fid + ".html"}"{" aria-current=\"true\"" if fid == "sosureabout" else ""}><b>{html.escape(fn)}</b><span>{html.escape(fnote)}</span></a>' for fid, fn, fnote in FAMILY)

PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>So you’re sure about…</title>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Inter:wght@400;500;600&display=swap">
<style>
:root{--f:Archivo,"Helvetica Neue",Arial,sans-serif;--t:Inter,"Helvetica Neue",Arial,sans-serif;--bg:#f4f2ec;--card:#fff;--ink:#151413;--soft:#3d3a35;--dim:#7c776d;--line:#e1ddd3;--acc:#ff4f1f;--acc2:#c43c10;--back:#151413;color-scheme:light}
*{box-sizing:border-box;min-width:0}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font:400 16px/1.55 var(--t);overflow-x:clip}
button{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer}
a{color:inherit}
.pad{padding-left:max(4vw,16px,env(safe-area-inset-left,0px));padding-right:max(4vw,16px,env(safe-area-inset-right,0px))}
header.top{position:sticky;top:0;z-index:10;background:#0d0d0d;color:#fff;border-bottom:3px solid var(--acc);padding-top:env(safe-area-inset-top,0px)}
.bar{display:flex;align-items:center;gap:16px;height:60px}
.bar h1{margin:0;font:800 21px/1 var(--f);font-stretch:108%;text-transform:uppercase;letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1}
.bar h1 button{text-transform:inherit}
.bar h1 em{font-style:normal;color:#ff7a45}
.srch{position:relative;width:min(300px,36vw)}
.srch input{width:100%;background:transparent;border:0;border-bottom:1px solid #555;color:#fff;font:15px var(--t);padding:8px 4px 8px 26px;outline:none}
.srch input:focus{border-color:var(--acc)}
.srch svg{position:absolute;left:2px;top:11px;width:15px;height:15px;stroke:#aaa}
.fam{position:relative}
.fam>button{width:36px;height:36px;display:grid;place-items:center;border-radius:6px}.fam>button:hover{background:#222}
.fam .menu{position:absolute;top:44px;left:0;background:#fff;color:var(--ink);border-radius:10px;box-shadow:0 14px 40px rgba(0,0,0,.3);padding:6px;width:300px;display:none}
.fam.open .menu{display:block}
.fam .menu a{display:block;padding:8px 10px;border-radius:6px;text-decoration:none}.fam .menu a:hover{background:#f1efe9}
.fam .menu a[aria-current]{background:#fff1ea}
.fam .menu b{display:block;font-weight:700;font-size:14.5px}.fam .menu span{font-size:12.5px;color:var(--dim)}
.crumb{display:inline-block;margin:0 0 8px;font-weight:500;font-size:14px;color:var(--dim)}.crumb:hover{color:var(--ink)}
main{padding-block:26px 60px;max-width:1180px;margin:0 auto}
h1.pg{font:600 clamp(32px,4.2vw,48px)/1.06 var(--f);letter-spacing:-.02em;margin:0 0 10px}
.lede{max-width:64ch;font-size:17.5px;line-height:1.55;color:var(--soft);margin:0 0 26px}
.lede b{color:var(--ink);font-weight:600}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px;margin-bottom:40px}
.tile{display:flex;flex-direction:column;gap:10px;text-align:left;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px 18px;transition:border-color .15s,transform .12s}
.tile:hover{border-color:var(--ink);transform:translateY(-1px)}
.tile b{font:600 18px/1.25 var(--f);letter-spacing:-.01em}
.tile .n{font-size:13px;color:var(--dim)}
.tile q{font-size:14.5px;line-height:1.4;color:var(--soft);quotes:"“" "”"}
.tile .ar{margin-top:auto;font-weight:600;font-size:13px;color:var(--acc2)}
.jump{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 30px}
.jump button{padding:6px 12px;border-radius:999px;border:1px solid var(--line);background:var(--card);font-weight:500;font-size:14px}.jump button:hover{border-color:var(--ink)}
.area{margin:0 0 44px;scroll-margin-top:84px}
.area>h2{display:flex;align-items:baseline;gap:14px;margin:0 0 4px;padding-bottom:10px;border-bottom:1.5px solid var(--ink);font:600 24px/1.15 var(--f);letter-spacing:-.015em}
.area>h2 span{font:500 13px var(--f);color:var(--dim);letter-spacing:0}
.area>h2 button{margin-left:auto;font:500 13px var(--t);color:var(--acc2)}
.topic{margin:18px 0 0}
.topic h3{margin:0;padding:8px 0;font:600 11.5px var(--t);letter-spacing:.06em;text-transform:uppercase;color:var(--dim)}
.r{border-top:1px solid var(--line)}
.r .q{display:grid;grid-template-columns:minmax(0,1fr) 22px;gap:16px;align-items:center;width:100%;text-align:left;padding:13px 2px}
.r .q span:first-child{font:500 16.5px/1.4 var(--t);letter-spacing:-.006em}
.r .q:hover span:first-child{color:var(--acc2)}
.r .pm{position:relative;width:22px;height:22px;border-radius:50%;border:1.5px solid var(--line)}
.r .pm::before,.r .pm::after{content:"";position:absolute;left:5px;right:5px;top:9.5px;height:1.5px;background:var(--ink);transition:transform .2s}
.r .pm::after{transform:rotate(90deg)}
.r.on .pm{background:var(--ink);border-color:var(--ink)}.r.on .pm::before,.r.on .pm::after{background:#fff}.r.on .pm::after{transform:rotate(0)}
.r .a{display:none;padding:0 2px 18px;max-width:72ch}
.r.on .a{display:block;animation:dn .25s ease}
@keyframes dn{0%{opacity:0;transform:translateY(-4px)}100%{opacity:1;transform:none}}
.r .a .lb{display:block;font:600 11px var(--t);letter-spacing:.08em;text-transform:uppercase;color:var(--acc2);margin-bottom:4px}
.r .a p{margin:0;font-size:16.5px;line-height:1.55;color:var(--ink)}
.r .a .cv{margin-top:10px;padding:8px 12px;background:#fbeee6;border-radius:6px;font-size:14px;line-height:1.45;color:#6b3a1f}
.r .a .ft{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:10px;font-size:13.5px;color:var(--dim)}
.r .a .ft a{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--line)}.r .a .ft a:hover{border-color:var(--acc)}
.r .a .ft .cp{cursor:pointer;border-bottom:1px dotted var(--line)}.r .a .ft .cp:hover{color:var(--ink)}
.r .wh{display:block;font:400 12.5px var(--t);color:var(--dim);margin-top:2px}
.try h2{font:900 22px var(--f);margin:0 0 6px}
.empty{color:var(--dim);padding:30px 0}
.more{display:block;margin:16px 0 0;padding:10px 18px;border:1.5px solid var(--ink);border-radius:999px;font-weight:600}
footer{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-block:22px calc(28px + env(safe-area-inset-bottom,0px));border-top:1px solid var(--line);font-size:13.5px;color:var(--dim)}
footer a{text-decoration:none}footer a:hover{color:var(--ink)}
footer img{width:18px;height:18px;border-radius:50%;vertical-align:-4px;margin-right:6px}
@media (max-width:640px){.bar{height:auto;flex-wrap:wrap;padding-block:10px}.bar h1{font-size:18px;flex-basis:calc(100% - 52px)}.srch{width:100%;order:3}.grid{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){.cd.pop{animation:none}.cd{transition:none}}
</style></head>
<body>
<header class="top pad"><div class="bar">
 <div class="fam"><button aria-label="More sites" aria-expanded="false"><svg width="18" height="14" viewBox="0 0 18 14" fill="none" stroke="#fff" stroke-width="1.8"><path d="M1 1h16M1 7h16M1 13h16"/></svg></button><div class="menu">__FAM__</div></div>
 <h1 id="say"></h1>
 <label class="srch"><svg viewBox="0 0 16 16" fill="none" stroke-width="1.8"><circle cx="7" cy="7" r="5"/><path d="m11 11 4 4"/></svg><input id="q" type="search" placeholder="Search 2,269 claims" autocomplete="off" aria-label="Search"></label>
</div></header>
<main class="pad" id="main"></main>
<footer class="pad"><span><img src="__JERE__" alt="">made by Jere</span><span>Every claim links its source · <a href="https://jere.ing/sites/">More sites →</a></span></footer>
<script>
{
const S=__DATA__;
const $=s=>document.querySelector(s);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fold=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
const ALL=[];S.forEach((s,si)=>s[1].forEach((a,ai)=>a[1].forEach((t,ti)=>t[1].forEach((k,ki)=>ALL.push({n:ALL.length,si,ai,ti,k,t:t[0],_f:fold([k[0],k[1],k[2],k[3],t[0],a[0]].join(' '))})))));
let st={si:-1,ai:0,q:''};$('#q').placeholder=`Search ${ALL.length.toLocaleString()} claims`;
const OPEN=new Set();
const id=f=>String(f.n);
function row(f,where){const k=f.k,on=OPEN.has(id(f));
 return `<div class="r${on?' on':''}" data-id="${id(f)}"><button class="q" aria-expanded="${on}"><span>“${esc(k[0])}”${where?`<span class="wh">${esc(S[f.si][0])} · ${esc(S[f.si][1][f.ai][0])}</span>`:''}</span><span class="pm" aria-hidden="true"></span></button>
 <div class="a"><span class="lb">What the evidence shows</span><p>${esc(k[1])}</p>${k[2]?`<div class="cv">⚠ ${esc(k[2])}</div>`:''}<div class="ft">${k[3]?(k[4]?`<a href="${esc(k[4])}" target="_blank" rel="noopener">${esc(k[3])} ↗</a>`:`<span>${esc(k[3])}</span>`):''}<span class="cp" role="button" tabindex="0" data-cp>Copy</span></div></div></div>`}
const byId=new Map();ALL.forEach(f=>byId.set(id(f),f));
function say(){const h=$('#say');if(st.q)h.innerHTML=`So you’re sure about <em>“${esc(st.q)}”</em>?`;else if(st.si<0)h.innerHTML='So you’re sure about…';else h.innerHTML=`So you’re sure about <em>${esc(S[st.si][0].split(/,| and /)[0])}</em>?`;document.title=h.textContent}
let shown=60;
const rnd=a=>a[Math.floor(Math.random()*a.length)];
function body(){const m=$('#main');
 if(st.q){const Q=fold(st.q);const L=ALL.filter(f=>f._f.includes(Q));
  m.innerHTML=`<button class="crumb" data-s="-1">← All subjects</button><h1 class="pg">“${esc(st.q)}”</h1>`+(L.length?`<p class="lede"><b>${L.length}</b> thing${L.length===1?'':'s'} people say match. Open one to see the evidence.</p>${L.slice(0,shown).map(f=>row(f,true)).join('')}${L.length>shown?`<button class="more" data-more>Show more</button>`:''}`:`<p class="empty">Nothing matches.</p>`);return}
 if(st.si<0){const tiles=S.map((s,si)=>{const L=ALL.filter(f=>f.si===si);return `<button class="tile" data-s="${si}"><b>${esc(s[0])}</b><span class="n">${L.length} claims · ${s[1].length} areas</span><q>${esc(rnd(L).k[0])}</q><span class="ar">Open →</span></button>`}).join('');
    m.innerHTML=`<h1 class="pg">Things people are sure about</h1><p class="lede">Each line here is something people say with confidence. <b>Open it</b> to see what the evidence actually shows, the catch, and the source. ${ALL.length.toLocaleString()} claims in ${S.length} subjects.</p><div class="tiles">${tiles}</div>`;return}
 const s=S[st.si];
 m.innerHTML=`<button class="crumb" data-s="-1">← All subjects</button><h1 class="pg">${esc(s[0])}</h1><p class="lede">${ALL.filter(f=>f.si===st.si).length} things people say. Open any line for the evidence.</p>
 <div class="jump">${s[1].map((a,ai)=>`<button data-to="${ai}">${esc(a[0])}</button>`).join('')}</div>`+
 s[1].map((a,ai)=>`<section class="area" id="ar${ai}"><h2>${esc(a[0])}<span>${a[1].reduce((n,t)=>n+t[1].length,0)}</span><button data-all="${ai}">Open all</button></h2>${a[1].map((t,ti)=>`<div class="topic"><h3>${esc(t[0])}</h3>${ALL.filter(f=>f.si===st.si&&f.ai===ai&&f.ti===ti).map(f=>row(f,false)).join('')}</div>`).join('')}</section>`).join('')}
function render(){say();body();try{history.replaceState(null,'',st.q?'#q='+encodeURIComponent(st.q):st.si<0?location.pathname+location.search:'#s='+st.si)}catch(e){}}
document.addEventListener('click',e=>{
 const fam=e.target.closest('.fam>button');if(fam){const w=fam.parentNode;w.classList.toggle('open');fam.setAttribute('aria-expanded',w.classList.contains('open'));return}
 if(!e.target.closest('.fam'))document.querySelector('.fam').classList.remove('open');
 const cp=e.target.closest('[data-cp]');if(cp){const f=byId.get(cp.closest('.r').dataset.id);const t=f.k[1]+(f.k[3]?' ('+f.k[3]+(f.k[4]?', '+f.k[4]:'')+')':'');try{navigator.clipboard.writeText(t).then(()=>{cp.textContent='Copied ✓';setTimeout(()=>cp.textContent='Copy',1400)})}catch(x){}return}
 const s=e.target.closest('[data-s]');if(s){st={si:+s.dataset.s,ai:0,q:''};$('#q').value='';shown=60;render();scrollTo({top:0});return}
 const to=e.target.closest('[data-to]');if(to){document.getElementById('ar'+to.dataset.to).scrollIntoView({behavior:'smooth'});return}
 const al=e.target.closest('[data-all]');if(al){const sec=al.closest('.area');const rows=[...sec.querySelectorAll('.r')];const allOn=rows.every(r=>r.classList.contains('on'));rows.forEach(r=>{r.classList.toggle('on',!allOn);r.querySelector('.q').setAttribute('aria-expanded',!allOn);allOn?OPEN.delete(r.dataset.id):OPEN.add(r.dataset.id)});al.textContent=allOn?'Open all':'Close all';return}
 if(e.target.closest('[data-more]')){shown+=60;body();return}
 const q=e.target.closest('.r .q');if(q){const r=q.closest('.r');const on=!r.classList.contains('on');r.classList.toggle('on',on);q.setAttribute('aria-expanded',on);on?OPEN.add(r.dataset.id):OPEN.delete(r.dataset.id)}
});
document.addEventListener('keydown',e=>{if(e.key==='/'&&document.activeElement!==$('#q')){e.preventDefault();$('#q').focus()}else if(e.key==='Escape'&&st.q){$('#q').value='';st.q='';render()}});
let tq;$('#q').addEventListener('input',e=>{clearTimeout(tq);tq=setTimeout(()=>{st.q=e.target.value.trim();shown=60;if(!st.q&&st.si<0)st.si=-1;render()},140)});
const h=decodeURIComponent(location.hash.slice(1));let m;
if((m=h.match(/^[as]=(\d+)/))&&S[+m[1]])st={si:+m[1],ai:0,q:''};else if((m=h.match(/^q=(.+)$/))){st.q=m[1];$('#q').value=m[1]}
render();
}
</script>
</body></html>'''
out = os.environ.get('OUTFILE', os.path.join(here, '..', '..', 'index.html'))
open(out, 'w').write(PAGE.replace('__DATA__', DATA).replace('__FAM__', FAM).replace('__JERE__', JERE))
print('wrote', out, os.path.getsize(out))
