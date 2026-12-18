import datetime as dt, json, os
OUT='/home/claude/design5/project'
INK='#1C1F24';MUT='#5E6470';LINE='#E6E4DE';BG='#F6F5F1';CARD='#FFFFFF';TEAL='#1F6F66';TEALBG='#E4F0EE';RED='#C8423B'
P={'fin':('#C2833A','#F6E7D3'),'de':('#3E6FB0','#DCE7F5'),'en':('#2E8B6F','#D7EEE5'),'no':('#6B7280','#E9E9EC')}
def svg(path,sz=20,sw=2):return f'<svg viewBox="0 0 24 24" width="{sz}" height="{sz}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:none">{path}</svg>'
IC={'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
'cal':'<rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>','list':'<path d="M9 6h11M9 12h11M9 18h11M4 6l1 1 2-2M4 12l1 1 2-2M4 18l1 1 2-2"/>',
'goal':'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/>','layers':'<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
'road':'<path d="M4 6h10M4 12h16M4 18h7"/><circle cx="17" cy="6" r="2"/><circle cx="14" cy="18" r="2"/>',
'left':'<path d="M15 6l-6 6 6 6"/>','right':'<path d="M9 6l6 6-6 6"/>','plus':'<path d="M12 5v14M5 12h14"/>','down':'<path d="M6 9l6 6 6-6"/>','grip':'<circle cx="9" cy="6" r="1"/><circle cx="15" cy="6" r="1"/><circle cx="9" cy="12" r="1"/><circle cx="15" cy="12" r="1"/><circle cx="9" cy="18" r="1"/><circle cx="15" cy="18" r="1"/>'}
def aside():
    it=[('sun','Сьогодні'),('cal','План'),('list','Задачі'),('goal','Цілі'),('layers','Програми'),('road','Дорожня карта')]
    h=f'<aside style="width:220px;flex:none;background:{CARD};border-right:1px solid {LINE};padding:24px 14px;box-sizing:border-box;display:flex;flex-direction:column;gap:4px">'
    h+=f'<div style="display:flex;align-items:center;gap:10px;font-size:20px;font-weight:800;padding:0 10px 18px"><span style="width:32px;height:32px;border-radius:10px;background:{TEALBG};color:{TEAL};display:flex;align-items:center;justify-content:center">{svg(IC["goal"],18)}</span>Цілі</div>'
    for k,n in it:
        on=n=='Дорожня карта'
        h+=f'<a href="#" style="display:flex;align-items:center;gap:12px;min-height:44px;padding:0 12px;border-radius:10px;text-decoration:none;font-size:15px;font-weight:700;color:{TEAL if on else INK};background:{TEALBG if on else "transparent"}">{svg(IC[k])}{n}</a>'
    return h+'</aside>'
