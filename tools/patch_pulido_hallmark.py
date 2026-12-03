# -*- coding: utf-8 -*-
"""Pulido de Historiapp con las reglas de Hallmark (03-12-2026).

Uso: python3 patch_pulido_hallmark.py index.html index_pulido.html

Qué cambia (solo aspecto; datos, rutas, progreso y estadísticas quedan igual):
- Rótulos sin mayúsculas forzadas ni espaciado de letras, en toda la app.
- Portada: el rótulo de cada tarjeta pasa a ser su título; iconos de línea en vez de emojis.
- Cabecera: icono de ajustes de línea; «Nivel N» y los XP sin punto medio.
- Barra inferior de cinco destinos (Inicio, Temas, Vídeos, Pódcast, Más);
  «Más» abre una hoja con Línea, Buscar, Deportes, ¿Sabías? y Examen.
- Foco visible al navegar con teclado; html y body sin desbordamiento lateral.
- Sin «transition: all» (tarjetas de Relaciona y avisos).
"""
import re, sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
n_changes = 0

def rep(old, new, count=1):
    global s, n_changes
    k = s.count(old)
    if k != count:
        raise SystemExit(f"Esperaba {count} y hay {k}: {old[:90]!r}")
    s = s.replace(old, new)
    n_changes += 1

# ---------- iconos de línea (trazo con el color del texto) ----------
ICO_JS = r'''
/* 03-12-2026 pulido Hallmark: iconos de línea en lugar de emojis en la portada, la cabecera y la barra inferior */
const ICO=(()=>{ const sv=(p,w)=>`<svg class="ico" viewBox="0 0 24 24" width="${w||24}" height="${w||24}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${p}</svg>`;
  const P={
    home:'<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    temas:'<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5M8 7h7"/>',
    videos:'<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M10 9l5 3-5 3z"/>',
    pods:'<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
    mas:'<circle cx="5" cy="12" r="1.2"/><circle cx="12" cy="12" r="1.2"/><circle cx="19" cy="12" r="1.2"/>',
    linea:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    search:'<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    enc:'<path d="M12 6c-2-1.5-5-2-8-1.5V19c3-.5 6 0 8 1.5 2-1.5 5-2 8-1.5V4.5C17 4 14 4.5 12 6z"/><path d="M12 6v14.5"/>',
    cur:'<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    exam:'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/><path d="M22 9v5"/>',
    gear:'<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>',
    sun:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    check:'<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 9.5"/>',
    test:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>',
    trophy:'<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8M10 17h4"/>',
    games:'<rect x="2" y="7" width="20" height="10" rx="5"/><path d="M7 10v4M5 12h4M15.5 11h.01M18 13h.01"/>',
    redo:'<path d="M17 2l3 3-3 3"/><path d="M4 11V9a4 4 0 0 1 4-4h12"/><path d="M7 22l-3-3 3-3"/><path d="M20 13v2a4 4 0 0 1-4 4H4"/>',
    columns:'<path d="M3 9l9-5 9 5"/><path d="M5 9v9M9.7 9v9M14.3 9v9M19 9v9M3 21h18"/>',
    phone:'<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
    flame:'<path d="M12 3c1 3 5 5 5 10a5 5 0 0 1-10 0c0-3 2-4 2-7 1.5 1 2.5 2 3 4 .5-3 0-5 0-7z"/>',
    star:'<path d="M12 3l2.8 5.7 6.2.9-4.5 4.4 1.1 6.2L12 17.3 6.4 20.2l1.1-6.2L3 9.6l6.2-.9z"/>',
    medal:'<circle cx="12" cy="15" r="5"/><path d="M8.5 3h7l-2 7.5M10.5 10.5L8.5 3"/>',
    lock:'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'
  };
  const f=(k,w)=>sv(P[k]||"",w); return f; })();
const MORE_TABS=[["linea","linea","tabLine"],["search","search","tabSearch"],["enc","enc","tabEncS"],["cur","cur","tabCur"],["exam","exam","tabExam"]];
function openMas(){ let sh=document.getElementById("masSheet"); if(sh){ sh.remove(); return; }
  sh=document.createElement("div"); sh.id="masSheet"; const cur=tabOf(S.view);
  sh.innerHTML=`<div class="mas-bg"></div><div class="mas-in" role="dialog" aria-modal="true" aria-label="${esc(t("tabMore"))}">${MORE_TABS.map(([k,i,l])=>`<button data-k="${k}" class="${k===cur?"on":""}">${ICO(i)}<span>${esc(t(l))}</span></button>`).join("")}</div>`;
  document.body.appendChild(sh);
  const close=()=>{ sh.remove(); const m=document.querySelector('#tabbar [data-k="mas"]'); if(m) m.focus(); };
  sh.querySelector(".mas-bg").onclick=close;
  sh.addEventListener("keydown",e=>{ if(e.key==="Escape") close(); });
  sh.querySelectorAll(".mas-in button").forEach(b=>b.onclick=()=>{ sh.remove(); nav({name:b.dataset.k}); });
  const first=sh.querySelector(".mas-in button"); if(first) first.focus(); }
'''

