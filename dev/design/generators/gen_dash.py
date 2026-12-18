import json,math
OUT='/home/claude/design6/project'
INK='#1C1F24';MUT='#5E6470';LINE='#E6E4DE';BG='#F6F5F1';CARD='#FFFFFF';TEAL='#1F6F66';TEALBG='#E4F0EE';RED='#B93A33';REDBG='#FBE9E7';AMB='#9A5B12';AMBBG='#FBF0DF';UP='#2E7D4F'
PC={'fin':'#C2833A','de':'#3E6FB0','en':'#2E8B6F','no':'#6B7280'}
def svg(p,s=20,sw=2):return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:none">{p}</svg>'
IC={'grid':'<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>','sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>','cal':'<rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>','list':'<path d="M9 6h11M9 12h11M9 18h11M4 6l1 1 2-2M4 12l1 1 2-2M4 18l1 1 2-2"/>','goal':'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/>','layers':'<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>','road':'<path d="M4 6h10M4 12h16M4 18h7"/><circle cx="17" cy="6" r="2"/><circle cx="14" cy="18" r="2"/>','right':'<path d="M9 6l6 6-6 6"/>','alert':'<path d="M12 4l9 16H3z"/><path d="M12 10v4M12 17v.5"/>','inbox':'<path d="M4 13l2-8h12l2 8v6H4z"/><path d="M4 13h5l1 2h4l1-2h5"/>','check':'<path d="M5 12l5 5 9-10"/>'}
def aside():
    it=[('grid','Огляд'),('sun','Сьогодні'),('cal','План'),('list','Задачі'),('goal','Цілі'),('layers','Програми'),('road','Дорожня карта')]
    h=f'<aside style="width:220px;flex:none;background:{CARD};border-right:1px solid {LINE};padding:24px 14px;box-sizing:border-box;display:flex;flex-direction:column;gap:4px"><div style="display:flex;align-items:center;gap:10px;font-size:20px;font-weight:800;padding:0 10px 18px"><span style="width:32px;height:32px;border-radius:10px;background:{TEALBG};color:{TEAL};display:flex;align-items:center;justify-content:center">{svg(IC["goal"],18)}</span>Цілі</div>'
    for k,n in it:
        on=n=='Огляд';h+=f'<a href="#" style="display:flex;align-items:center;gap:12px;min-height:44px;padding:0 12px;border-radius:10px;text-decoration:none;font-size:15px;font-weight:700;color:{TEAL if on else INK};background:{TEALBG if on else "transparent"}">{svg(IC[k])}{n}</a>'
    return h+'</aside>'
def card(inner,style=''):return f'<section style="background:{CARD};border:1px solid {LINE};border-radius:16px;padding:18px 20px;box-sizing:border-box;{style}">{inner}</section>'
def h2(t,extra=''):return f'<div style="display:flex;align-items:baseline;justify-content:space-between;gap:8px;margin-bottom:12px"><h2 style="margin:0;font-size:17px;font-weight:800">{t}</h2>{extra}</div>'
def link(t):return f'<a href="#" style="font-size:13px;font-weight:700;color:{TEAL};text-decoration:none;white-space:nowrap">{t} ›</a>'
def bar(p,c,h=8,bg='#EFEDE7'):return f'<div style="height:{h}px;border-radius:{h}px;background:{bg};overflow:hidden"><div style="width:{p}%;height:100%;background:{c};border-radius:{h}px"></div></div>'
def pill(t,c,bg):return f'<span style="font-size:11.5px;font-weight:800;color:{c};background:{bg};border-radius:6px;padding:2px 7px;white-space:nowrap">{t}</span>'
# ---- data
KPI=[('Задачі цього тижня','18 з 26','69% виконано · минулого тижня 62%',69,TEAL),('Цілі в роботі','8','ще 1 ціль виконана в грудні',None,None),('Найближчий термін','24 груд','Кімната доньки · через 6 днів · 3 з 4',None,None),('Колесо балансу','6,1','9 груд · −0,3 до попереднього',None,None)]
PROGS=[('fin','Фінансова безпека 2027','30 лист — 2 лип',8,[('Подовжити виплати до червня 2027',6,10,'22 січ',None),('Оплата садочка на пів року',1,3,'28 січ',None)]),
 ('de','Німецька до A2','14 лист — 13 трав',17,[('Розуміти телефонні розмови',2,6,'28 лют','late'),('Скласти іспит A2',0,4,'13 трав',None)]),
 ('en','Енергія і сон','без дат',None,[('Лягати спати до 23:00',5,7,'звичка · 5 з 7 днів',None),('Гуляти 30 хвилин щодня',4,7,'звичка · 4 з 7 днів',None)]),
 ('no','Без програми','',None,[('Підготувати кімнату доньки до зими',3,4,'24 груд',None),('Зимовий гардероб',0,3,'28 груд','risk')])]
