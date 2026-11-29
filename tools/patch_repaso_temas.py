# 29-11-2026: el repaso de fallos se puede limitar a los temas que elija el alumno.
# Solo filtra lo que se pregunta: no borra fallos ni toca XP, nivel ni racha. Selección en S.prog.rpTemas (null = todos).
import io, sys, re
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = io.open(P, encoding="utf-8").read()
if "rpTemas" in s: sys.exit("ya aplicado")
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit("no encontrado (%d): %s" % (c, a[:80]))
    s = s.replace(a, b)

# 1. textos
rep('rpHome:"Volver al inicio",rpTomorrow:"mañana",rpInDays:"dentro de {n} días"});',
    'rpHome:"Volver al inicio",rpTomorrow:"mañana",rpInDays:"dentro de {n} días",rpTm:"Temas",rpTmAll:"todos",rpTmOnly:"Temas {l}",rpTmLead:"Elige de qué temas quieres repasar tus fallos. Los de los demás temas se quedan guardados y vuelven en cuanto los marques, y tus puntos y tu nivel no cambian.",rpTmN:"{d} hoy · {n} en total",rpTmZero:"Sin fallos",rpTmOther:"Otras",rpTmOtherT:"Preguntas sin tema",rpTmMin:"Marca al menos un tema para empezar",rpNoneSel:"Sin fallos en estos temas",rpNoneSelSub:"Dentro del repaso puedes cambiar los temas elegidos"});')
rep('rpHome:"Back to home",rpTomorrow:"tomorrow",rpInDays:"in {n} days"});',
    'rpHome:"Back to home",rpTomorrow:"tomorrow",rpInDays:"in {n} days",rpTm:"Units",rpTmAll:"all",rpTmOnly:"Units {l}",rpTmLead:"Choose which units you want to review your mistakes from. Those from the other units stay saved and come back as soon as you select them, and your points and level do not change.",rpTmN:"{d} today · {n} in total",rpTmZero:"No mistakes",rpTmOther:"Other",rpTmOtherT:"Questions with no unit",rpTmMin:"Select at least one unit to start",rpNoneSel:"No mistakes in these units",rpNoneSelSub:"You can change the chosen units inside the review"});')

# 2. funciones de filtro
rep('function rpWhen(ts){',
    '''/* 29-11-2026: filtro por temas del repaso (petición de un alumno para repasar solo lo que entra en el final) */
function rpTk(it){ const n=parseInt(it&&it.t,10); return n>0?n:0; }
function rpSel(){ const a=S.prog&&S.prog.rpTemas; return Array.isArray(a)&&a.length?new Set(a.map(Number)):null; }
function rpAllF(){ const d=rpLoad(), sel=rpSel(); return Object.keys(d.items).map(k=>Object.assign({id:k},d.items[k])).filter(it=>!sel||sel.has(rpTk(it))); }
function rpDueF(){ const now=Date.now(); return rpAllF().filter(it=>it.due<=now); }
function rpSelTxt(){ const s=rpSel(); return s?t("rpTmOnly",{l:[...s].sort((a,b)=>(a||99)-(b||99)).map(n=>n||t("rpTmOther")).join(", ")}):""; }
function rpWhen(ts){''')

# 3. tarjeta de la portada
rep('''  { const it=Object.values(rpLoad().items), due=rpDue().length, tot=it.length, nx=it.reduce((a,x)=>Math.min(a,x.due),Infinity);
    const rb=document.createElement("button"); rb.className="card reto rpc";
    const b=due?(due===1?t("rpDue1"):t("rpDue",{n:due})):tot?t("rpNone"):t("rpZero"), sp=due?t("rpDueSub"):tot?t("rpNext",{n:tot,d:rpWhen(nx)}):t("rpZeroSub");
    rb.innerHTML=`<div class="ic" aria-hidden="true">🔁</div><div class="tx"><small>${t("rpCard")}</small>''',
    '''  { const it=rpAllF(), due=rpDueF().length, tot=it.length, nx=it.reduce((a,x)=>Math.min(a,x.due),Infinity), fil=rpSel()&&Object.keys(rpLoad().items).length>0;
    const rb=document.createElement("button"); rb.className="card reto rpc";
    const b=due?(due===1?t("rpDue1"):t("rpDue",{n:due})):tot?t("rpNone"):fil?t("rpNoneSel"):t("rpZero"), sp=due?t("rpDueSub"):tot?t("rpNext",{n:tot,d:rpWhen(nx)}):fil?t("rpNoneSelSub"):t("rpZeroSub");
    rb.innerHTML=`<div class="ic" aria-hidden="true">🔁</div><div class="tx"><small>${t("rpCard")}${rpSel()?" · "+esc(rpSelTxt()):""}</small>''')