# ---------- barra inferior ----------
rep('const TABS=[["home","🏠","tabHome"],["temas","📚","tabTemas"],["videos","▶️","tabVid"],["linea","🕰️","tabLine"],["pods","🎧","tabPod"],["search","🔎","tabSearch"],["enc","📖","tabEncS"],["cur","✨","tabCur"],["exam","🎓","tabExam"]];',
    ICO_JS + 'const TABS=[["home","home","tabHome"],["temas","temas","tabTemas"],["videos","videos","tabVid"],["pods","pods","tabPod"],["mas","mas","tabMore"]];')
rep('const cur=tabOf(S.view); tb.innerHTML=TABS.map(([k,i,l])=>`<button data-k="${k}" class="${k===cur?"on":""}" aria-current="${k===cur?"page":"false"}"><span class="i">${i}</span>${esc(t(l))}</button>`).join("");',
    'const ms=document.getElementById("masSheet"); if(ms) ms.remove(); const c0=tabOf(S.view), cur=MORE_TABS.some(x=>x[0]===c0)?"mas":c0; tb.innerHTML=TABS.map(([k,i,l])=>`<button data-k="${k}" class="${k===cur?"on":""}" aria-current="${k===cur?"page":"false"}"${k==="mas"?\' aria-haspopup="dialog"\':""}><span class="i">${ICO(i)}</span>${esc(t(l))}</button>`).join("");')
rep('tb.querySelectorAll("button").forEach(b=>b.onclick=()=>{ const k=b.dataset.k; if(k==="videos"){ openMixFeed(); return; }',
    'tb.querySelectorAll("button").forEach(b=>b.onclick=()=>{ const k=b.dataset.k; if(k==="mas"){ openMas(); return; } if(k==="videos"){ openMixFeed(); return; }')
# rótulo «Más»
rep('tabCur:"¿Sabías?",', 'tabCur:"¿Sabías?", tabMore:"Más",')
rep('tabCur:"Did you know?",', 'tabCur:"Did you know?", tabMore:"More",')

# ---------- cabecera ----------
rep('''aria-label="${esc(t("settings"))}" title="${esc(t("settings"))}">⚙️</button></div>`;''',
    '''aria-label="${esc(t("settings"))}" title="${esc(t("settings"))}">${ICO("gear",22)}</button></div>`;''')
rep('function renderXP(){ const e=document.getElementById("hXP"); if(e) e.textContent=`${S.prog.xp} ${t("xp")} · ${t("level")} ${levelOf(S.prog.xp)+1}`; }',
    'function renderXP(){ const e=document.getElementById("hXP"); if(e) e.innerHTML=`<b>${t("level")} ${levelOf(S.prog.xp)+1}</b><span>${S.prog.xp} ${t("xp")}</span>`; }')

# ---------- portada ----------
rep('''<span class="st" title="${esc(t("days"))}">🔥 ${S.prog.streak}</span><span class="st">⭐ ${S.prog.xp}</span><span class="st">🏅 ${nb}</span>''',
    '''<span class="st" title="${esc(t("days"))}">${ICO("flame",18)} ${S.prog.streak}</span><span class="st" title="${esc(t("xp"))}">${ICO("star",18)} ${S.prog.xp}</span><span class="st" title="${esc(t("badges"))}">${ICO("medal",18)} ${nb}</span>''')
# tarjetas de clase de repaso (solo se ven en su franja horaria)
rep('''cb.innerHTML=`<div class="ic" aria-hidden="true">🏛️</div><div class="tx"><small>${en?"Review class":"Clase de repaso"}</small><b>${en?"From the Clan to the Arena":"Del clan a la arena"}</b><span>${en?"Only today, during class":"Solo hoy, durante la clase"}</span></div>''',
    '''cb.innerHTML=`<div class="ic">${ICO("columns",28)}</div><div class="tx"><b>${en?"From the Clan to the Arena":"Del clan a la arena"}</b><span>${en?"Review class, only today, during class":"Clase de repaso, solo hoy durante la clase"}</span></div>''')