DUE=[('19 груд','завтра','Задача','Купити теплий килимок','Кімната доньки',None),('24 груд','за 6 дн','Ціль','Підготувати кімнату доньки до зими','3 з 4 задач',None),('26 груд','за 8 дн','Задача','Отримати витяжку про подовження § 24','Подовжити виплати',None),('28 груд','за 10 дн','Ціль','Зимовий гардероб','0 з 3 задач','risk'),('30 груд','за 12 дн','Задача','Подати Weiterbewilligung у Jobcenter','Подовжити виплати',None)]
WEEKS=[('Лист 3',11),('Лист 4',14),('Груд 1',9),('Груд 2',16),('Груд 3',18)]
WEEKS=[('Жовт 4',12),('Лист 1',10),('Лист 2',13),('Лист 3',11),('Лист 4',14),('Груд 1',9),('Груд 2',16),('Груд 3',18)]
HAB=[('Лягати спати до 23:00',[1,1,0,1,1,1,0],3),('Гуляти 30 хвилин щодня',[1,0,1,1,0,1,0],0),('Ранкова зарядка 10 хв',[1,1,1,1,0,1,1],2)]
WH=[('Здоров’я',6),('Стосунки',8),('Сім’я',7),('Робота',5),('Забезпеченість',5),('Розвиток',6),('Відпочинок',5),('Духовність',7)]
def kpis(cols):
    out=''
    for t,v,s,p,c in KPI:
        extra=bar(p,c,6) if p else ''
        warn=pill('2 під загрозою',RED,REDBG) if t=='Цілі в роботі' else ''
        out+=card(f'<div style="font-size:13px;font-weight:700;color:{MUT}">{t}</div><div style="display:flex;align-items:baseline;gap:8px;margin:6px 0 6px"><span style="font-size:30px;font-weight:800;letter-spacing:-.01em">{v}</span>{warn}</div><div style="font-size:12.5px;color:{MUT};margin-bottom:{8 if p else 0}px">{s}</div>{extra}','padding:16px 18px')
    return f'<div style="display:grid;grid-template-columns:repeat({cols},minmax(0,1fr));gap:12px">{out}</div>'
def progs(compact=False):
    rows=''
    for k,n,per,tp,gs in PROGS:
        c=PC[k];done=sum(g[1] for g in gs);tot=sum(g[2] for g in gs);gp=round(done/tot*100)
        head=f'<div style="display:flex;align-items:center;gap:8px"><span style="width:10px;height:10px;border-radius:3px;background:{c};flex:none"></span><span style="font-size:15px;font-weight:800;flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{n}</span><span style="font-size:12px;color:{MUT};white-space:nowrap">{per}</span></div>'
        if k!='no':
            head+=f'<div style="display:grid;grid-template-columns:{"1fr" if compact else "1fr 1fr"};gap:{6 if compact else 16}px;margin:10px 0 4px 18px"><div><div style="display:flex;justify-content:space-between;font-size:12px;color:{MUT};margin-bottom:4px"><span>Задачі цілей</span><b style="color:{INK}">{gp}%</b></div>{bar(gp,c)}</div>'+(f'<div><div style="display:flex;justify-content:space-between;font-size:12px;color:{MUT};margin-bottom:4px"><span>Минуло часу</span><b style="color:{INK}">{tp}%</b></div>{bar(tp,"#B9B6AE")}</div>' if tp is not None else f'<div style="font-size:12px;color:{MUT};align-self:end">Без дат — лише прогрес задач</div>')+'</div>'
        gl=''
        for gn,d,t,due,st in gs:
            p=round(d/t*100);flag=pill('після терміну',RED,REDBG) if st=='late' else pill('під загрозою',AMB,AMBBG) if st=='risk' else ''
            gl+=f'<div style="display:grid;grid-template-columns:minmax(0,1fr) {"70px" if compact else "120px"} {"" if compact else "auto"};align-items:center;gap:10px;padding:7px 0;border-top:1px solid {LINE}"><div style="min-width:0"><div style="font-size:13.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{gn}</div><div style="font-size:12px;color:{MUT};display:flex;gap:6px;align-items:center;margin-top:2px;flex-wrap:wrap">{"термін "+due if due[0].isdigit() else due}{flag}</div></div><div>{bar(p,c,6)}</div>'+('' if compact else f'<span style="font-size:12.5px;font-weight:700;color:{MUT};width:42px;text-align:right">{d}/{t}</span>')+'</div>'
        rows+=f'<div style="padding:12px 0 6px;{"" if k=="fin" else "border-top:1px solid "+LINE}">{head}<div style="margin:6px 0 0 18px">{gl}</div></div>'
    return card(h2('Програми й цілі',link('Структура'))+f'<p style="margin:-6px 0 0;font-size:12.5px;color:{MUT}">Прогрес — частка виконаних задач. Поруч — скільки часу програми вже минуло.</p>'+rows)