def D(s):return dt.date.fromisoformat(s)
UA=['Січ','Лют','Бер','Квіт','Трав','Черв','Лип','Серп','Вер','Жовт','Лист','Груд']
UAg=['січ','лют','бер','квіт','трав','черв','лип','серп','вер','жовт','лист','груд']
def ds(d):d=D(d);return f'{d.day} {UAg[d.month-1]}'
TODAY=D('2026-12-14')
LW=250  # label column
GW=1280-220-64-LW  # grid width = 746
def mk_scale(mode):
    if mode=='m':
        a=D('2026-11-01');cols=[];d=a
        for i in range(12):
            n=dt.date(d.year+(d.month//12),d.month%12+1,1);cols.append((d,n,UA[d.month-1]+('' if d.month!=1 else ' ’'+str(d.year)[2:]) ));d=n
        b=d
    else:
        a=D('2026-11-30');cols=[]
        for i in range(13):
            s=a+dt.timedelta(7*i);e=s+dt.timedelta(7)
            # week of month name like «Груд 2»
            th=s+dt.timedelta(3);n=(th.day-1)//7+1
            cols.append((s,e,f'{UA[th.month-1]} {n}'))
        b=a+dt.timedelta(91)
    span=(b-a).days
    X=lambda d:round((D(d) if isinstance(d,str) else d).__sub__(a).days/span*GW,1)
    return a,b,cols,X
def header(mode,extra=''):
    seg=''.join(f'<button style="border:0;border-radius:9px;padding:8px 14px;font-size:14px;font-weight:700;background:{CARD if on else "transparent"};color:{INK if on else MUT};box-shadow:{"0 1px 2px rgba(28,31,36,.12)" if on else "none"}">{t}</button>' for t,on in [('Місяці · рік',mode=='m'),('Тижні · квартал',mode=='w')])
    rng='Листопад 2026 — жовтень 2027' if mode=='m' else '30 листопада 2026 — 28 лютого 2027'
    return f'''<div style="display:flex;align-items:flex-end;justify-content:space-between;gap:16px"><div><p style="margin:0;font-size:13px;font-weight:600;color:{MUT}">{rng}</p><h1 style="margin:0;font-size:30px;font-weight:800">Дорожня карта</h1></div>
<div style="display:flex;align-items:center;gap:8px"><div style="display:flex;gap:2px;background:#EFEDE7;border-radius:12px;padding:4px">{seg}</div>
<button style="width:40px;height:40px;border-radius:10px;border:1px solid {LINE};background:{CARD};display:flex;align-items:center;justify-content:center;color:{INK}">{svg(IC["left"],18)}</button><button style="height:40px;padding:0 14px;border-radius:10px;border:1px solid {LINE};background:{CARD};font-weight:700;font-size:14px;color:{INK}">Сьогодні</button><button style="width:40px;height:40px;border-radius:10px;border:1px solid {LINE};background:{CARD};display:flex;align-items:center;justify-content:center;color:{INK}">{svg(IC["right"],18)}</button>
<button style="height:40px;padding:0 16px;border-radius:10px;border:0;background:{TEAL};color:#fff;font-weight:700;font-size:14px;display:flex;align-items:center;gap:6px">{svg(IC["plus"],16)}Програма</button>{extra}</div></div>'''
# data
# goal: (name, period from, period to, due, done)
PROGS=[('fin','Фінансова безпека 2027','2026-11-30','2027-07-02',[('Подовжити виплати до червня 2027','2026-12-01','2027-01-10','2027-01-22',False),('Оплата садочка на пів року',None,None,'2027-01-28',False)]),
 ('de','Німецька до A2','2026-11-14','2027-05-13',[('Розуміти телефонні розмови','2026-12-01','2027-02-12','2027-02-28',False),('Скласти іспит A2','2027-03-01','2027-04-30','2027-05-13',False)]),
 ('en','Енергія і сон',None,None,[('Лягати спати до 23:00','2026-12-07','2027-01-04',None,False)]),
 ('no','Без програми',None,None,[('Подарунки на Миколая',None,None,'2026-12-12',True),('Підготувати кімнату доньки до зими','2026-12-05','2026-12-20','2026-12-24',False),('Зимовий гардероб',None,None,'2026-12-28',False)])]
UNS=[('en','Гуляти 30 хвилин щодня','Енергія і сон'),('en','Ранкова зарядка 10 хвилин','Енергія і сон')]
RH=40
TC={'Подовжити виплати до червня 2027':10,'Оплата садочка на пів року':3,'Розуміти телефонні розмови':6,'Скласти іспит A2':4,'Лягати спати до 23:00':2,'Подарунки на Миколая':5,'Підготувати кімнату доньки до зими':4,'Зимовий гардероб':3}
EXP='Подовжити виплати до червня 2027'
# (name, due, lim, done)
TASKS=[('Нагадати Ausländerbehörde про лист','2026-12-14',None,False),('Скласти пакет документів для Jobcenter','2026-12-14',None,False),
 ('Отримати витяжку про подовження § 24','2026-12-26',('2026-12-21','2026-12-28'),False),('Подати Weiterbewilligung у Jobcenter','2026-12-30',None,False),
 ('Записатися на консультацію в Caritas',None,('2027-01-04','2027-01-15'),False),('Знайти копію договору оренди',None,None,False)]
TR=30
def bar(x1,x2,top,h,c,bg,label,strong=False,extra='',sel='',dates='',lx=None):
    w=max(x2-x1,8)
    inside=w>130
    st=f'position:absolute;left:{x1}px;top:{top}px;width:{w}px;height:{h}px;border-radius:{8 if strong else 7}px;background:{c if strong else bg};border:1.5px solid {c};box-sizing:border-box;display:flex;align-items:center;{sel}'
    txt=f'<span style="padding:0 10px;font-size:{13 if strong else 12.5}px;font-weight:{800 if strong else 700};color:{"#fff" if strong else INK};white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{label}</span>' if inside else ''
    out=f'<div style="{st}">{txt}<span style="position:absolute;left:-1px;top:4px;bottom:4px;width:4px;border-radius:2px;background:{"rgba(255,255,255,.7)" if strong else c};opacity:{1 if sel else 0}"></span><span style="position:absolute;right:-1px;top:4px;bottom:4px;width:4px;border-radius:2px;background:{"rgba(255,255,255,.7)" if strong else c};opacity:{1 if sel else 0}"></span>{extra}</div>'
    if not inside:out+=f'<span style="position:absolute;left:{(lx if lx else x1+w)+8}px;top:{top+h/2-9}px;font-size:12.5px;font-weight:700;color:{INK};white-space:nowrap">{label}</span>'
    return out
def mile(x,top,c,label,done=False):
    return f'<div style="position:absolute;left:{x-8}px;top:{top+RH/2-8}px;width:16px;height:16px;transform:rotate(45deg);border-radius:3px;background:{c if not done else CARD};border:2px solid {c};box-sizing:border-box"></div><span style="position:absolute;left:{x+14}px;top:{top+RH/2-9}px;font-size:12.5px;font-weight:700;color:{MUT if done else INK};white-space:nowrap;{"text-decoration:line-through" if done else ""}">{label}</span>'
def grid(mode,rows_h,cols,X,weekend=False):
    g=''
    for i,(s,e,n) in enumerate(cols):
        x=X(s);w=X(e)-x
        if mode=='m' and s.month in (1,):g+=f'<div style="position:absolute;left:{x}px;top:0;bottom:0;border-left:1.5px solid #D3D0C8"></div>'
        else:g+=f'<div style="position:absolute;left:{x}px;top:0;bottom:0;border-left:1px solid {LINE}"></div>'
    tx=X(TODAY)
    g+=f'<div style="position:absolute;left:{tx-1}px;top:-6px;bottom:0;width:2px;background:{RED};border-radius:1px"></div>'
    return g
def colhead(mode,cols,X):
    h=f'<div style="position:relative;height:44px;border-bottom:1px solid {LINE}">'
    if mode=='m':
        # quarter band
        for q,(qs,qn) in enumerate([('2026-10-01','IV кв 2026'),('2027-01-01','I кв 2027'),('2027-04-01','II кв'),('2027-07-01','III кв'),('2027-10-01','IV кв')]):
            x=max(0,X(qs));h+=f'<span style="position:absolute;left:{x+6}px;top:2px;font-size:11px;font-weight:700;color:{MUT};letter-spacing:.02em">{qn}</span>'
    else:
        for m,lab in [('2026-12-01','Грудень 2026'),('2027-01-01','Січень 2027'),('2027-02-01','Лютий')]:
            h+=f'<span style="position:absolute;left:{X(m)+6}px;top:2px;font-size:11px;font-weight:700;color:{MUT}">{lab}</span>'
    for s,e,n in cols:
        x=X(s);w=X(e)-x;cur=s<=TODAY<e
        h+=f'<span style="position:absolute;left:{x}px;width:{w}px;top:20px;text-align:center;font-size:12.5px;font-weight:{800 if cur else 700};color:{TEAL if cur else INK}">{n}</span>'
    h+=f'<span style="position:absolute;left:{X(TODAY)-24}px;top:-14px;width:48px;text-align:center;font-size:10.5px;font-weight:800;color:#fff;background:{RED};border-radius:6px;padding:1px 0">14 груд</span>'
    return h+'</div>'
def board(mode,state=''):
    a,b,cols,X=mk_scale(mode)
    labels='';body='';y=0;hl=''
    for key,name,s,e,goals in PROGS:
        c,bg=P[key];prog=key!='no'
        # program row
        lab=f'<div style="height:{RH}px;display:flex;align-items:center;gap:8px;padding:0 10px 0 4px;box-sizing:border-box;{"background:#FBFAF7" if state=="add" and key=="de" else ""}"><span style="color:{MUT};display:flex">{svg(IC["down"],14)}</span><span style="width:10px;height:10px;border-radius:3px;background:{c};flex:none"></span><span style="font-size:14px;font-weight:800;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1;color:{INK if prog else MUT}">{name}</span>{"<span style=\"font-size:11px;font-weight:700;color:"+MUT+";border:1px dashed #C9C6BE;border-radius:6px;padding:1px 6px\">без дат</span>" if prog and not s else ""}</div>'
        labels+=lab
        if prog and s:
            x1,x2=X(max(D(s),a)),X(min(D(e),b))
            if state=='drag' and key=='de':
                body+=f'<div style="position:absolute;left:{x1}px;top:{y+6}px;width:{x2-x1}px;height:28px;border-radius:8px;border:1.5px dashed {c};opacity:.55;box-sizing:border-box"></div>'
                nx1=X('2026-12-15');nx2=X('2027-06-13')
                body+=bar(nx1,nx2,y+4,28,c,bg,name,True,sel='box-shadow:0 10px 24px rgba(28,31,36,.22);transform:translateY(-2px);cursor:grabbing;')
                body+=f'<div style="position:absolute;left:{nx1}px;top:{y-26}px;background:{INK};color:#fff;font-size:12px;font-weight:700;border-radius:7px;padding:4px 8px;white-space:nowrap">15 груд — 13 черв · зсув +1 міс</div>'
            else:
                body+=bar(x1,x2,y+6,28,c,bg,name,True,extra=(f'<span style="position:absolute;left:-14px;top:5px;color:#fff">‹</span>' if D(s)<a else ''))
        elif prog and state=='add' and False:pass
        y+=RH
        for gn,gs,ge,gd,done in goals:
            ex=state=='expand' and gn==EXP;n=TC.get(gn,0)
            labels+=f'<div style="height:{RH}px;display:flex;align-items:center;gap:4px;padding:0 10px 0 22px;box-sizing:border-box;{"background:#FBFAF7" if ex else ""}"><span style="color:{MUT};display:flex;transform:rotate({0 if ex else -90}deg)">{svg(IC["down"],13)}</span><span style="font-size:13.5px;font-weight:{700 if ex else 600};white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1;color:{MUT if done else INK};{"text-decoration:line-through" if done else ""}">{gn}</span><span style="font-size:11.5px;font-weight:700;color:{MUT}">{n}</span></div>'
            first=gs or gd
            if first and D(first)>=b:
                body+=f'<span style="position:absolute;right:8px;top:{y+11}px;font-size:12px;font-weight:700;color:{c};background:{bg};border-radius:6px;padding:2px 7px">{ds(first)} →</span>'
            elif gs:
                x1,x2=X(max(D(gs),a)),X(min(D(ge),b))
                if state=='resize' and gn=='Розуміти телефонні розмови':
                    nx2=X('2027-03-05')
                    body+=bar(x1,nx2,y+10,20,c,bg,gn,sel=f'box-shadow:0 0 0 3px {bg};')
                    body+=f'<div style="position:absolute;left:{nx2-2}px;top:{y+4}px;width:4px;height:32px;border-radius:2px;background:{c}"></div><div style="position:absolute;left:{nx2-1}px;top:{y-24}px;transform:translateX(-50%);background:{INK};color:#fff;font-size:12px;font-weight:700;border-radius:7px;padding:4px 8px;white-space:nowrap">період до 5 бер · термін 28 лют не змінюється</div>'
                    ge2='2027-03-05'
                else:
                    lx=X(gd)+8 if gd and a<=D(gd)<b and X(gd)>=x2-4 else None
                    body+=bar(x1,x2,y+10,20,c,bg,gn,sel=(f'box-shadow:0 0 0 3px {bg};' if state=='hover' and gn=='Скласти іспит A2' else ''),lx=lx)
                if gd and a<=D(gd)<b:
                    dx=X(gd);late=state=='resize' and gn=='Розуміти телефонні розмови'
                    body+=f'<div title="Термін {ds(gd)}" style="position:absolute;left:{dx-6}px;top:{y+RH/2-6}px;width:12px;height:12px;transform:rotate(45deg);border-radius:2px;background:{RED if late else c};border:2px solid {CARD};box-sizing:border-box;box-shadow:0 0 0 1px {RED if late else c};z-index:2"></div>'
                    if late:body+=f'<span style="position:absolute;left:{dx-30}px;top:{y+RH-4}px;font-size:11px;font-weight:700;color:{RED};white-space:nowrap">після терміну</span>'
            elif gd:
                body+=mile(X(gd),y,c,gn,done)
            y+=RH
            if ex:
                body+=f'<div style="position:absolute;left:0;right:0;top:{y}px;height:{TR*len(TASKS)+TR}px;background:rgba(239,237,231,.45)"></div>'
                for tn,td,tl,tdone in TASKS:
                    late=td and D(td)<TODAY
                    labels+=f'<div style="height:{TR}px;display:flex;align-items:center;gap:8px;padding:0 10px 0 46px;box-sizing:border-box;background:rgba(239,237,231,.45)"><span style="width:14px;height:14px;border-radius:50%;border:1.5px solid #9AA0A8;flex:none;box-sizing:border-box"></span><span style="font-size:12.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1">{tn}</span>{"" if (td or tl) else f"<span style=\"font-size:11px;font-weight:700;color:{MUT};border:1px dashed #C9C6BE;border-radius:6px;padding:0 5px\">без дати</span>"}</div>'
                    ends=[]
                    if tl:
                        lx1,lx2=X(tl[0]),X(tl[1]);ends.append(lx2)
                        body+=f'<div style="position:absolute;left:{lx1}px;top:{y+TR/2-4}px;width:{lx2-lx1}px;height:8px;border-radius:4px;background:{bg};border:1px solid {c};box-sizing:border-box"></div>'
                    if td:
                        dx=X(td);col=RED if late else c;ends.append(dx+6)
                        body+=f'<div style="position:absolute;left:{dx-6}px;top:{y+TR/2-6}px;width:12px;height:12px;border-radius:50%;background:{CARD};border:2.5px solid {col};box-sizing:border-box;z-index:2"></div>'
                    if ends:
                        when=ds(td) if td else f'{ds(tl[0])} – {ds(tl[1])}'
                        body+=f'<span style="position:absolute;left:{max(ends)+6}px;top:{y+TR/2-9}px;font-size:12px;font-weight:600;color:{INK};white-space:nowrap">{tn} <span style="color:{MUT};font-weight:700">· {when}</span></span>'
                    y+=TR
                labels+=f'<div style="height:{TR}px;display:flex;align-items:center;gap:8px;padding:0 10px 0 46px;box-sizing:border-box;font-size:12.5px;font-weight:700;color:{MUT};background:rgba(239,237,231,.45)"><span style="color:{TEAL};display:flex">{svg(IC["plus"],13)}</span>Задача<span style="margin-left:auto;font-weight:600">✓ 4 виконані</span></div>'
                y+=TR
        if state=='add' and key=='de':
            labels+=f'<div style="height:{RH}px;display:flex;align-items:center;gap:8px;padding:0 10px 0 30px;box-sizing:border-box;color:{TEAL};font-size:13.5px;font-weight:700">{svg(IC["plus"],14)}<span style="border-bottom:2px solid {TEAL};flex:1;padding:2px 0;color:{INK}">Розмовний клуб щотижня<span style="display:inline-block;width:1.5px;height:15px;background:{INK};vertical-align:-2px;margin-left:1px"></span></span></div>'
            x1,x2=X('2027-03-01'),X('2027-04-01')
            body+=f'<div style="position:absolute;left:{x1}px;top:{y+10}px;width:{x2-x1}px;height:20px;border-radius:7px;background:{bg};border:1.5px dashed {c};box-sizing:border-box"></div><div style="position:absolute;left:{x1}px;top:{y+36}px;background:{CARD};border:1px solid {LINE};box-shadow:0 8px 24px rgba(28,31,36,.14);border-radius:10px;padding:8px 10px;font-size:12.5px;font-weight:600;color:{MUT};white-space:nowrap;z-index:3">Ціль у «Німецька до A2» · період <b style="color:{INK}">1 бер — 31 бер</b> · Enter — додати, Esc — скасувати</div>'
            y+=RH
        if prog and state!='add':
            labels+=f'<div style="height:30px;display:flex;align-items:center;gap:6px;padding:0 10px 0 30px;color:{MUT};font-size:12.5px;font-weight:700">{svg(IC["plus"],13)}Ціль</div>'
            if state=='hover' and key=='fin':
                hx=X('2027-03-01');hw=X('2027-04-01')-hx
                body+=f'<div style="position:absolute;left:{hx}px;top:{y+3}px;width:{hw}px;height:24px;border-radius:7px;border:1.5px dashed {c};display:flex;align-items:center;justify-content:center;color:{c};font-size:12px;font-weight:800;box-sizing:border-box">+ ціль</div>'
            y+=30
        labels+=f'<div style="height:8px"></div>';y+=8
    H=y
    rows=f'''<div style="display:flex;background:{CARD};border:1px solid {LINE};border-radius:16px;overflow:hidden;flex:1;min-height:0">
<div style="width:{LW}px;flex:none;border-right:1px solid {LINE};display:flex;flex-direction:column"><div style="height:44px;border-bottom:1px solid {LINE};display:flex;align-items:center;padding:0 14px;font-size:12px;font-weight:800;color:{MUT};letter-spacing:.04em;flex:none">ПРОГРАМИ Й ЦІЛІ</div><div style="padding-top:8px">{labels}</div></div>
<div style="flex:1;min-width:0;position:relative;display:flex;flex-direction:column"><div style="padding-top:14px">{colhead(mode,cols,X)}</div><div style="position:relative;flex:1;margin-top:-14px;padding-top:8px"><div style="position:absolute;inset:0">{grid(mode,H,cols,X)}</div><div style="position:relative;height:{H}px">{body}</div></div></div></div>'''
    return rows
def tray(state):
    chips=''
    for i,(k,n,pn) in enumerate(UNS):
        c,bg=P[k]
        drag=state=='tray' and i==0
        chips+=f'<div style="display:flex;align-items:center;gap:8px;background:{CARD};border:1px solid {LINE};border-left:4px solid {c};border-radius:10px;padding:7px 10px;{"opacity:.4" if drag else ""}"><span style="color:{MUT};display:flex">{svg(IC["grip"],14)}</span><span style="font-size:13px;font-weight:700">{n}</span></div>'
    chips+=f'<div style="display:flex;align-items:center;gap:8px;background:{CARD};border:1px solid {LINE};border-left:4px solid {P["en"][0]};border-radius:10px;padding:7px 10px"><span style="color:{MUT};display:flex">{svg(IC["grip"],14)}</span><span style="font-size:13px;font-weight:800">Енергія і сон</span><span style="font-size:12px;color:{MUT}">· програма</span></div>'
    return f'<div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;background:#EFEDE7;border-radius:14px;padding:10px 12px"><span style="font-size:13px;font-weight:800;color:{MUT}">Без дат · 3</span>{chips}<span style="font-size:12px;color:{MUT};margin-left:auto;display:flex;align-items:center;gap:12px"><span style="display:flex;align-items:center;gap:6px"><span style="width:22px;height:10px;border-radius:4px;background:#DCE7F5;border:1.5px solid #3E6FB0"></span>період</span><span style="display:flex;align-items:center;gap:6px"><span style="width:10px;height:10px;transform:rotate(45deg);border-radius:2px;background:#3E6FB0"></span>термін</span></span></div>'
def page(name,title,mode,state):
    a,b,cols,X=mk_scale(mode)
    extra=''
    if state=='tray':
        x0=220+32+LW+1;gx=X('2027-02-01');gx2=X('2027-03-01')
        extra=f'''<div style="position:absolute;left:{x0+gx}px;top:536px;width:{gx2-gx}px;height:20px;border-radius:7px;border:1.5px dashed {P['en'][0]};background:{P['en'][1]};box-sizing:border-box"></div>
<div style="position:absolute;left:{x0+gx+20}px;top:560px;display:flex;align-items:center;gap:8px;background:{CARD};border:1px solid {LINE};border-left:4px solid {P['en'][0]};border-radius:10px;padding:7px 10px;box-shadow:0 12px 28px rgba(28,31,36,.25);transform:rotate(1.5deg)"><span style="font-size:13px;font-weight:700">Гуляти 30 хвилин щодня</span></div>
<div style="position:absolute;left:{x0+gx2+8}px;top:536px;background:{INK};color:#fff;font-size:12px;font-weight:700;border-radius:7px;padding:4px 8px;white-space:nowrap">період 1 лют — 28 лют</div>'''
    if state=='form':extra=form()
    html=f'''<!doctype html><html lang="uk"><head><meta charset="utf-8"><title>{title}</title><script src="./support.js"></script></head><body><x-dc><helmet><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&amp;display=swap" rel="stylesheet"><style>body{{margin:0}}button{{font:inherit;cursor:pointer}}</style></helmet>
<div style="width:1280px;height:800px;display:flex;background:{BG};color:{INK};font-family:Manrope,system-ui,sans-serif;overflow:hidden;position:relative">{aside()}
<main style="flex:1;min-width:0;padding:28px 32px;display:flex;flex-direction:column;gap:14px">{header(mode)}{board(mode,state)}{tray(state)}</main>{extra}</div></x-dc></body></html>'''
    open(f'{OUT}/{name}.dc.html','w').write(html)
def fld(lab,val,w='100%',ph=False):
    return f'<label style="display:flex;flex-direction:column;gap:6px;width:{w};font-size:13px;font-weight:700;color:{MUT}">{lab}<span style="height:44px;border:1px solid {LINE};border-radius:10px;background:{CARD};display:flex;align-items:center;padding:0 12px;font-size:15px;font-weight:600;color:{MUT if ph else INK}">{val}</span></label>'
def chip(t,on=False):return f'<button style="border:0;border-radius:9px;padding:7px 12px;font-size:13px;font-weight:700;background:{TEALBG if on else "#EFEDE7"};color:{TEAL if on else INK}">{t}</button>'
def form():
    return f'''<div style="position:absolute;inset:0;background:rgba(28,31,36,.38);z-index:10"></div>
<div style="position:absolute;z-index:11;left:390px;top:40px;width:560px;background:{BG};border-radius:20px;box-shadow:0 24px 60px rgba(28,31,36,.3);padding:26px 28px;box-sizing:border-box;display:flex;flex-direction:column;gap:16px">
<div style="display:flex;justify-content:space-between;align-items:center"><h2 style="margin:0;font-size:24px;font-weight:800">Ціль</h2><span style="font-size:22px;color:{INK}">×</span></div>
{fld('Назва','Розуміти телефонні розмови')}
{fld('Програма','Німецька до A2')}
<div style="display:flex;flex-direction:column;gap:8px"><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:13px;font-weight:700;color:{MUT}">Період планування</span><span style="font-size:12px;color:{MUT}">коли працюєш над ціллю · смуга на карті</span></div>
<div style="display:flex;align-items:flex-end;gap:10px">{fld('З','01.12.2026','100%')}<span style="padding-bottom:12px;color:{MUT};font-weight:700">—</span>{fld('По','12.02.2027','100%')}<button aria-label="Прибрати період" style="width:44px;height:44px;flex:none;border:0;background:transparent;font-size:20px;color:{INK}">×</button></div>
<div style="display:flex;gap:6px;flex-wrap:wrap">{chip('Цей місяць')}{chip('Наступний місяць')}{chip('Цей квартал')}{chip('Наступний квартал')}</div></div>
<div style="display:flex;flex-direction:column;gap:8px"><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:13px;font-weight:700;color:{MUT}">Термін (дата завершення)</span><span style="font-size:12px;color:{MUT}">дедлайн · ромб на карті</span></div>
<div style="display:flex;align-items:center;gap:10px">{fld('','28.02.2027','100%')}<button aria-label="Прибрати термін" style="width:44px;height:44px;flex:none;border:0;background:transparent;font-size:20px;color:{INK}">×</button></div></div>
<p style="margin:0;font-size:12.5px;color:{MUT};background:#EFEDE7;border-radius:10px;padding:9px 12px">Період і термін незалежні: можна мати одне з них, обидва або жодного. Якщо період закінчується пізніше за термін, ромб на карті стає червоним.</p>
<button style="height:48px;border:0;border-radius:12px;background:{TEAL};color:#fff;font-size:15px;font-weight:800">Зберегти</button></div>'''
B=[('Months','Місяці на рік','m',''),('Weeks','Тижні на квартал','w',''),('Drag','Тягну програму','m','drag'),('Resize','Тягну край цілі','m','resize'),('Add','Додаю ціль із карти','m','add'),('Tray','Без дат → на шкалу','m','tray'),('Form','Форма цілі: період і термін','m','form'),('Expand','Ціль розгорнута: задачі','w','expand')]
boards={};order=[]
for i,(n,t,m,s) in enumerate(B):
    page(n,t,m,s);boards[n+'.dc.html']={'x':(i%2)*1360,'y':(i//2)*920,'w':1280,'h':800,'title':t};order.append(n+'.dc.html')
notes={'rules':{'x':2720,'y':0,'w':440,'fill':'teal','text':'Що на Дорожній карті\n\n• Тільки на комп’ютері: пункт «Дорожня карта» в бічному меню. На телефоні його немає.\n• Рядки згруповано за програмами; програму можна згорнути.\n• Програма з датами — суцільна смуга. Програма без дат — позначка «без дат», вона сама лежить у «Без дат» знизу.\n• Ціль має два незалежні поля: «Період планування» (з — по) і «Термін» (дата завершення).\n• Період → смуга. Термін → ромб у тому ж рядку. Лише термін → ромб із назвою (віха). Нема нічого → ціль у «Без дат».\n• Період закінчується пізніше за термін → ромб червоний, «після терміну».\n• Виконана ціль — порожній ромб і закреслена назва.\n• Червона лінія — сьогодні.'},
'act':{'x':2720,'y':520,'w':440,'fill':'blue','text':'Дії\n\n• Тягнеш смугу програми → зсуваються її дати. Тягнеш смугу цілі → зсувається лише період, термін не змінюється.\n• Тягнеш край смуги → змінюється початок або кінець періоду. Тягнеш ромб → новий термін.\n• Підказка показує нові дати. Крок: день у тижнях, тиждень у місяцях.\n• Наводиш на порожнє місце в рядку «+ Ціль» → «+ ціль» на місяць (або тиждень). Клік → поле назви прямо в списку, Enter — додати й одразу наступна.\n• «+ Програма» вгорі — нова програма.\n• Клік по назві чи смузі → звичайна повна форма.\n• Після кожного перетягування — «Скасувати» на 5 секунд.\n• Ціль можна розгорнути стрілкою ›: під нею з’являються її задачі. Число праворуч — скільки задач у цілі.\n• Задача з датою → кружечок на її день (прострочена — червоний). Задача на тиждень або період → тонка смужка. Без дати → позначка «без дати» в назві.\n• Кружечок можна перетягнути на інший день; клік по задачі → її форма; «+ Задача» → нова задача в цій цілі. Виконані сховано в рядку «✓ 4 виконані».\n• Задачі найкраще видно в масштабі «Тижні · квартал».'},
'q':{'x':2720,'y':1180,'w':440,'fill':'yellow','text':'Питання до тебе\n\n1. План на місяць і рік: зараз ціль кладеш на місяць окремим полем «план». Пропоную об’єднати: перетягнув ціль на місяць → її період = цей місяць. Одне поле замість двох.\n2. Чи показувати на смузі цілі прогрес (частку виконаних задач)?\n3. Чи доповнити карту рядком колеса балансу або програмами інших людей у спільному просторі — чи тримати її простою?'}}
cv={'v':3,'title':'Цілі — Дорожня карта (комп’ютер)','launch':{'view':'canvas'},'pages':[],'boards':boards,'order':order,'notes':notes,'designSystems':[]}
json.dump(cv,open(f'{OUT}/canvas.json','w'),ensure_ascii=False,indent=1)
print('ok')
