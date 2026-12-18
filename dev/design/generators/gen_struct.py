import json,datetime,sys
C=dict(bg='#F6F5F1',card='#FFFFFF',ink='#1C1F24',mut='#5E6470',line='#E6E4DE',t='#1F6F66',tl='#E4F0EE',td='#164F49',am='#C8791F',soft='#EFEDE7',on='#FFFFFF')
def svg(d,s=20,w=2,col='currentColor',extra=''):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex: none">{d}{extra}</svg>'
DOWN='<path d="M6 9l6 6 6-6"></path>';RIGHT='<path d="M9 6l6 6-6 6"></path>';PLUS='<path d="M12 5v14M5 12h14"></path>'
MORE='<circle cx="5" cy="12" r="1.3"></circle><circle cx="12" cy="12" r="1.3"></circle><circle cx="19" cy="12" r="1.3"></circle>'
GRIP='<circle cx="9" cy="6" r="1.2"></circle><circle cx="15" cy="6" r="1.2"></circle><circle cx="9" cy="12" r="1.2"></circle><circle cx="15" cy="12" r="1.2"></circle><circle cx="9" cy="18" r="1.2"></circle><circle cx="15" cy="18" r="1.2"></circle>'
TARGET='<circle cx="12" cy="12" r="8"></circle><circle cx="12" cy="12" r="3"></circle>'
LAYERS='<path d="M12 3l9 4.5-9 4.5-9-4.5z"></path><path d="M3 12l9 4.5 9-4.5"></path><path d="M3 16.5l9 4.5 9-4.5"></path>'
INBOX='<path d="M4 13h4l2 3h4l2-3h4"></path><path d="M6 5h12l2 8v6H4v-6z"></path>'
CHECK='<path d="M5 12l5 5 9-10"></path>'
SEARCH='<circle cx="11" cy="11" r="6"></circle><path d="M20 20l-4-4"></path>'
SUN='<circle cx="12" cy="12" r="4"></circle><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"></path>'
CAL='<rect x="3.5" y="5" width="17" height="15" rx="2.5"></rect><path d="M3.5 10h17M8 3v4M16 3v4"></path>'
LIST='<path d="M9 6h11M9 12h11M9 18h11M4 6l1 1 2-2M4 12l1 1 2-2M4 18l1 1 2-2"></path>'
def head(title):
    return f'''<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
button{{font:inherit}}
</style>
</helmet>
'''
def tail(w,h):
    return f'''</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
def ib(icon,label,col=None,s=20):
    return f'<button type="button" aria-label="{label}" style="width: 40px; height: 40px; border: 0; border-radius: 10px; background: transparent; color: {col or C["mut"]}; display: flex; align-items: center; justify-content: center; flex: none; padding: 0">{svg(icon,s)}</button>'
def prow(name,count,open_=False,hl=False,new=False):
    bg=f'background: {C["tl"]}; ' if hl else ''
    return f'<div style="{bg}display: flex; align-items: center; gap: 6px; min-height: 52px; padding: 0 4px 0 8px">{ib(DOWN if open_ else RIGHT,"Згорнути" if open_ else "Розгорнути",C["ink"])}<span style="color: {C["t"]}; display: flex">{svg(LAYERS,18)}</span><div style="flex: 1; min-width: 0; padding-left: 4px"><div style="font-size: 16px; font-weight: 800; line-height: 1.25">{name}{" <span style=\"font-size: 11px; font-weight: 800; color: "+C["td"]+"; background: "+C["tl"]+"; border-radius: 6px; padding: 2px 6px; vertical-align: 2px\">нова</span>" if new else ""}</div><div style="font-size: 12px; font-weight: 600; color: {C["mut"]}">{count}</div></div>{ib(MORE,"Дії з програмою")}</div>'
def grow(name,count,open_=False,ind=28,grip=True):
    return f'<div style="display: flex; align-items: center; gap: 6px; min-height: 46px; padding: 0 4px 0 {ind}px; border-top: 1px solid {C["line"]}">{ib(DOWN if open_ else RIGHT,"Згорнути" if open_ else "Розгорнути",C["mut"],18)}<span style="color: {C["mut"]}; display: flex">{svg(TARGET,16)}</span><div style="flex: 1; min-width: 0; padding-left: 4px"><div style="font-size: 15px; font-weight: 700; line-height: 1.3">{name}</div><div style="font-size: 12px; font-weight: 600; color: {C["mut"]}">{count}</div></div>{ib(GRIP,"Перетягнути ціль") if grip else ""}</div>'
def trow(name,ind=74):
    return f'<div style="display: flex; align-items: center; gap: 10px; min-height: 42px; padding: 0 4px 0 {ind}px"><span style="width: 18px; height: 18px; border-radius: 50%; border: 2px solid #A9AEB6; box-sizing: border-box; flex: none"></span><div style="flex: 1; min-width: 0; font-size: 14px; font-weight: 600">{name}</div>{ib(GRIP,"Перетягнути задачу")}</div>'
def addrow(label,ind):
    return f'<button type="button" style="display: flex; align-items: center; gap: 8px; width: 100%; min-height: 44px; padding: 0 12px 0 {ind}px; border: 0; background: transparent; color: {C["t"]}; font-size: 14px; font-weight: 800; text-align: left">{svg(PLUS,18)}{label}</button>'
def card(inner,extra=''):
    return f'<section style="background: {C["card"]}; border-radius: 18px; box-shadow: 0 1px 2px rgba(28,31,36,.06); overflow: hidden; {extra}">{inner}</section>'
def bucket(icon,name,count):
    return card(f'<div style="display: flex; align-items: center; gap: 6px; min-height: 52px; padding: 0 4px 0 8px">{ib(RIGHT,"Розгорнути",C["ink"])}<span style="color: {C["mut"]}; display: flex">{svg(icon,18)}</span><div style="flex: 1; padding-left: 4px"><div style="font-size: 15px; font-weight: 800">{name}</div><div style="font-size: 12px; font-weight: 600; color: {C["mut"]}">{count}</div></div></div>',f'background: {C["soft"]}; box-shadow: none')
def seg(active):
    b=lambda l,on:f'<button type="button" aria-pressed="{"true" if on else "false"}" style="min-height: 40px; border: 0; border-radius: 9px; font-size: 13px; font-weight: 800; {"background: "+C["card"]+"; color: "+C["ink"]+"; box-shadow: 0 1px 2px rgba(28,31,36,.08)" if on else "background: transparent; color: "+C["mut"]}">{l}</button>'
    return f'<div role="group" aria-label="Вигляд" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 4px; background: {C["soft"]}; border-radius: 12px; padding: 4px">{b("Картки",active=="c")}{b("Структура",active=="s")}</div>'
def nav(active='Програми'):
    items=[(SUN,'Сьогодні'),(CAL,'План'),(LIST,'Задачі'),(TARGET,'Цілі'),(LAYERS,'Програми')]
    return f'<nav style="position: absolute; left: 0; right: 0; bottom: 0; height: 72px; background: {C["card"]}; border-top: 1px solid {C["line"]}; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr))">'+''.join(f'<a href="#" style="display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 3px; text-decoration: none; font-size: 11px; font-weight: 700; color: {C["t"] if l==active else C["mut"]}">{svg(i,22)}{l}</a>' for i,l in items)+'</nav>'
def phone(title,body,overlay='',navon=True):
    return head(title)+f'''<div style="width: 390px; height: 844px; position: relative; overflow: hidden; background: {C["bg"]}; color: {C["ink"]}; font-family: Manrope, system-ui, sans-serif">