def dues():
    r=''
    for d,rel,kind,n,sub,st in DUE:
        r+=f'<div style="display:flex;gap:12px;padding:9px 0;border-top:1px solid {LINE};align-items:flex-start"><div style="width:54px;flex:none"><div style="font-size:13.5px;font-weight:800">{d}</div><div style="font-size:11.5px;color:{MUT}">{rel}</div></div><div style="min-width:0;flex:1"><div style="display:flex;gap:6px;align-items:center"><span style="font-size:11px;font-weight:800;color:{TEAL if kind=="Ціль" else MUT};text-transform:uppercase;letter-spacing:.04em">{kind}</span>{pill("під загрозою",AMB,AMBBG) if st else ""}</div><div style="font-size:13.5px;font-weight:600;margin-top:2px">{n}</div><div style="font-size:12px;color:{MUT};margin-top:1px">{sub}</div></div></div>'
    return card(h2('Терміни на 2 тижні',link('План'))+r)
def rhythm(w=330,h=120):
    mx=20;bw=(w-20)/len(WEEKS);s=''
    for i,(l,v) in enumerate(WEEKS):
        bh=v/mx*(h-16);x=10+i*bw;cur=i==len(WEEKS)-1
        s+=f'<rect x="{x+bw*.18:.1f}" y="{h-bh:.1f}" width="{bw*.64:.1f}" height="{bh:.1f}" rx="4" fill="{TEAL if cur else "#B7D3CF"}"/><text x="{x+bw/2:.1f}" y="{h-bh-5:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{INK if cur else MUT}">{v}</text><text x="{x+bw/2:.1f}" y="{h+16}" text-anchor="middle" font-size="10.5" fill="{MUT}">{l}</text>'
    chart=f'<svg viewBox="0 0 {w} {h+22}" width="100%" role="img" aria-label="Виконані задачі за останні 8 тижнів: від 9 до 18, цього тижня 18">{s}</svg>'
    return card(h2('Ритм',link('Задачі'))+f'<p style="margin:-6px 0 10px;font-size:12.5px;color:{MUT}">Виконані задачі по тижнях. Цей тиждень — найкращий за 2 місяці.</p>'+chart)
def habits():
    r=''
    for n,ds,st in HAB:
        dots=''.join(f'<span style="width:16px;height:16px;border-radius:50%;background:{TEAL if d else "#EFEDE7"};display:inline-block"></span>' for d in ds)
        r+=f'<div style="padding:9px 0;border-top:1px solid {LINE}"><div style="display:flex;justify-content:space-between;gap:8px"><span style="font-size:13.5px;font-weight:600">{n}</span><span style="font-size:12px;color:{MUT};white-space:nowrap">{sum(ds)} з 7{" · серія "+str(st) if st else ""}</span></div><div style="display:flex;gap:6px;margin-top:6px">{dots}</div></div>'
    return card(h2('Звички тижня')+f'<div style="display:flex;gap:6px;font-size:10.5px;color:{MUT};font-weight:700;margin:-4px 0 2px">{"".join(f"<span style=\"width:16px;text-align:center\">{d}</span>" for d in ["Нд","Пн","Вт","Ср","Чт","Пт","Сб"])}</div>'+r)
