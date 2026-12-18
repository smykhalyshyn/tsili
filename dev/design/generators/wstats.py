p='/home/claude/tsili/index.html';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:90],s.count(a)); s=s.replace(a,b)
js=r"""/* ---------- wheel analytics: latest wheel, heatmap of all runs, per-sector trends ---------- */
const WSP=[['m','Місяць',31],['q','3 місяці',92],['y','Рік',366],['all','Усе',1e5]];
function vWheelStats(){const w=get('wheels',ui.wid);const back=`<div class="row" style="margin:-10px 0 4px -10px"><button class="ib" data-act="wsback" aria-label="Назад">${ic('left')}</button><span class="sub">${ui.wback==='programs'?'Програми':'Сьогодні'}</span></div>`;
 if(!w)return back+'<div class="empty">Колесо не знайдено.</div>';
 const ss=sectorsOf(w);const all=wheelRuns(w);const T=today();const per=WSP.find(x=>x[0]===(ui.wsp||'q'))||WSP[1];const from=addDays(T,-per[2]);
 const runs=all.filter(x=>x.date>=from);const last=all[all.length-1]||null;const prev=all.length>1?all[all.length-2]:null;const p=get('programs',w.programId);
 const [mn,mx]=rng(w);
 const head=`${back}<div class="wsg"><div class="wsw">
  <p class="sub" style="margin:0">${p?esc(p.name):'Колесо балансу'}</p><h1 style="margin:2px 0 12px">${esc(w.name)}</h1>
  <div class="row" style="gap:18px;align-items:center;flex-wrap:wrap">${wheelSvg(w,last?last.vals:{},prev?prev.vals:null,{size:220})}<div style="flex:1;min-width:150px">${wheelSum(w,last,prev)}${prev?`<p class="sub" style="margin:8px 0 0">Пунктир — ${esc(dShort(prev.date))}</p>`:''}</div></div>
  <ul class="wzl" style="margin-top:14px">${ss.map((c,k)=>{const v=last&&last.vals[c.id];const pv=prev&&prev.vals[c.id];const d=v!=null&&pv!=null?v-pv:null;return `<li><i style="background:${hcol(k)}"></i><span>${esc(c.name)}</span><b>${fv(v)}</b><small class="${d>0?'up':d<0?'dn':''}">${!d?'':(d>0?'+':'−')+fv(Math.abs(d))}</small></li>`}).join('')}</ul>
  <button class="btn wide" data-act="wiz" data-w="${w.id}" style="margin-top:4px">${wheelDone(w)?'Переглянути й змінити сьогоднішню оцінку':'Оцінити зараз'}</button></div>`;
 if(!all.length)return head+'<div class="empty" style="margin-top:16px">Ще немає жодної оцінки. Після першої тут зʼявиться історія.</div></div>';
 const seg=`<div class="segc" role="radiogroup" aria-label="Період" style="grid-template-columns:repeat(4,minmax(0,1fr));margin:18px 0 12px;max-width:440px">${WSP.map(([k,l])=>`<button class="segb ${per[0]===k?'on':''}" role="radio" aria-checked="${per[0]===k}" data-act="wsp" data-p="${k}">${l}</button>`).join('')}</div>`;
 if(!runs.length)return head+seg+`<div class="empty">За цей період оцінок немає. Остання — ${esc(dShort(last.date))}.</div></div></div>`;
 const cell=v=>{if(v==null)return '<td class="hmc nil">·</td>';const f=Math.max(0,Math.min(1,(v-mn)/(mx-mn)));const pc=Math.round(12+f*78);return `<td class="hmc" style="background:color-mix(in srgb,var(--t) ${pc}%,var(--card));color:${pc>55?'#fff':'var(--ink)'}">${fv(v)}</td>`};
 const heat=`<div class="card wshm"><div class="sec" style="margin:0 0 8px">Усі оцінки · ${runs.length}</div><div class="hmw"><table class="hm"><thead><tr><th></th>${runs.map(x=>`<th>${esc(pd(x.date).getDate()+' '+MSL[pd(x.date).getMonth()])}</th>`).join('')}</tr></thead>
  <tbody>${ss.map((c,k)=>`<tr data-act="wss" data-c="${c.id}" class="${ui.wss===c.id?'sel':''}"><th><i style="background:${hcol(k)}"></i>${esc(c.name)}</th>${runs.map(x=>cell(x.vals[c.id])).join('')}</tr>`).join('')}
  <tr class="avg"><th>Середнє</th>${runs.map(x=>`<td>${f1(wAvg(w,x.vals))}</td>`).join('')}</tr></tbody></table></div>
  <div class="row" style="gap:8px;margin-top:10px;font-size:12px;color:var(--mut)">${mn}<span style="display:flex;gap:2px">${[0,.2,.4,.6,.8,1].map(f=>`<span style="width:16px;height:9px;border-radius:2px;background:color-mix(in srgb,var(--t) ${Math.round(12+f*78)}%,var(--card))"></span>`).join('')}</span>${mx} · задоволення</div></div>`;
 const spark=(c,k)=>{const pts=runs.map(x=>x.vals[c.id]).map((v,i)=>({v,i})).filter(o=>o.v!=null);if(!pts.length)return '';const W=140,H=36,n=Math.max(1,runs.length-1);
  const xy=pts.map(o=>[runs.length>1?o.i/n*W:W/2,H-(o.v-mn)/(mx-mn)*H]);const lv=pts[pts.length-1].v,d=lv-pts[0].v;
  return `<button class="wsp ${ui.wss===c.id?'sel':''}" data-act="wss" data-c="${c.id}" style="--c:${hcol(k)}" aria-label="${esc(c.name)}: ${pts.map(o=>fv(o.v)).join(', ')}"><span class="sub" style="display:block;text-align:left">${esc(c.name)}</span><span class="row" style="gap:6px;align-items:baseline"><b>${fv(lv)}</b>${pts.length>1?`<small style="color:${d>0?'var(--up)':d<0?'var(--r)':'var(--mut)'}">${d>0?'+':d<0?'−':'±'}${fv(Math.abs(d))}</small>`:''}</span>
   <svg viewBox="-4 -4 ${W+8} ${H+8}" preserveAspectRatio="none" aria-hidden="true"><polyline points="${xy.map(q=>q.map(z=>z.toFixed(1)).join(',')).join(' ')}" fill="none" stroke="var(--c)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"/><circle cx="${xy[xy.length-1][0].toFixed(1)}" cy="${xy[xy.length-1][1].toFixed(1)}" r="3.2" fill="var(--c)"/></svg></button>`};
 const sel=ss.find(c=>c.id===ui.wss);let big='';
 if(sel){const k=ss.indexOf(sel);const pts=runs.map((x,i)=>({v:x.vals[sel.id],d:x.date,i})).filter(o=>o.v!=null);const W=640,H=180,L=26,B=24,n=Math.max(1,runs.length-1);
  const X=i=>L+(runs.length>1?i/n*(W-L-12):(W-L)/2),Y=v=>8+(H-B-8)*(1-(v-mn)/(mx-mn));const step=Math.max(1,Math.ceil(runs.length/8));
  big=`<div class="card" style="margin-top:12px;--c:${hcol(k)}"><div class="row between"><b style="font-size:16px">${esc(sel.name)}</b><button class="ib" data-act="wss" data-c="${sel.id}" aria-label="Закрити графік">${ic('x')}</button></div>
  <svg viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="${esc(sel.name)}: ${pts.map(o=>dShort(o.d)+' '+fv(o.v)).join(', ')}" style="display:block;margin-top:6px">
  ${[mn,(mn+mx)/2,mx].map(v=>`<line x1="${L}" x2="${W-6}" y1="${Y(v)}" y2="${Y(v)}" stroke="var(--line)"/><text x="${L-6}" y="${Y(v)+4}" text-anchor="end" font-size="11" fill="var(--mut)">${fv(Math.round(v*2)/2)}</text>`).join('')}
  <polyline points="${pts.map(o=>X(o.i).toFixed(1)+','+Y(o.v).toFixed(1)).join(' ')}" fill="none" stroke="var(--c)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
  ${pts.map(o=>`<circle cx="${X(o.i).toFixed(1)}" cy="${Y(o.v).toFixed(1)}" r="4" fill="var(--c)" stroke="var(--card)" stroke-width="2"/><text x="${X(o.i).toFixed(1)}" y="${(Y(o.v)-9).toFixed(1)}" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ink)">${fv(o.v)}</text>`).join('')}
  ${runs.map((x,i)=>i%step&&i!==runs.length-1?'':`<text x="${X(i).toFixed(1)}" y="${H-6}" text-anchor="middle" font-size="11" fill="var(--mut)">${esc(pd(x.date).getDate()+' '+MSL[pd(x.date).getMonth()])}</text>`).join('')}</svg></div>`}
 return head+seg+heat+`</div><div class="sec" style="margin-top:18px">Тенденції по сферах</div><div class="wsps">${ss.map(spark).join('')}</div>${big}</div>`}
"""
r("function vToday(){",js+"function vToday(){")
r("v.innerHTML=({today:vToday,plan:vPlan,tasks:vTasks,goals:vGoals,programs:vPrograms,notes:vNotes}[ui.tab])();","v.innerHTML=({today:vToday,plan:vPlan,tasks:vTasks,goals:vGoals,programs:vPrograms,notes:vNotes,wheelstats:vWheelStats}[ui.tab])();")
# entry points
r("""<button class="btn wide" style="margin-top:14px" data-act="wiz" data-w="${w.id}">${done?'Переглянути й змінити':'Оцінити '+plural(N,'сферу','сфери','сфер')}</button></div></div>`}""",
  """<div class="row" style="gap:8px;margin-top:14px"><button class="btn" style="flex:1" data-act="wiz" data-w="${w.id}">${done?'Переглянути й змінити':'Оцінити '+plural(N,'сферу','сфери','сфер')}</button><button class="btn ghost" data-act="wstats" data-w="${w.id}">${ic('chart')}Аналітика</button></div></div></div>`}""")