<div style="padding: 20px 16px {100 if navon else 20}px; display: flex; flex-direction: column; gap: 10px">
{body}
</div>
{nav() if navon else ''}
{overlay}
</div>
'''+tail(390,844)
def header(sub):
    return f'<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 12px"><div>{('<p style="margin: 0; font-size: 13px; font-weight: 600; color: '+C["mut"]+'">'+sub+'</p>') if sub else ''}<h1 style="margin: 0; font-size: 28px; font-weight: 800; line-height: 1.15">Програми</h1></div><button type="button" style="min-height: 40px; border: 0; border-radius: 12px; background: {C["t"]}; color: {C["on"]}; font-size: 14px; font-weight: 800; padding: 0 14px; display: flex; align-items: center; gap: 6px">{svg(PLUS,18)}Програма</button></div>'

def dhint(what,where):
    return f'<div style="display: flex; align-items: center; gap: 10px; padding: 12px 14px; border-radius: 14px; background: {C["ink"]}; color: #fff"><span style="display: flex">{svg(GRIP,20)}</span><div style="flex: 1; min-width: 0"><div style="font-size: 12px; font-weight: 700; opacity: .75">Перетягуєш {what}</div><div style="font-size: 15px; font-weight: 800">Обери {where}</div><div style="font-size: 12px; font-weight: 600; opacity: .75; margin-top: 2px">Відпусти поза списком — скасувати</div></div></div>'
def tgt(icon,name,sub='',state=''):
    st={'hover':f'background: {C["tl"]}; box-shadow: inset 0 0 0 2px {C["t"]};','cur':f'background: {C["soft"]}; opacity: .55;','':f'background: {C["card"]}; box-shadow: inset 0 0 0 1px {C["line"]};'}[state]
    right={'hover':f'<span style="font-size: 12px; font-weight: 800; color: {C["td"]}">Відпусти тут</span>','cur':f'<span style="font-size: 12px; font-weight: 700; color: {C["mut"]}">зараз тут</span>','':''}[state]
    return f'<div style="display: flex; align-items: center; gap: 10px; min-height: 42px; padding: 4px 12px; border-radius: 12px; {st}"><span style="color: {C["t"] if state=="hover" else C["mut"]}; display: flex">{svg(icon,18)}</span><div style="flex: 1; min-width: 0"><div style="font-size: 15px; font-weight: 700; line-height: 1.3">{name}</div>{("<div style=\"font-size: 12px; font-weight: 600; color: "+C["mut"]+"\">"+sub+"</div>") if sub else ""}</div>{right}</div>'
def glabel(t):
    return f'<div style="font-size: 11px; font-weight: 800; letter-spacing: .06em; text-transform: uppercase; color: {C["mut"]}; padding: 6px 4px 0">{t}</div>'

which=sys.argv[1]
if which=='main':
    body=header('')+seg('s')+card(
        prow('Енергія і сон','3 цілі · 6 задач',True)+
        grow('Гуляти 30 хвилин щодня','1 задача')+
        grow('Лягати спати до 23:00','3 задачі',True)+
        trow('Телефон на зарядку о 22:15')+trow('Почитати 15 хвилин')+trow('Купити щільні штори')+addrow('Задача',74)+
        grow('Ранкова зарядка 10 хвилин','1 задача')+
        f'<div style="border-top: 1px solid {C["line"]}">'+addrow('Ціль',36)+'</div>')+\
        card(prow('Фінансова безпека 2027','2 цілі · 6 задач'))+card(prow('Німецька до A2','2 цілі · 2 задачі'))+\
        bucket(TARGET,'Цілі без програми','3 цілі')+bucket(INBOX,'Вхідні','4 задачі без цілі')
    open('/home/claude/design2/project/Main.dc.html','w').write(phone('Структура — телефон',body))
if which=='drag':
    ghost=f'<div style="position: absolute; left: 40px; top: 138px; width: 318px; transform: rotate(-2deg); background: {C["card"]}; border-radius: 14px; box-shadow: 0 14px 34px rgba(28,31,36,.22), 0 0 0 2px {C["t"]}; display: flex; align-items: center; gap: 10px; min-height: 48px; padding: 0 14px; z-index: 5"><span style="color: {C["mut"]}; display: flex">{svg(TARGET,18)}</span><span style="font-size: 15px; font-weight: 800">Підготувати кімнату доньки до зими</span></div>'
    body=dhint('ціль «Підготувати кімнату доньки до зими»','програму')+\
        '<div style="display: flex; flex-direction: column; gap: 8px; margin-top: 6px">'+\
        tgt(LAYERS,'Дім і сімʼя','Нова · порожня','hover')+tgt(LAYERS,'Енергія і сон','3 цілі')+tgt(LAYERS,'Фінансова безпека 2027','2 цілі')+tgt(LAYERS,'Німецька до A2','2 цілі')+\
        f'<div style="height: 1px; background: {C["line"]}; margin: 4px 0"></div>'+tgt(TARGET,'Без програми','зараз тут','cur')+'</div>'+\
        f'<p style="margin: 8px 4px 0; font-size: 13px; font-weight: 600; color: {C["mut"]}; line-height: 1.45">Цілі й задачі сховані, поки триває перетягування. Після відпускання дерево повертається, а нова програма розгортається з перенесеною ціллю.</p>'
    open('/home/claude/design2/project/Drag.dc.html','w').write(phone('Структура — перетягування цілі',body,ghost,False))
if which=='dragtask':
    ghost=f'<div style="position: absolute; left: 40px; top: 700px; width: 300px; transform: rotate(-2deg); background: {C["card"]}; border-radius: 12px; box-shadow: 0 14px 34px rgba(28,31,36,.22), 0 0 0 2px {C["t"]}; display: flex; align-items: center; gap: 10px; min-height: 44px; padding: 0 12px; z-index: 5"><span style="width: 18px; height: 18px; border-radius: 50%; border: 2px solid #A9AEB6; box-sizing: border-box"></span><span style="font-size: 15px; font-weight: 800">Купити теплий килимок</span></div>'
    g=lambda n,st='':tgt(TARGET,n,'',st)
    body=dhint('задачу «Купити теплий килимок»','ціль')+\
        '<div style="display: flex; flex-direction: column; gap: 5px">'+tgt(INBOX,'Вхідні (без цілі)')+\
        glabel('Дім і сімʼя')+g('Підготувати кімнату доньки до зими','cur')+\
        glabel('Енергія і сон')+g('Гуляти 30 хвилин щодня')+g('Лягати спати до 23:00')+g('Ранкова зарядка 10 хвилин')+\
        glabel('Фінансова безпека 2027')+g('Подовжити виплати до червня 2027')+g('Оплата садочка на пів року')+\
        glabel('Німецька до A2')+g('Розуміти телефонні розмови')+g('Скласти іспит A2')+\
        glabel('Без програми')+g('Подарунки на Миколая')+g('Зимовий гардероб','hover')+'</div>'
    open('/home/claude/design2/project/DragTask.dc.html','w').write(phone('Структура — перетягування задачі',body,ghost,False))
if which=='move':
    under=header('3 програми · 8 цілей')+seg('s')+card(prow('Дім і сімʼя','1 ціль · 2 задачі',True)+grow('Підготувати кімнату доньки до зими','2 задачі',True)+trow('Заклеїти щілину у вікні')+trow('Купити теплий килимок'))
    def opt(name,ind,sel=False,kind='g'):
        ico={'g':TARGET,'p':LAYERS,'i':INBOX}[kind]
        return f'<button type="button" aria-pressed="{"true" if sel else "false"}" style="display: flex; align-items: center; gap: 10px; width: 100%; min-height: 44px; padding: 0 12px 0 {ind}px; border: 0; border-radius: 10px; background: {C["tl"] if sel else "transparent"}; color: {C["ink"]}; font-size: {15 if kind!="g" else 14}px; font-weight: {800 if kind!="g" else 600}; text-align: left"><span style="color: {C["t"] if kind=="p" else C["mut"]}; display: flex">{svg(ico,16)}</span><span style="flex: 1">{name}</span>{"<span style=\"color: "+C["t"]+"; display: flex\">"+svg(CHECK,20,2.6)+"</span>" if sel else ""}</button>'
    sheet=f'''<div style="position: absolute; inset: 0; background: rgba(28,31,36,.38)"></div>