rep('''cb.innerHTML=`<div class="ic" aria-hidden="true">📱</div><div class="tx"><small>${en?"Review class":"Clase de repaso"}</small><b>${en?"Topics 1-3 · Join the game":"Temas 1-3 · Entra en la partida"}</b><span>${en?"Only today, during class":"Solo hoy, durante la clase"}</span></div>''',
    '''cb.innerHTML=`<div class="ic">${ICO("phone",28)}</div><div class="tx"><b>${en?"Topics 1-3: join the game":"Temas 1-3: entra en la partida"}</b><span>${en?"Review class, only today, during class":"Clase de repaso, solo hoy durante la clase"}</span></div>''')
# reto del día
rep('''rc.innerHTML=`<div class="ic" aria-hidden="true">${done?"✅":"☀️"}</div><div class="tx"><small>${t("dailyCard")}</small><b>${done?t("dailyScore",{a:d.correct,b:d.total}):t("dailyStart")}</b><span>${done?t("dailyBack"):t("dailySub")}</span></div>''',
    '''rc.innerHTML=`<div class="ic">${ICO(done?"check":"sun",28)}</div><div class="tx"><b>${t("dailyCard")}</b><span>${done?t("dailyScore",{a:d.correct,b:d.total})+". "+t("dailyBack"):t("dailySub")}</span></div>''')
# simulacro
rep('''sc.innerHTML=`<div class="ic" aria-hidden="true">📝</div><div class="tx"><small>${t("smCardS")}</small><b>${t("smCardB")}</b><span>${t("smCardSub")}</span></div>''',
    '''sc.innerHTML=`<div class="ic">${ICO("test",28)}</div><div class="tx"><b>${t("smCardS")}</b><span>${t("smCardSub")}</span></div>''')
# ranking
rep('''c.innerHTML=`<div class="ic" aria-hidden="true">🏆</div><div class="tx"><small>${t("rkCard")}</small><b>${r?esc(r.alias):t("rkJoinT")}</b><span id="rkcSub">''',
    '''c.innerHTML=`<div class="ic">${ICO("trophy",28)}</div><div class="tx"><b>${t("rkCard")}</b><span id="rkcSub">''')
# juegos
rep('''gc.innerHTML=`<div class="ic" aria-hidden="true">🎮</div><div class="tx"><small>${t("gamesT")}</small><b>${t("gamesCard")}</b><span>${t("gamesSub")}</span></div>''',
    '''gc.innerHTML=`<div class="ic">${ICO("games",28)}</div><div class="tx"><b>${t("gamesCard")}</b><span>${t("gamesSub")}</span></div>''')
# repaso de fallos: el título es la sección; el estado y la explicación van debajo
rep('''rb.innerHTML=`<div class="ic" aria-hidden="true">🔁</div><div class="tx"><small>${t("rpCard")}${rpSel()?" · "+esc(rpSelTxt()):""}</small><b>${b}</b><span>${esc(sp)}</span></div>''',
    '''rb.innerHTML=`<div class="ic">${ICO("redo",28)}</div><div class="tx"><b>${t("rpCard")}</b><span>${b}${rpSel()?" ("+esc(rpSelTxt())+")":""}. ${esc(sp)}</span></div>''')
# palabra del día
rep('''<div class="tx"><small>🔤 ${t("wdTitle")}</small><b>${''', '''<div class="tx"><b>${t("wdTitle")}</b><span>${''')
rep('''t("wdCardSome",{k:nDone,n:Ws.length}))}</b></div><div class="go">›</div>`;''',
    '''t("wdCardSome",{k:nDone,n:Ws.length}))}</span></div><div class="go">›</div>`;''')
# deporte del día y tal día como hoy: fuera el emoji del rótulo
rep('''<small>🏅 ${t("encCard")}</small>''', '''<small>${t("encCard")}</small>''')
rep('''<small>📅 ${t("efeCard")}</small>''', '''<small>${t("efeCard")}</small>''')
# temas bloqueados
rep('''<div class="lk" aria-label="${esc(t("soon"))}">🔒</div><div class="tx"><small>${t("tema")} ${m.num} · ${t("soon")}</small>''',
    '''<div class="lk" role="img" aria-label="${esc(t("soon"))}">${ICO("lock",18)}</div><div class="tx"><small>${t("tema")} ${m.num}, ${t("soon").toLowerCase()}</small>''')