r("""<button class="btn ghost wide" data-act="wiz" data-w="${w.id}">Оцінити зараз</button></section>`}""",
  """<div class="two"><button class="btn ghost" data-act="wiz" data-w="${w.id}">Оцінити зараз</button><button class="btn ghost" data-act="wstats" data-w="${w.id}">${ic('chart')}Аналітика</button></div></section>`}""")
r(" case 'wiz':wzOpen(ds.w);break;",""" case 'wstats':ui.wid=ds.w;ui.wback=ui.tab==='wheelstats'?ui.wback:ui.tab;ui.wss=null;ui.tab='wheelstats';$('#view').scrollTop=0;render();break;
 case 'wsback':ui.tab=ui.wback||'today';$('#view').scrollTop=0;render();break;
 case 'wsp':ui.wsp=ds.p;render();break;
 case 'wss':ui.wss=ui.wss===ds.c?null:ds.c;render();break;
 case 'wiz':wzOpen(ds.w);break;""")
# after wizard save, analytics refresh happens via render; css
r("/* week planning */","""/* wheel analytics */
.wsw{max-width:640px}
.wshm{margin-top:4px;overflow:hidden}
.hmw{overflow-x:auto;margin:0 -4px;padding:0 4px}
.hm{border-collapse:separate;border-spacing:3px;font-size:13px;font-variant-numeric:tabular-nums}
.hm th{font-weight:700;color:var(--mut);font-size:12px;white-space:nowrap;padding:0 4px}
.hm tbody th{position:sticky;left:0;background:var(--card);text-align:left;color:var(--ink);font-size:13px;font-weight:600;padding-right:8px;z-index:1}
.hm tbody th i{display:inline-block;width:8px;height:8px;border-radius:2px;margin-right:6px}
.hm tbody tr{cursor:pointer}.hm tbody tr.sel th{color:var(--t)}
.hmc{min-width:34px;height:30px;text-align:center;border-radius:6px;font-weight:700}
.hmc.nil{color:var(--mut);background:var(--soft)}
.hm tr.avg td{text-align:center;color:var(--mut);font-weight:700;font-size:12px;height:24px}
.hm tr.avg th{color:var(--mut);font-size:12px}
.wsps{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.wsp{border:0;background:var(--card);border-radius:14px;padding:10px 12px 6px;text-align:left;color:var(--ink);box-shadow:0 1px 2px rgba(28,31,36,.06);display:flex;flex-direction:column;gap:2px;cursor:pointer}
.wsp.sel{box-shadow:0 0 0 2px var(--c)}
.wsp b{font-size:20px}.wsp small{font-size:12px;font-weight:700}
.wsp svg{width:100%;height:40px;display:block}
@media (min-width:1024px){.wsg{display:grid;grid-template-columns:minmax(0,420px) minmax(0,1fr);gap:28px;align-items:start}.wsg .wshm{margin-top:56px}}
/* week planning */""")
if "\nchart:'" not in s and "chart:'" not in s[s.index('const I={'):s.index('const I={')+30000]:
    r("const I={\n","const I={\nchart:'<path d=\"M4 19.5h16M7 16v-5M12 16V7M17 16v-8\"/>',\n")
open(p,'w').write(s)
