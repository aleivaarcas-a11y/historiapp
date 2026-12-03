# -*- coding: utf-8 -*-
"""Reestilo de la portada de Historiapp con Hallmark (03-12-2026). Se aplica DESPUÉS de patch_pulido_hallmark.py.

Uso: python3 patch_reestilo_hallmark.py index_pulido.html index_reestilo.html

- Portada: el reto del día ocupa la primera pantalla, en azul oscuro, con un botón naranja grande.
- Debajo, las cifras del alumno (racha, XP, insignias) en Literata y la barra del nivel.
- «Para hoy»: simulacro, ranking, juegos, repaso y palabra del día como lista, sin tarjetas.
- Deporte del día, Tal día como hoy y Temas siguen debajo como estaban.
- Cabecera de la portada en el mismo azul que el reto, con «Historiapp» en Cinzel, la letra del logo.
- Fuentes locales: fonts/Literata-500.woff2, Literata-600.woff2, Cinzel-600.woff2 (licencia OFL).
"""
import re, sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
n = 0

def rep(old, new, count=1):
    global s, n
    k = s.count(old)
    if k != count:
        raise SystemExit(f"Esperaba {count} y hay {k}: {old[:90]!r}")
    s = s.replace(old, new); n += 1

# textos nuevos
rep('const TABS=[["home","home","tabHome"]',
    'Object.assign(I18N.es,{rhDays:"días de racha",rhBadges:"insignias",rhToday:"Para hoy",rhSee:"Ver tu reto"});\n'
    'Object.assign(I18N.en,{rhDays:"day streak",rhBadges:"badges",rhToday:"For today",rhSee:"See your challenge"});\n'
    'const TABS=[["home","home","tabHome"]')

# plantilla de la portada: del principio de <main> hasta el título de Temas
a = s.index('app.innerHTML=header("Historiapp",false)+`<main>')
b = s.index('<div class="section-title">${t("temasT")}</div>', a)
b_end = b + len('<div class="section-title">${t("temasT")}</div>')
new_top = '''app.innerHTML=header("Historiapp",false)+`<main class="rhome">
    <section class="rh-hero" id="rhHero"></section>
    <div class="rh-stats" id="stripBtn" role="button" tabindex="0" aria-label="${esc(t("lgTap"))}">
      <div class="rh-n"><b>${S.prog.streak}</b><span>${t("rhDays")}</span></div><div class="rh-n"><b>${S.prog.xp}</b><span>${t("xp")}</span></div><div class="rh-n"><b>${nb}</b><span>${t("rhBadges")}</span></div>
      <div class="rh-lv"><span class="bar"><i style="width:${pct}%"></i></span><span>${t("lvOf",{n:lvl+1,t:LEVEL_XP.length})}</span></div></div>
    <h2 class="rh-h">${t("rhToday")}</h2>
    <div class="rh-list" id="rhList"></div>
    <div class="hoy" id="hoy"></div>
    <h2 class="rh-h">${t("temasT")}</h2>'''
s = s[:a] + new_top + s[b_end:]; n += 1

rep('const hoy=document.getElementById("hoy");',
    'const hoy=document.getElementById("hoy"), lst=document.getElementById("rhList"); { const tp=document.querySelector("#app .top"); if(tp) tp.classList.add("rh"); }')
# tarjetas de clase de repaso (franjas horarias) a la lista
rep('cb.onclick=()=>{ location.href="repaso/jugar.html"; }; hoy.appendChild(cb);', 'cb.onclick=()=>{ location.href="repaso/jugar.html"; }; lst.appendChild(cb);')
rep('cb.onclick=()=>{ location.href="repaso/mando.html"; }; hoy.appendChild(cb);', 'cb.onclick=()=>{ location.href="repaso/mando.html"; }; lst.appendChild(cb);')
# reto del día: la primera pantalla
a = s.index('const rc=document.createElement("button"); rc.className="card reto";')
b = s.index('rc.onclick=()=>nav({name:"daily"}); hoy.appendChild(rc);', a) + len('rc.onclick=()=>nav({name:"daily"}); hoy.appendChild(rc);')
s = s[:a] + '''{ const hero=document.getElementById("rhHero");
    hero.innerHTML=`<img class="rh-wm" src="icons/emblema_blanco.png" alt="" aria-hidden="true"><h1>${t("dailyCard")}</h1><p>${done?esc(t("dailyScore",{a:d.correct,b:d.total}))+". "+t("dailyBack"):t("dailySub")}</p><div class="rh-act"><button class="rh-cta" id="rhCta">${done?t("rhSee"):t("dailyStart")}</button>${done?"":`<span class="rh-x2">×2 XP</span>`}</div>`;
    document.getElementById("rhCta").onclick=()=>nav({name:"daily"}); }''' + s[b:]; n += 1
rep('sc.onclick=()=>nav({name:"simu",back:{name:"home"}}); hoy.appendChild(sc); }', 'sc.onclick=()=>nav({name:"simu",back:{name:"home"}}); lst.appendChild(sc); }')
rep('rkHomeCard(hoy);', 'rkHomeCard(lst);')
rep('gc.onclick=()=>nav({name:"juegos"}); hoy.appendChild(gc); }', 'gc.onclick=()=>nav({name:"juegos"}); lst.appendChild(gc); }')
rep('rb.onclick=()=>nav({name:"repaso"}); hoy.appendChild(rb); }', 'rb.onclick=()=>nav({name:"repaso"}); lst.appendChild(rb); }')
rep('const sDep=slot("dep"), sEfe=slot("efe"), sWd=slot("wdc");',
    'const sDep=slot("dep"), sEfe=slot("efe"), sWd=(()=>{ const x=document.createElement("div"); x.className="card wdc"; x.style.display="none"; lst.appendChild(x); return x; })();')