# 4. pantalla del repaso
i = s.index("function renderRepaso(){"); j = s.index("function dailyResult(", i)
s = s[:i] + r'''let rpFOpen=false, rpFNone=false, rpFView=null;
async function renderRepaso(){
  if(S.view!==rpFView){ rpFView=S.view; rpFOpen=false; rpFNone=false; }
  app.innerHTML=header(t("rpTitle"),true)+`<main id="m"><div id="rpF"></div><div id="rpQ"></div></main>`; bindHeader(()=>nav({name:"home"}));
  const fb=document.getElementById("rpF"), m=document.getElementById("rpQ");
  const store=rpLoad().items, allIt=Object.keys(store).map(k=>Object.assign({id:k},store[k])), now=Date.now(), byT={};
  allIt.forEach(it=>{ const k=rpTk(it); (byT[k]=byT[k]||{n:0,d:0}).n++; if(it.due<=now) byT[k].d++; });
  let av=[]; try{ const idx=await getIndex(); av=idx.temas.filter(x=>x.available).map(x=>({n:x.num,ti:L(x.title)})); }catch(_){ }
  if(!m.isConnected) return;
  Object.keys(byT).map(Number).forEach(k=>{ if(k&&!av.some(x=>x.n===k)) av.push({n:k,ti:t("tema")+" "+k}); });
  av.sort((a,b)=>a.n-b.n); if(byT[0]) av.push({n:0,ti:t("rpTmOtherT")});
  const sel=rpSel();
  if(allIt.length&&(Object.keys(byT).length>1||sel)){
    const ws=new Set(rpFNone?[]:sel?[...sel]:av.map(x=>x.n)), full=ws.size>0&&ws.size>=av.length&&av.every(x=>ws.has(x.n));
    fb.innerHTML=`<button class="card rpfb" id="rpFb" aria-expanded="${rpFOpen}"><span>🎯 <b>${t("rpTm")}</b>: ${rpFNone?"–":sel?esc(rpSelTxt().replace(/^\S+\s/,"")):t("rpTmAll")}</span><i>${rpFOpen?"▴":"▾"}</i></button>
      <div id="rpFp" style="display:${rpFOpen?"block":"none"}"><p class="smlead">${t("rpTmLead")}</p>
      <div class="smchips">${av.map(x=>{ const c=byT[x.n]; return `<button class="smchip ${ws.has(x.n)?"on":""}" data-n="${x.n}"><b>${x.n||"?"}</b><span>${esc(x.ti)}</span><small>${c?t("rpTmN",{d:c.d,n:c.n}):t("rpTmZero")}</small></button>`; }).join("")}</div>
      <button class="btn ghost" id="rpFa" style="padding:6px">${full?t("smNone"):t("smAllT")}</button></div>`;
    const keep=nw=>{ rpFNone=false; S.prog.rpTemas=(nw.size>=av.length&&av.every(x=>nw.has(x.n)))?null:[...nw]; save(); renderRepaso(); };
    document.getElementById("rpFb").onclick=()=>{ rpFOpen=!rpFOpen; renderRepaso(); };
    fb.querySelectorAll(".smchip").forEach(b=>b.onclick=()=>{ const n=+b.dataset.n, nw=new Set(ws);
      nw.has(n)?nw.delete(n):nw.add(n); track("repaso/temas","Repaso por temas",true);
      if(!nw.size){ rpFNone=true; renderRepaso(); } else keep(nw); });
    document.getElementById("rpFa").onclick=()=>{ if(full){ rpFNone=true; renderRepaso(); } else keep(new Set(av.map(x=>x.n))); };
  }
  if(rpFNone){ m.innerHTML=`<div class="empty">${t("rpTmMin")}</div>`; return; }
  const items=shuffle(S.view.all?rpAllF():rpDueF()); let pos=0, correct=0;
  if(!items.length){ const fi=rpAllF(), tot=fi.length, nx=fi.reduce((a,x)=>Math.min(a,x.due),Infinity);
    m.innerHTML=`<div class="card result"><div class="big">🔁</div><h2>${!tot&&sel&&allIt.length?t("rpNoneSel"):t("rpNone")}</h2>${tot?`<p>${esc(t("rpNext",{n:tot,d:rpWhen(nx)}))}</p>`:""}<p style="font-size:14px;color:var(--muted)">${t("rpEmpty")}</p>${tot?`<button class="btn" id="rpAll">${t("rpAll",{n:tot})}</button>`:""}<button class="btn" id="rpH">${t("rpHome")}</button></div>`;
    document.getElementById("rpH").onclick=()=>nav({name:"home"}); const ra=document.getElementById("rpAll"); if(ra) ra.onclick=()=>nav({name:"repaso",all:true}); return; }
  function draw(){
    if(!m.isConnected) return;
    if(pos>=items.length){ m.innerHTML=`<div class="card result"><div class="big">${correct/items.length>=.8?"🏆":"📚"}</div><h2>${t("rpDone")}</h2><div class="score">${correct}/${items.length}</div><p>${t("rpScore",{a:correct,b:items.length})}</p><button class="btn" id="rpH">${t("rpHome")}</button></div>`;
      if(correct) celebrate(); document.getElementById("rpH").onclick=()=>nav({name:"home"}); return; }
    const it=items[pos], ops=(it.o&&(it.o[S.lang]||it.o.es))||[], ch=shuffle(ops.map((o,i)=>({o,i})));
    m.innerHTML=`<div class="counter">${t("seen",{a:pos+1,b:items.length})} · ${esc(t("rpFrom",{g:RP_GN[it.g]||it.g}))}${rpTk(it)?" · "+t("tema")+" "+rpTk(it):""}</div><div class="progress"><i style="width:${pos/items.length*100}%"></i></div>
      ${it.x?`<div class="quote">${esc(L(it.x))}</div><div class="qtext">${esc(L(it.q))}</div>`:`<div class="card qtext">${esc(L(it.q))}</div>`}<div class="opts">${ch.map((x,k)=>`<button class="opt" data-i="${x.i}"><span class="k">${"ABCDE"[k]}</span><span>${esc(x.o)}</span></button>`).join("")}</div>`;
    m.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{ const i=+b.dataset.i, ok=i===0;
      m.querySelectorAll(".opt").forEach(x=>{ x.disabled=true; const j=+x.dataset.i; if(j===0) x.classList.add("ok"); else if(j===i) x.classList.add("ko"); });
      let msg; if(ok){ correct++; const r=rpAcierto(it.q,it.id); msg=r===0?t("rpLast"):t("rpOk",{d:r}); } else { rpFallo(it.g,it.q,it.o,it.f,it.t,it.x); msg=t("rpWrong"); }
      const xp=ok?10:2; addXP(xp); sheet(ok, ok?t("correct"):t("wrong"), msg, xp, ()=>{ pos++; draw(); }, L(it.q)); });
  }
  rpFillX(items).then(draw,draw);
}
''' + s[j:]

