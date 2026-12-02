import json,sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from shell5 import page4
P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sosureabout.json')))
tree=[];units=[]
for fi,f in enumerate(P):
    g={'n':f['n'],'i':f.get('sg',''),'items':[]}
    for ui,u in enumerate(f['u']):
        iid=f'{fi}.{ui}'; g['items'].append({'id':iid,'n':u['n']})
        for ti in u['t']:
            t=f['t'][ti]
            for k in t['k']:
                units.append({'it':iid,'g':t['t'],'k':t.get('g',''),'b':k['b'],'f':k['f'],'l':k.get('l',''),'s':k.get('src',''),'u':k.get('u','')})
    tree.append(g)
site={'tree':tree,'units':units,'noun':['fact','facts'],'by':'subject',
 'INTRO':'What people say, and what the evidence actually shows. Every fact comes with its caveat and a link to the source, so you can check it before you use it.'}
theme=r'''
:root{--bg:#f6f5ef;--fg:#0d0d0d;--fg2:#1f1f1c;--dim:#5f5d57;--line:#d6d3c9;--line2:#e6e3da;--acc:#c4320a;--hov:#efede5;--sel:#fff;--hl:#ffd2c4;--panel:#fff;
--bar:#0d0d0d;--barfg:#fff;--bardim:#a3a097;--barline:#3a3a3a;--field:#1d1d1d;--sayacc:#ff6a3d;
--display:"Archivo Black",sans-serif;--text:Archivo,Helvetica,Arial,sans-serif;--label:"Archivo Narrow",Archivo,sans-serif;--displs:-.01em}
header{border-bottom:4px solid var(--acc)}
#say{text-transform:uppercase;font-size:23px}
.sub,.crumb .c,.d .lab,.hw h3{text-transform:uppercase;letter-spacing:.05em;font-weight:700}.gh{font-family:var(--text);font-weight:600}
.sub{border-bottom:2px solid var(--fg)}
.heard{display:block;font:700 12.5px var(--label);text-transform:uppercase;letter-spacing:.05em;color:var(--acc)}
.cl1{display:block;font:600 15.5px/1.35 var(--text);letter-spacing:-.005em}
.row{padding-top:9px!important;padding-bottom:9px!important}
.row[aria-selected=true] .cl1{color:var(--acc)}
.clh{font:800 22px/1.2 var(--text)!important;color:var(--fg)!important;letter-spacing:-.015em;margin:2px 0 4px}
.fx{font-size:16px;line-height:1.6;margin:0 0 14px}
.cav{border-left:3px solid #e2622a;background:#fbefe6;padding:10px 14px;margin:0 0 14px}.cav b{font-size:13px;color:#b0410f}.cav p{margin:4px 0 0;font-size:14.5px;line-height:1.5;color:#5b3a25}
.srcb{display:block;padding:10px 14px;border:1px solid var(--line);text-decoration:none;font-size:14px;color:var(--fg)}.srcb span{display:block;font:700 11.5px var(--label);text-transform:uppercase;letter-spacing:.06em;color:var(--dim);margin-bottom:2px}a.srcb:hover{border-color:var(--acc);color:var(--acc)}
.fr2{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px;width:100%;max-width:860px;text-align:left;padding:9px 0;border-bottom:1px solid var(--line2);align-items:baseline}
.fr2 .q{font:600 15.5px/1.35 var(--text)}.fr2 .w{font-size:12.5px;color:var(--dim);white-space:nowrap}.fr2:hover .q{color:var(--acc)}
.row .p1,.hf .p1{display:block;font-size:16px;line-height:1.55;color:#2b2a27;max-width:68ch}
.ms{display:flex;flex-wrap:wrap;gap:6px 16px;align-items:baseline;margin-top:8px;font-size:13.5px}
.ms details{color:#8a3a12}.ms summary{cursor:pointer;font-weight:600;color:#b0410f}.ms details p{margin:4px 0 0;color:#5b3a25;line-height:1.5;max-width:64ch}
.ms details[open]{flex-basis:100%;order:2}
.ms .src{color:var(--dim);text-decoration:none;border-bottom:1px solid var(--line)}.ms a.src:hover{color:var(--acc);border-color:var(--acc)}
.row{padding-top:16px;padding-bottom:18px}
.hf{padding:18px 0 20px;border-top:1px solid var(--line);max-width:780px}
.hf .go{margin-top:10px;font:600 13.5px var(--text);color:var(--acc)}
.d h3{font:400 13.5px/1.4 var(--text);color:var(--dim)}.d h3 q{display:block;font:700 17px/1.35 var(--text);color:var(--fg);margin-top:2px}
.d .warn{font-size:15px;line-height:1.55}
.kinds{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px}.kinds b{font:500 12px var(--mono);color:var(--dim);margin-left:4px}
.fr .q{font-size:14.5px}.fr .src{font:700 12px var(--label);text-transform:uppercase;letter-spacing:.04em;color:var(--acc);white-space:nowrap}
'''
js=r'''
SITE.BLOB=u=>[u.g,u.b,u.f,u.l,u.s].join(' ');
SITE.SAY=(it,u,q)=>q?`So you’re sure about “${esc(q)}”?`:!it?'So you’re sure about…':`So you’re sure about <b>${esc(it.n)}</b>?`;
const srcl=u=>u.s?(u.u?`<a class="src" href="${esc(u.u)}" target="_blank" rel="noopener">${esc(u.s)} ↗</a>`:`<span class="src">${esc(u.s)}</span>`):'';
const FACT=(u,Q)=>`<span class="heard">You’ve heard</span><span class="cl">“${hl(u.b,Q)}”</span><span class="p1">${hl(u.f,Q)}${cpb(u.f+(u.s?' ('+u.s+')':''))}</span><span class="ms">${u.l?`<details${Q&&fold(u.l).includes(Q)?' open':''}><summary>⚠ Caveat</summary><p>${hl(u.l,Q)}</p></details>`:''}${srcl(u)}</span>`;
SITE.ROW=(u,Q)=>`<span class="cl1">“${hl(u.b,Q)}”</span>`;SITE.COPY=u=>u.f;
SITE.DETAIL=(u,Q)=>`<p class="m">${esc(ITEMS[u.it].n)} · ${esc(u.g)}</p><span class="heard">You’ve heard</span><h3 class="clh">“${hl(u.b,Q)}”</h3>${lab('What the evidence shows')}<p class="fx">${hl(u.f,Q)}${cpb(u.f+(u.s?' ('+u.s+')':''))}</p>${u.l?`<div class="cav"><b>⚠ Caveat</b><p>${hl(u.l,Q)}</p></div>`:''}${u.s?(u.u?`<a class="srcb" href="${esc(u.u)}" target="_blank" rel="noopener"><span>Source</span>${esc(u.s)} ↗</a>`:`<p class="srcb"><span>Source</span>${esc(u.s)}</p>`):''}`;
SITE.FEATURE=()=>{const pool=SITE.units.slice(),pick=[],seen=new Set();while(pick.length<14&&pool.length){const u=pool.splice(Math.floor(Math.random()*pool.length),1)[0];const k=u.it+u.g;if(seen.has(k))continue;seen.add(k);pick.push(u)}
 return `<h3>A few things people are sure about</h3><div class="feat">${pick.map(u=>`<button class="fr2" data-jump="${u.ix}"><span class="q">“${esc(u.b)}”</span><span class="w">${esc(ITEMS[u.it].n)}</span></button>`).join('')}</div>`};
'''
page4('sosureabout','So you’re sure about…','family=Archivo+Black&family=Archivo+Narrow:wght@700&family=Archivo:wght@400;500;600;700',theme,site,js)