CSS = """
/* --- 03-12-2026 reestilo Hallmark de la portada: el reto del día como primera pantalla --- */
@font-face{font-family:"Literata";src:url("fonts/Literata-500.woff2") format("woff2");font-weight:500;font-style:normal;font-display:swap}
@font-face{font-family:"Literata";src:url("fonts/Literata-600.woff2") format("woff2");font-weight:600;font-style:normal;font-display:swap}
@font-face{font-family:"Cinzel";src:url("fonts/Cinzel-600.woff2") format("woff2");font-weight:600;font-style:normal;font-display:swap}
:root{--serif:"Literata",Georgia,serif;--deep:#002060;--hair:#DCE3EB;--hero-ink:#D6E2EF}
.top.rh{background:var(--deep);box-shadow:none}
.top.rh .ttl{font-family:"Cinzel",Georgia,serif;font-weight:600;letter-spacing:.02em;text-shadow:none}
main.rhome{padding-top:0!important;padding-left:0!important;padding-right:0!important;gap:0;background:#FBFAF7}
main.rhome>*:not(.rh-hero){margin-left:16px;margin-right:16px;width:auto;align-self:stretch}
.rh-hero{position:relative;overflow:hidden;background:var(--deep);color:#fff;padding:22px 20px 28px;display:flex;flex-direction:column;gap:10px}
.rh-hero .rh-wm{position:absolute;right:-48px;top:-6px;width:230px;opacity:.10;pointer-events:none}
.rh-hero h1{position:relative;margin:0;font-family:var(--serif);font-weight:600;font-size:36px;line-height:1.05;overflow-wrap:break-word;min-width:0}
.rh-hero p{position:relative;margin:0;font-size:17px;line-height:1.4;color:var(--hero-ink);max-width:30ch}
.rh-act{position:relative;display:flex;align-items:center;gap:14px;padding-top:8px}
.rh-cta{min-height:48px;padding:0 22px;border:0;border-radius:12px;background:var(--accent);color:#1d1500;font-size:17px;font-weight:700;cursor:pointer;transition:transform .12s,background-color .15s}
.rh-cta:active{transform:scale(.97)}
.rh-x2{font-size:15px;font-weight:700;color:#FBD27A}
.rh-stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px 8px;padding:18px 0 4px;cursor:pointer}
.rh-n{display:flex;flex-direction:column;min-width:0}
.rh-n b{font-family:var(--serif);font-weight:500;font-size:30px;line-height:1.05;color:var(--deep)}
.rh-n span{font-size:14px;color:#55606c}
.rh-lv{grid-column:1/-1;display:flex;align-items:center;gap:10px;padding-top:10px;font-size:14px;color:#55606c}
.rh-lv .bar{flex:1;height:6px;border-radius:3px;background:var(--hair);overflow:hidden}
.rh-lv .bar i{display:block;height:100%;background:var(--primary);border-radius:3px}
.rh-h{margin-top:22px;margin-bottom:4px;font-family:var(--serif);font-weight:600;font-size:21px;color:var(--deep)}
.rh-list{display:flex;flex-direction:column}
.rh-list .card{display:flex;flex-direction:row;align-items:center;gap:14px;width:100%;min-height:64px;padding:12px 2px;margin:0;background:none!important;border:0!important;border-top:1px solid var(--hair)!important;border-radius:0;box-shadow:none!important;text-align:left;cursor:pointer;color:inherit;font:inherit}
.rh-list .card .ic{flex:0 0 30px;width:30px;height:30px;background:none!important;color:var(--primary)!important;border-radius:0;display:flex;align-items:center;justify-content:center}
.rh-list .card .ic .ico{width:26px;height:26px}
.rh-list .card .tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}
.rh-list .card .tx b{font-size:17px;color:var(--deep);line-height:1.2}
.rh-list .card .tx span{font-size:14px;color:#55606c;line-height:1.35;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.hoy .dep small{right:auto;font-size:13px;opacity:1;background:rgba(0,20,50,.62);padding:3px 9px;border-radius:6px;text-shadow:none}
.rh-list .card .xp,.rh-list .card .go{flex:none;background:none!important;border:0!important;padding:0;font-size:15px;font-weight:700;color:var(--primary)}
.rh-list .card.wdc .wd-mini{flex:0 0 30px;display:grid;grid-template-columns:repeat(2,1fr);gap:2px}
.rh-list .card.wdc .wd-mini i{width:13px;height:13px;min-width:0;font-size:0;border-radius:3px}
.rh-list .card.wdc .wd-mini i:nth-child(n+5){display:none}
main.rhome .hoy{margin-top:22px}
#tabbar button.on::before{background:var(--primary)}
"""
i = s.rfind("</style>")
s = s[:i] + CSS + s[i:]; n += 1
open(dst, "w", encoding="utf-8").write(s)
print(f"Hecho: {n} cambios -> {dst}")