def wheel(sz=150):
    c=sz/2;R=sz/2-6;pts=[];ax=''
    for i,(n,v) in enumerate(WH):
        a=-math.pi/2+i*2*math.pi/8;pts.append(f'{c+R*v/10*math.cos(a):.1f},{c+R*v/10*math.sin(a):.1f}');ax+=f'<line x1="{c}" y1="{c}" x2="{c+R*math.cos(a):.1f}" y2="{c+R*math.sin(a):.1f}" stroke="{LINE}"/>'
    g=''.join(f'<circle cx="{c}" cy="{c}" r="{R*k/10:.1f}" fill="none" stroke="{LINE}"/>' for k in (5,10))
    w=f'<svg viewBox="0 0 {sz} {sz}" width="{sz}" height="{sz}" role="img" aria-label="Колесо балансу 9 грудня, середнє 6,1" style="flex:none">{g}{ax}<polygon points="{" ".join(pts)}" fill="rgba(31,111,102,.22)" stroke="{TEAL}" stroke-width="2"/></svg>'
    side=f'<div style="min-width:0"><div style="font-size:30px;font-weight:800">6,1 <span style="font-size:13px;font-weight:700;color:{RED}">−0,3</span></div><div style="font-size:12.5px;color:{MUT};margin-bottom:8px">9 груд · наступна оцінка через 5 днів</div><div style="font-size:13px"><span style="color:{MUT}">Найвище:</span> <b>Стосунки 8</b></div><div style="font-size:13px;margin-top:2px"><span style="color:{MUT}">Найнижче:</span> <b>Забезпеченість 5</b></div><div style="font-size:12px;color:{MUT};margin-top:8px">Сфера «Забезпеченість» ↔ програма «Фінансова безпека 2027»</div></div>'
    return card(h2('Колесо балансу',link('Аналітика'))+f'<div style="display:flex;gap:16px;align-items:center">{w}{side}</div>')
def inbox():
    return card(f'<div style="display:flex;align-items:center;gap:14px"><span style="width:44px;height:44px;border-radius:12px;background:{AMBBG};color:{AMB};display:flex;align-items:center;justify-content:center;flex:none">{svg(IC["inbox"],22)}</span><div style="flex:1;min-width:0"><div style="font-size:15px;font-weight:800">Вхідні · 4</div><div style="font-size:12.5px;color:{MUT}">задачі без цілі · найстаріша — 11 днів</div></div><a href="#" style="height:40px;padding:0 14px;border-radius:10px;background:{TEAL};color:#fff;font-weight:800;font-size:14px;display:flex;align-items:center;text-decoration:none">Розібрати</a></div>')
def notes():
    return card(f'<div style="display:flex;align-items:center;gap:14px"><span style="width:44px;height:44px;border-radius:12px;background:{TEALBG};color:{TEAL};display:flex;align-items:center;justify-content:center;flex:none">{svg(IC["list"],22)}</span><div style="flex:1;min-width:0"><div style="font-size:15px;font-weight:800">Нотатки · 3 цього тижня</div><div style="font-size:12.5px;color:{MUT}">Питання дня: 5 з 7 відповідей</div></div>{link("Відкрити")}</div>')
HEAD=lambda: f'<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&amp;display=swap" rel="stylesheet"><style>body{{margin:0}}</style>'
def seg():return f'<div style="display:flex;gap:2px;background:#EFEDE7;border-radius:12px;padding:4px">'+''.join(f'<button style="border:0;border-radius:9px;padding:8px 14px;font:inherit;font-size:14px;font-weight:700;background:{CARD if on else "transparent"};color:{INK if on else MUT};box-shadow:{"0 1px 2px rgba(28,31,36,.12)" if on else "none"}">{t}</button>' for t,on in [('Тиждень',True),('Місяць',False),('Квартал',False)])+'</div>'
def page(name,title,body,w,h):
    html=f'''<!doctype html><html lang="uk"><head><meta charset="utf-8"><title>{title}</title><script src="./support.js"></script></head><body><x-dc><helmet>{HEAD()}</helmet>{body}</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}</script></body></html>'''
    open(f'{OUT}/{name}.dc.html','w').write(html)