# pie
rep('author:"Historia del Deporte · Grado en CAFD · UCAM"', 'author:"Historia del Deporte, Grado en CAFD, UCAM"')
rep('author:"History of Sport · Sport Sciences degree · UCAM"', 'author:"History of Sport, Sport Sciences degree, UCAM"')


# guía del examen: misma tarjeta del simulacro que en la portada
rep('''<button class="card reto" id="xSimu"><div class="ic" aria-hidden="true">📝</div><div class="tx"><small>${t("smCardS")}</small><b>${t("smCardB")}</b><span>${t("smCardSub")}</span></div>''',
    '''<button class="card reto" id="xSimu"><div class="ic">${ICO("test",28)}</div><div class="tx"><b>${t("smCardS")}</b><span>${t("smCardSub")}</span></div>''')
# rótulo de la unidad didáctica en la cabecera de cada tema
rep('''<div style="font-size:12px;color:var(--muted);font-weight:700;text-transform:uppercase;letter-spacing:.06em">${esc(L(tema.unit))}</div>''',
    '''<div style="font-size:13px;color:var(--muted);font-weight:700">${esc(L(tema.unit))}</div>''')

# ---------- CSS ----------
css_all = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", s, re.S))
upper = []
for m in re.finditer(r"([^{}]+)\{([^{}]*text-transform\s*:\s*uppercase[^{}]*)\}", css_all):
    sel = m.group(1).strip()
    if sel.startswith("@") or not sel: continue
    upper.append(sel)
upper = list(dict.fromkeys(upper))

CSS = """
/* --- 03-12-2026 pulido Hallmark: rótulos sin versalitas, iconos de línea, foco visible, barra de cinco --- */
html,body{overflow-x:clip}
:where(button,a,[role=button],input,select,textarea,summary,[tabindex]):focus-visible{outline:3px solid var(--accent);outline-offset:2px}
""" + ",\n".join(upper) + """{text-transform:none;letter-spacing:normal}
.section-title{font-size:16px;color:var(--ink);font-weight:800;margin:10px 4px 0}
.hoy .card small{font-size:12.5px;font-weight:700}
.tcard .tx small{font-size:12.5px;font-weight:700}
.mtile{transition:border-color .15s,background-color .15s,color .15s,box-shadow .15s,transform .15s}
.toast{transition:opacity .3s,transform .3s}
.ico{display:block;flex:none}
.top .srch{color:#fff}
.top .xp{display:flex;align-items:baseline;gap:8px}
.top .xp span{opacity:.8;font-weight:400}
.strip .st{gap:5px}
.strip .st .ico{color:var(--tp)}
.hoy .reto .ic{color:#3A2A00}
.hoy .rkc .ic,.hoy .rpc .ic{color:#fff}
.hoy .reto .tx b{font-size:17px}
.hoy .reto .tx span{font-size:13.5px;line-height:1.35}
.hoy .wdc .tx span{font-size:13.5px;color:var(--ink);line-height:1.35}
.tcard .lk{display:flex;align-items:center;justify-content:center}
#tabbar button{font-size:11.5px;letter-spacing:normal;gap:3px}
#tabbar button .i{font-size:inherit;filter:none;opacity:1;line-height:0}
#tabbar button .i .ico{width:24px;height:24px}
#masSheet{position:fixed;inset:0;z-index:29}
#masSheet .mas-bg{position:absolute;inset:0;background:rgba(0,20,50,.35)}
#masSheet .mas-in{position:absolute;left:0;right:0;bottom:0;max-width:640px;margin:0 auto;background:var(--paper);border-radius:22px 22px 0 0;box-shadow:0 -10px 40px rgba(0,0,0,.18);padding:10px 12px calc(84px + var(--safe-bottom));display:flex;flex-direction:column}
#masSheet .mas-in button{display:flex;align-items:center;gap:14px;min-height:52px;padding:8px 12px;border:0;border-radius:12px;background:none;color:var(--tp2);font-size:17px;font-weight:700;text-align:left}
#masSheet .mas-in button .ico{color:var(--tp)}
#masSheet .mas-in button.on{background:var(--soft)}
@media (prefers-reduced-motion:no-preference){#masSheet .mas-in{animation:masUp .22s cubic-bezier(.2,.8,.2,1)}@keyframes masUp{from{transform:translateY(40px);opacity:0}to{transform:none;opacity:1}}}
"""
i = s.rfind("</style>")
s = s[:i] + CSS + s[i:]
n_changes += 1

open(dst, "w", encoding="utf-8").write(s)
print(f"Hecho: {n_changes} cambios; {len(upper)} reglas de rótulos en mayúsculas neutralizadas -> {dst}")