<div style="position: absolute; left: 0; right: 0; bottom: 0; background: {C["bg"]}; border-radius: 24px 24px 0 0; padding: 10px 16px 20px; display: flex; flex-direction: column; gap: 10px">
<div style="width: 40px; height: 5px; border-radius: 3px; background: #CFCCC4; align-self: center"></div>
<div style="display: flex; align-items: flex-start; justify-content: space-between; gap: 8px"><div><div style="font-size: 20px; font-weight: 800">Перемістити задачу</div><div style="font-size: 13px; font-weight: 600; color: {C["mut"]}">«Купити теплий килимок»</div></div>{ib('<path d="M6 6l12 12M18 6L6 18"></path>',"Закрити",C["ink"])}</div>
<label style="display: flex; align-items: center; gap: 8px; min-height: 44px; padding: 0 12px; border: 1px solid {C["line"]}; border-radius: 12px; background: {C["card"]}; color: {C["mut"]}">{svg(SEARCH,18)}<input placeholder="Знайти ціль або програму" aria-label="Знайти ціль або програму" style="flex: 1; border: 0; outline: 0; background: transparent; font: inherit; font-size: 15px; color: {C["ink"]}"></label>
<div style="background: {C["card"]}; border-radius: 14px; padding: 6px">
{opt("Вхідні (без цілі)",12,False,"i")}
{opt("Дім і сімʼя",12,False,"p")}{opt("Підготувати кімнату доньки до зими",38,False)}{opt("Зимовий гардероб",38,True)}
{opt("Енергія і сон",12,False,"p")}{opt("Лягати спати до 23:00",38,False)}
{opt("Фінансова безпека 2027",12,False,"p")}{opt("Оплата садочка на пів року",38,False)}
</div>
<button type="button" style="min-height: 48px; border: 0; border-radius: 12px; background: {C["t"]}; color: {C["on"]}; font-size: 15px; font-weight: 800">Перемістити в «Зимовий гардероб»</button>
</div>'''
    open('/home/claude/design2/project/Move.dc.html','w').write(phone('Структура — перемістити в',under,sheet))
if which=='desk':
    side=f'''<aside style="width: 220px; flex: none; background: {C["card"]}; border-right: 1px solid {C["line"]}; padding: 24px 14px; box-sizing: border-box; display: flex; flex-direction: column; gap: 4px">