# 5. estilos
rep('.smchip:disabled{opacity:.45}', '.smchip:disabled{opacity:.45}\n.rpfb{display:flex;justify-content:space-between;align-items:center;gap:10px;width:100%;padding:11px 14px;margin-bottom:10px;font:inherit;font-size:14.5px;text-align:left;color:var(--ink,inherit);cursor:pointer}\n.rpfb i{font-style:normal;color:var(--muted)}\n#rpFp{margin:0 0 14px}')

# 6. guía
rep(''' ["⭐","Puntos, racha y niveles",''', ''' ["🔁","Repaso de tus fallos","Las preguntas que fallas en los test y en los juegos vuelven aquí al día siguiente y, si las aciertas, a los tres días, a la semana y a las tres semanas, hasta que salen del repaso. Con el botón «Temas» de arriba eliges de qué temas quieres repasar, por ejemplo solo los que entran en el examen; los fallos de los demás temas se quedan guardados y tus puntos y tu nivel no cambian."],
 ["⭐","Puntos, racha y niveles",''')
rep(''' ["⭐","Points, streak and levels",''', ''' ["🔁","Review your mistakes","The questions you miss in quizzes and games come back here the next day and, if you get them right, after three days, a week and three weeks, until they leave the review. With the «Units» button at the top you choose which units to review, for example only those in the exam; the mistakes from the other units stay saved and your points and level do not change."],
 ["⭐","Points, streak and levels",''')

io.open(P, "w", encoding="utf-8").write(s)
print("ok")