DW,DH=1440,1300
desk=f'''<div style="width:{DW}px;min-height:{DH}px;display:flex;background:{BG};color:{INK};font-family:Manrope,system-ui,sans-serif">{aside()}
<main style="flex:1;min-width:0;padding:28px 32px 36px;display:flex;flex-direction:column;gap:16px">
<div style="display:flex;align-items:flex-end;justify-content:space-between;gap:16px"><div><p style="margin:0;font-size:13px;font-weight:600;color:{MUT}">П’ятниця, 18 грудня · тиждень Груд 3</p><h1 style="margin:0;font-size:30px;font-weight:800">Огляд</h1></div>{seg()}</div>
{kpis(4)}
<div style="display:grid;grid-template-columns:minmax(0,1.65fr) minmax(0,1fr);gap:16px;align-items:start">{progs()}<div style="display:flex;flex-direction:column;gap:16px">{dues()}{inbox()}</div></div>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:start">{rhythm()}{habits()}{wheel(140)}</div>
</main></div>'''
page('Main','Огляд — комп’ютер',desk,DW,DH)
MW,MH=390,2820
tabs=''.join(f'<a href="#" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:3px;font-size:11px;font-weight:700;text-decoration:none;color:{TEAL if n=="Огляд" else MUT}">{svg(IC[k],22)}{n}</a>' for k,n in [('grid','Огляд'),('sun','Сьогодні'),('cal','План'),('goal','Цілі'),('layers','Програми')])
mob=f'''<div style="width:{MW}px;min-height:{MH}px;background:{BG};color:{INK};font-family:Manrope,system-ui,sans-serif;position:relative">
<div style="padding:20px 16px 100px;display:flex;flex-direction:column;gap:12px">
<div><p style="margin:0;font-size:13px;font-weight:600;color:{MUT}">П’ятниця, 18 грудня</p><h1 style="margin:0 0 8px;font-size:28px;font-weight:800">Огляд</h1>{seg()}</div>
{kpis(2)}{dues()}{progs(True)}{habits()}{wheel(120)}{rhythm(330,100)}{inbox()}{notes()}</div>
<nav style="position:absolute;left:0;right:0;bottom:0;height:76px;background:{CARD};border-top:1px solid {LINE};display:flex;align-items:center;padding-bottom:10px;box-sizing:border-box">{tabs}</nav></div>'''
page('Mobile','Огляд — телефон',mob,MW,MH)
notes_={'logic':{'x':-560,'y':0,'w':480,'fill':'teal','text':'Як побудовано Огляд\n\n• Він повторює структуру застосунку: Програми → Цілі → Задачі, плюс Колесо балансу, звички, Вхідні й Нотатки.\n• Верхній ряд — 4 числа: задачі тижня, цілі в роботі (з тими, що під загрозою), найближчий термін, останнє колесо.\n• «Програми й цілі»: прогрес = частка виконаних задач; поруч — скільки часу програми минуло. Якщо задач зроблено помітно менше, ніж минуло часу, — це видно одразу.\n• «Під загрозою»: до терміну ≤ 14 днів, а виконано < 50% задач. «Після терміну»: період цілі закінчується пізніше за термін.\n• «Терміни на 2 тижні» — цілі й задачі з датами, найближчі першими.\n• «Ритм» — виконані задачі по тижнях; «Звички» — повторювані задачі цього тижня, з серією.\n• Колесо: сфера з найнижчою оцінкою зв’язана з програмою, яка на неї працює.\n• Перемикач Тиждень / Місяць / Квартал змінює всі числа разом.\n• Кожен блок веде на свій екран: Структура, План, Задачі, Аналітика колеса.'},
'q':{'x':-560,'y':720,'w':480,'fill':'yellow','text':'Питання до тебе\n\n1. Де жити Огляду: першим пунктом меню (як на макеті) чи окремою кнопкою з «Сьогодні»? На телефоні в нижній панелі місце обмежене — тоді «Огляд» заміняє один пункт.\n2. Чи підходить правило «під загрозою» (≤ 14 днів і < 50% задач)?\n3. Що прибрати, якщо забагато: Ритм, Звички чи Нотатки?'}}
cv={'v':3,'createdOnFiles':{'v':1,'at':'2026-12-18T18:50:00Z'},'title':'Цілі — Огляд (дешборд)','launch':{'view':'canvas'},'pages':[],'boards':{'Main.dc.html':{'x':0,'y':0,'w':DW,'h':DH,'title':'Огляд — комп’ютер'},'Mobile.dc.html':{'x':DW+80,'y':0,'w':MW,'h':MH,'title':'Огляд — телефон'}},'order':['Main.dc.html','Mobile.dc.html'],'notes':notes_,'designSystems':[]}
json.dump(cv,open(f'{OUT}/canvas.json','w'),ensure_ascii=False,indent=1);print('ok')