<div style="display: flex; align-items: center; gap: 10px; font-size: 20px; font-weight: 800; padding: 0 10px 18px"><span style="width: 32px; height: 32px; border-radius: 10px; background: {C["tl"]}; color: {C["t"]}; display: flex; align-items: center; justify-content: center">{svg(TARGET,18)}</span>Цілі</div>
'''+''.join(f'<a href="#" style="display: flex; align-items: center; gap: 12px; min-height: 44px; padding: 0 12px; border-radius: 10px; text-decoration: none; font-size: 15px; font-weight: 700; color: {C["t"] if l=="Програми" else C["ink"]}; background: {C["tl"] if l=="Програми" else "transparent"}">{svg(i,20)}{l}</a>' for i,l in [(SUN,'Сьогодні'),(CAL,'План'),(LIST,'Задачі'),(TARGET,'Цілі'),(LAYERS,'Програми')])+'</aside>'
    def col(title,count,rows,add):
        return f'<section style="flex: 1; min-width: 0; background: {C["card"]}; border-radius: 18px; box-shadow: 0 1px 2px rgba(28,31,36,.06); display: flex; flex-direction: column; overflow: hidden"><div style="display: flex; align-items: center; justify-content: space-between; padding: 16px 16px 10px"><div style="font-size: 12px; font-weight: 800; letter-spacing: .06em; text-transform: uppercase; color: {C["mut"]}">{title} · {count}</div></div><div style="display: flex; flex-direction: column; gap: 2px; padding: 0 8px">{rows}</div><div style="padding: 6px 8px 10px">{add}</div></section>'
    def item(icon,name,sub,state=''):
        st={'sel':f'background: {C["tl"]};','drop':f'background: {C["tl"]}; box-shadow: inset 0 0 0 2px {C["t"]};','':''}[state]
        return f'<button type="button" style="display: flex; align-items: center; gap: 10px; width: 100%; min-height: 54px; padding: 6px 10px; border: 0; border-radius: 12px; {st} background-color: {"" if state else "transparent"}; color: {C["ink"]}; text-align: left"><span style="color: {C["t"] if state else C["mut"]}; display: flex">{svg(icon,18)}</span><span style="flex: 1; min-width: 0"><span style="display: block; font-size: 15px; font-weight: 700">{name}</span><span style="display: block; font-size: 12px; font-weight: 600; color: {C["mut"]}">{sub}</span></span>{"<span style=\"font-size: 12px; font-weight: 800; color: "+C["td"]+"\">Відпусти тут</span>" if state=="drop" else ""}<span style="color: {C["mut"]}; display: flex">{svg(RIGHT if state!="drop" else GRIP,18)}</span></button>'
    def tk(name,dim=False):
        return f'<div style="display: flex; align-items: center; gap: 10px; min-height: 46px; padding: 0 10px; border-radius: 12px; {"opacity: .35; border: 1px dashed #C9C6BE;" if dim else ""}"><span style="width: 18px; height: 18px; border-radius: 50%; border: 2px solid #A9AEB6; box-sizing: border-box; flex: none"></span><span style="flex: 1; font-size: 15px; font-weight: 600">{name}</span><span style="color: {C["mut"]}; display: flex">{svg(GRIP,18)}</span></div>'
    progs=item(LAYERS,'Енергія і сон','3 цілі · 6 задач','sel')+item(LAYERS,'Фінансова безпека 2027','2 цілі · 6 задач')+item(LAYERS,'Німецька до A2','2 цілі · 2 задачі')+f'<div style="height: 1px; background: {C["line"]}; margin: 8px 6px"></div>'+item(TARGET,'Цілі без програми','3 цілі')+item(INBOX,'Вхідні','4 задачі без цілі')
    goals=item(TARGET,'Гуляти 30 хвилин щодня','1 задача','drop')+item(TARGET,'Лягати спати до 23:00','3 задачі','sel')+item(TARGET,'Ранкова зарядка 10 хвилин','1 задача')
    tasks=f'<label style="display: flex; align-items: center; gap: 8px; min-height: 44px; padding: 0 12px; margin: 0 2px 6px; border: 1px solid {C["line"]}; border-radius: 12px; color: {C["t"]}">{svg(PLUS,18)}<input placeholder="Нова задача в «Лягати спати до 23:00»" aria-label="Нова задача" style="flex: 1; border: 0; outline: 0; background: transparent; font: inherit; font-size: 15px; color: {C["ink"]}"></label>'+tk('Телефон на зарядку о 22:15')+tk('Почитати 15 хвилин',True)+tk('Купити щільні штори')
    ghost=f'<div style="position: absolute; left: 640px; top: 172px; width: 300px; transform: rotate(-2deg); background: {C["card"]}; border-radius: 12px; box-shadow: 0 14px 34px rgba(28,31,36,.22), 0 0 0 2px {C["t"]}; display: flex; align-items: center; gap: 10px; min-height: 46px; padding: 0 12px"><span style="width: 18px; height: 18px; border-radius: 50%; border: 2px solid #A9AEB6; box-sizing: border-box"></span><span style="font-size: 15px; font-weight: 700">Почитати 15 хвилин</span></div>'
    toast=f'<div style="position: absolute; left: 50%; bottom: 28px; transform: translateX(-30%); display: flex; align-items: center; gap: 16px; padding: 12px 12px 12px 18px; border-radius: 14px; background: {C["ink"]}; color: #fff; font-size: 14px; font-weight: 700; box-shadow: 0 8px 24px rgba(28,31,36,.25)">Ціль «Зимовий гардероб» переміщено в «Дім і сімʼя»<button type="button" style="min-height: 36px; border: 0; border-radius: 10px; background: rgba(255,255,255,.14); color: #fff; font-size: 14px; font-weight: 800; padding: 0 12px">Скасувати</button></div>'
    addb=lambda l:f'<button type="button" style="display: flex; align-items: center; gap: 8px; width: 100%; min-height: 44px; padding: 0 12px; border: 0; border-radius: 12px; background: transparent; color: {C["t"]}; font-size: 14px; font-weight: 800">{svg(PLUS,18)}{l}</button>'
    html=head('Структура — комп’ютер')+f'''<div style="width: 1280px; height: 800px; position: relative; display: flex; background: {C["bg"]}; color: {C["ink"]}; font-family: Manrope, system-ui, sans-serif; overflow: hidden">
{side}
<main style="flex: 1; min-width: 0; padding: 32px 36px; display: flex; flex-direction: column; gap: 18px">
<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 16px"><div><p style="margin: 0; font-size: 13px; font-weight: 600; color: {C["mut"]}">3 програми · 8 цілей · 18 задач</p><h1 style="margin: 0; font-size: 32px; font-weight: 800">Програми</h1></div><div style="width: 280px">{seg('s')}</div></div>
<div style="flex: 1; min-height: 0; display: flex; gap: 16px; align-items: stretch">
{col('Програми','3',progs,addb('Програма'))}
{col('Цілі · Енергія і сон','3',goals,addb('Ціль'))}
{col('Задачі · Лягати спати до 23:00','3',tasks,'')}
</div>
</main>
{ghost}
{toast}
</div>
'''+tail(1280,800)
    open('/home/claude/design2/project/Desktop.dc.html','w').write(html)
if which=='edit':
    hl=f'<div style="box-shadow: inset 0 0 0 2px {C["t"]}; border-radius: 12px; margin: 0 6px">'+grow('Лягати спати до 23:00','3 задачі',False,22)+'</div>'
    under=header('')+seg('s')+card(prow('Енергія і сон','3 цілі · 6 задач',True)+grow('Гуляти 30 хвилин щодня','1 задача')+hl+grow('Ранкова зарядка 10 хвилин','1 задача'))
    def fld(label,inner):
        return f'<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 700; color: {C["mut"]}">{label}{inner}</label>'
    inp=lambda v,ph='':f'<input value="{v}" placeholder="{ph}" style="min-height: 46px; box-sizing: border-box; border: 1px solid {C["line"]}; border-radius: 12px; background: {C["card"]}; padding: 0 14px; font: inherit; font-size: 16px; font-weight: 600; color: {C["ink"]}">'
    sel=lambda v:f'<div style="min-height: 46px; box-sizing: border-box; border: 1px solid {C["line"]}; border-radius: 12px; background: {C["card"]}; padding: 0 12px 0 14px; display: flex; align-items: center; justify-content: space-between; font-size: 16px; font-weight: 600; color: {C["ink"]}">{v}<span style="color: #8A909A; display: flex">{svg(DOWN,20,2.2)}</span></div>'
    sheet=f"""<div style="position: absolute; inset: 0; background: rgba(28,31,36,.38)"></div>
<div style="position: absolute; left: 0; right: 0; bottom: 0; background: {C["bg"]}; border-radius: 24px 24px 0 0; padding: 10px 16px 22px; display: flex; flex-direction: column; gap: 14px">
<div style="width: 40px; height: 5px; border-radius: 3px; background: #CFCCC4; align-self: center"></div>
<div style="display: flex; align-items: center; justify-content: space-between"><div style="font-size: 22px; font-weight: 800">Ціль</div>{ib('<path d="M6 6l12 12M18 6L6 18"></path>',"Закрити",C["ink"])}</div>
{fld("Назва*",inp("Лягати спати до 23:00"))}
{fld("Опис",f'<textarea style="min-height: 64px; box-sizing: border-box; border: 1px solid {C["line"]}; border-radius: 12px; background: {C["card"]}; padding: 10px 14px; font: inherit; font-size: 15px; font-weight: 500; color: {C["ink"]}; resize: none">Щоб вставати бадьорою й не засинати вдень.</textarea>')}
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">{fld("Дата завершення",inp("31 січ 2027"))}{fld("Програма",sel("Енергія і сон"))}</div>
<div style="display: flex; align-items: center; justify-content: space-between; padding: 12px 14px; border-radius: 12px; background: {C["card"]}"><div><div style="font-size: 15px; font-weight: 800">Задачі · 3</div><div style="font-size: 12px; font-weight: 600; color: {C["mut"]}">Телефон на зарядку · Почитати · Штори</div></div><span style="color: {C["mut"]}; display: flex">{svg(RIGHT,20)}</span></div>
<button type="button" style="min-height: 48px; border: 0; border-radius: 12px; background: {C["t"]}; color: {C["on"]}; font-size: 15px; font-weight: 800">Зберегти</button>
<button type="button" style="min-height: 40px; border: 0; background: transparent; color: #B3261E; font-size: 15px; font-weight: 800">Видалити ціль</button>
</div>"""
    open('/home/claude/design2/project/Edit.dc.html','w').write(phone('Структура — повна форма цілі',under,sheet))
if which=='canvas':
    c={"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"Цілі — Структура програм, цілей і задач","launch":{"view":"canvas"},"pages":[],
     "boards":{"Main.dc.html":{"x":0,"y":0,"w":390,"h":844,"title":"Телефон · Структура"},
               "Drag.dc.html":{"x":470,"y":0,"w":390,"h":844,"title":"Телефон · перетягування цілі"},
               "Move.dc.html":{"x":940,"y":0,"w":390,"h":844,"title":"Телефон · «Перемістити в…»"},
               "Desktop.dc.html":{"x":0,"y":964,"w":1280,"h":800,"title":"Комп’ютер · три колонки"}},
     "order":["Main.dc.html","Drag.dc.html","Move.dc.html","Desktop.dc.html"],
     "notes":{
      "flow":{"x":1410,"y":0,"w":400,"fill":"teal","text":"Як працює «Структура»\n\n• Перемикач «Картки / Структура» на екрані «Програми».\n• Дерево: програма → цілі → задачі; внизу «Цілі без програми» і «Вхідні».\n• Довге натискання на ⋮⋮ — перетягнути. Над згорнутою програмою вона розгортається через пів секунди.\n• «+ Програма» → Enter → курсор одразу в «+ Ціль» цієї програми → Enter → «+ Задача»."},
      "move":{"x":1410,"y":470,"w":400,"fill":"blue","text":"Без перетягування\n\nМеню ⋯ у кожному рядку: «Перемістити в…», «Перейменувати», «Видалити».\nПісля кожного переміщення — «Скасувати» внизу екрана на 5 секунд."},
      "q":{"x":1360,"y":964,"w":400,"fill":"orange","text":"Відкрите питання\n\nЧи може задача лежати прямо в програмі, без цілі?\nЗараз — ні: задача належить цілі або Вхідним. Сценарій «нова задача в існуючу програму» тоді = вибрати ціль у цій програмі."}},
     "designSystems":[]}
    json.dump(c,open('/home/claude/design2/project/canvas.json','w'),ensure_ascii=False,indent=1)
