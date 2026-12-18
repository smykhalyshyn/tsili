import sys,json,datetime
src=open('/home/claude/scripts/gen_struct.py').read();exec(src[:src.index("\nwhich=sys.argv[1]")])
MCOL=['#5A5CC4','#1A92B0','#2E9E6A','#6EA62F','#2F7D3A','#B39B07','#D98208','#E0602A','#B5651D','#9C3F1E','#7A5C45','#2F6FB8']
MFULL=['Січень','Лютий','Березень','Квітень','Травень','Червень','Липень','Серпень','Вересень','Жовтень','Листопад','Грудень']
ML=['С','Л','Б','К','Т','Ч','Л','С','В','Ж','Л','Г']
OUT='/home/claude/design3/project/'
def pseg(active):
    items=['День','Тижні','Місяці','Роки']
    b=lambda l:f'<button type="button" aria-pressed="{"true" if l==active else "false"}" style="min-height: 38px; border: 0; border-radius: 9px; font-size: 13px; font-weight: 800; {"background: "+C["card"]+"; color: "+C["ink"]+"; box-shadow: 0 1px 2px rgba(28,31,36,.08)" if l==active else "background: transparent; color: "+C["mut"]}">{l}</button>'
    return f'<div role="group" aria-label="Масштаб плану" style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 4px; background: {C["soft"]}; border-radius: 12px; padding: 4px">'+''.join(b(l) for l in items)+'</div>'
def phead(sub):
    return f'<div style="display: flex; align-items: flex-end; justify-content: space-between"><div><p style="margin: 0; font-size: 13px; font-weight: 600; color: {C["mut"]}">{sub}</p><h1 style="margin: 0; font-size: 28px; font-weight: 800; line-height: 1.15">План</h1></div><button type="button" style="min-height: 40px; border: 0; border-radius: 12px; background: {C["soft"]}; color: {C["ink"]}; font-size: 14px; font-weight: 800; padding: 0 14px">Сьогодні</button></div>'
def item(kind,name,meta,plan=False,compact=False):
    ic=TARGET if kind=='g' else LAYERS;col=C['t'] if kind=='p' else C['mut']
    bg=C['tl'] if kind=='p' else C['card']
    chip=f'<span style="font-size: 11px; font-weight: 800; color: {C["td"]}; background: {C["tl"]}; border-radius: 6px; padding: 2px 6px; flex: none">план</span>' if plan else ''
    return f'<div style="display: flex; align-items: center; gap: 10px; min-height: {36 if compact else 40}px; padding: 2px 10px; border-radius: 10px; background: {bg}"><span style="color: {col}; display: flex">{svg(ic,16)}</span><div style="flex: 1; min-width: 0; display: flex; flex-direction: column"><span style="font-size: {13 if compact else 14}px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{name}</span>{("<span style=\"font-size: 11px; font-weight: 600; color: "+C["mut"]+"\">"+meta+"</span>") if meta and not compact else ""}</div>{chip}<span style="color: #A9AEB6; display: flex">{svg(GRIP,16)}</span></div>'
def month(m,y,items,now=False,empty=False):
    head=f'<div style="display: flex; align-items: center; gap: 8px; min-height: 30px"><span style="width: 10px; height: 10px; border-radius: 50%; background: {MCOL[m]}; flex: none"></span><b style="font-size: 16px; font-weight: 800; color: {MCOL[m]}">{MFULL[m]}</b><span style="font-size: 13px; font-weight: 700; color: {C["mut"]}">{y}</span>{"<span style=\"font-size: 11px; font-weight: 800; color: "+C["td"]+"; background: "+C["tl"]+"; border-radius: 6px; padding: 2px 6px\">цей місяць</span>" if now else ""}<span style="margin-left: auto; font-size: 12px; font-weight: 700; color: {C["mut"]}">{len(items) if items else ""}</span></div>'
    if empty:
        return f'<section style="background: {C["card"]}; border-radius: 16px; padding: 8px 12px; display: flex; align-items: center; gap: 10px">{head}<div style="flex: 1; min-height: 36px; border: 1.5px dashed {C["line"]}; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 700; color: {C["mut"]}">Перетягни сюди</div></section>'
    return f'<section style="background: {C["card"]}; border-radius: 16px; padding: 8px 10px 10px; display: flex; flex-direction: column; gap: 6px; box-shadow: 0 1px 2px rgba(28,31,36,.06)">{head}{"".join(items)}</section>'
def tray(items,label='Без плану'):
    return f'<section style="background: {C["soft"]}; border-radius: 16px; padding: 10px; display: flex; flex-direction: column; gap: 6px"><div style="display: flex; justify-content: space-between; font-size: 12px; font-weight: 800; letter-spacing: .05em; text-transform: uppercase; color: {C["mut"]}"><span>{label} · {len(items)}</span><span style="text-transform: none; letter-spacing: 0; font-weight: 600">тягни на місяць</span></div>{"".join(items)}</section>'
def mitem(kind,name,meta,plan=False):
    ic=TARGET if kind=='g' else LAYERS;col=C['t'] if kind=='p' else C['mut']
    chip=f'<span style="font-size: 11px; font-weight: 800; color: {C["td"]}; background: {C["tl"]}; border-radius: 6px; padding: 2px 6px; flex: none">план</span>' if plan else f'<span style="font-size: 12px; font-weight: 700; color: {C["mut"]}; flex: none">{meta}</span>'
    return f'<div style="display: flex; align-items: center; gap: 10px; min-height: 36px; padding: 0 8px 0 10px; border-radius: 10px; background: {C["tl"] if kind=="p" else C["soft"]}"><span style="color: {col}; display: flex">{svg(ic,16)}</span><span style="flex: 1; min-width: 0; font-size: 14px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{name}</span>{chip}<span style="color: #A9AEB6; display: flex">{svg(GRIP,16)}</span></div>'
w=sys.argv[1]
if w=='main':
    body=phead('Цілі й програми по місяцях')+pseg('Місяці')+tray([mitem('g','Ранкова зарядка 10 хвилин','без дати')])+\
      month(11,2026,[mitem('g','Подарунки на Миколая','8 груд'),mitem('g','Підготувати кімнату доньки до зими','20 груд'),mitem('g','Зимовий гардероб','24 груд'),mitem('g','Лягати спати до 23:00','31 груд')],True)+\
      month(0,2027,[mitem('g','Подовжити виплати до червня 2027','18 січ'),mitem('g','Оплата садочка на пів року','24 січ'),mitem('g','Гуляти 30 хвилин щодня','',True)])+\
      month(1,2027,[mitem('g','Розуміти телефонні розмови','8 лют')])+month(2,2027,[],empty=True)
    open(OUT+'Main.dc.html','w').write(phone('План — місяці',body))
if w=='years':
    def bar(a,b,left=False,right=False,open_=False):
        cells=''.join(f'<div style="grid-column: {i+1}; height: 100%; border-left: 1px solid {C["line"] if i else "transparent"}"></div>' for i in range(12))
        fill=f'linear-gradient(90deg, {C["t"]} 70%, rgba(31,111,102,.15))' if open_ else C['t']
        rad=f'{"0" if left else "8px"} {"0" if right or open_ else "8px"} {"0" if right or open_ else "8px"} {"0" if left else "8px"}'
        cap=lambda t:f'<span style="font-size: 10px; font-weight: 800; color: #fff; padding: 0 6px; white-space: nowrap">{t}</span>'
        return f'<div style="position: relative; display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); height: 22px">{cells}<div style="position: absolute; top: 3px; bottom: 3px; left: calc({a}/12*100%); width: calc({b-a+1}/12*100%); background: {fill}; border-radius: {rad}; display: flex; align-items: center; justify-content: space-between">{cap("←") if left else "<span></span>"}{cap("→") if right else ""}</div></div>'
    def prow(name,meta,b):
        return f'<div style="display: flex; flex-direction: column; gap: 4px; padding: 6px 0"><div style="display: flex; align-items: center; gap: 8px"><span style="color: {C["t"]}; display: flex">{svg(LAYERS,16)}</span><b style="font-size: 14px; font-weight: 800; flex: 1; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{name}</b><span style="font-size: 11px; font-weight: 700; color: {C["mut"]}; flex: none">{meta}</span></div>{b}</div>'
    def year(y,rows,extra,now=False):
        mh=f'<div style="display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); font-size: 11px; font-weight: 800; text-align: center">'+''.join(f'<span style="color: {MCOL[i]}{"; text-decoration: underline; text-underline-offset: 3px" if (now and i==11) else ""}">{ML[i]}</span>' for i in range(12))+'</div>'
        return f'<section style="background: {C["card"]}; border-radius: 16px; padding: 12px; display: flex; flex-direction: column; gap: 4px; box-shadow: 0 1px 2px rgba(28,31,36,.06)"><div style="display: flex; align-items: baseline; gap: 8px; margin-bottom: 4px"><b style="font-size: 22px; font-weight: 800">{y}</b>{"<span style=\"font-size: 11px; font-weight: 800; color: "+C["td"]+"; background: "+C["tl"]+"; border-radius: 6px; padding: 2px 6px\">цей рік</span>" if now else ""}<span style="margin-left: auto; font-size: 12px; font-weight: 700; color: {C["mut"]}">{len(rows)} {'програма' if len(rows)==1 else 'програми'}</span></div>{mh}{"".join(rows)}{extra}</section>'
    drop=f'<div style="margin-top: 6px; min-height: 40px; border: 1.5px dashed {C["line"]}; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 700; color: {C["mut"]}">Перетягни сюди ціль або програму на весь рік</div>'
    y26=year(2026,[prow('Фінансова безпека 2027','26 лист → черв 2027',bar(10,11,right=True)),prow('Німецька до A2','10 лист → трав 2027',bar(10,11,right=True))],drop,True)
    goalsy=f'<div style="margin-top: 8px; font-size: 11px; font-weight: 800; letter-spacing: .05em; text-transform: uppercase; color: {C["mut"]}">Цілі на рік</div>'+mitem('g','Скласти іспит A2','',True)
    y27=year(2027,[prow('Фінансова безпека 2027','з 26 лист 2026 → 28 черв',bar(0,5,left=True)),prow('Німецька до A2','з 10 лист 2026 → 9 трав',bar(0,4,left=True))],goalsy)
    body=phead('Програми на кілька місяців')+pseg('Роки')+tray([mitem('p','Енергія і сон','без дат')]).replace('тягни на місяць','тягни на рік')+y26+y27
    open(OUT+'Years.dc.html','w').write(phone('План — роки',body))
if w=='desk':
    side=f'''<aside style="width: 220px; flex: none; background: {C["card"]}; border-right: 1px solid {C["line"]}; padding: 24px 14px; box-sizing: border-box; display: flex; flex-direction: column; gap: 4px">
<div style="display: flex; align-items: center; gap: 10px; font-size: 20px; font-weight: 800; padding: 0 10px 18px"><span style="width: 32px; height: 32px; border-radius: 10px; background: {C["tl"]}; color: {C["t"]}; display: flex; align-items: center; justify-content: center">{svg(TARGET,18)}</span>Цілі</div>
'''+''.join(f'<a href="#" style="display: flex; align-items: center; gap: 12px; min-height: 44px; padding: 0 12px; border-radius: 10px; text-decoration: none; font-size: 15px; font-weight: 700; color: {C["t"] if l=="План" else C["ink"]}; background: {C["tl"] if l=="План" else "transparent"}">{svg(i,20)}{l}</a>' for i,l in [(SUN,'Сьогодні'),(CAL,'План'),(LIST,'Задачі'),(TARGET,'Цілі'),(LAYERS,'Програми')])+'</aside>'
    tiles=[(11,2026,[('g','Подарунки на Миколая'),('g','Кімната доньки до зими'),('g','Зимовий гардероб'),('g','Лягати спати до 23:00')],True),
           (0,2027,[('g','Подовжити виплати'),('g','Оплата садочка'),('g','Гуляти 30 хвилин · план')],False),
           (1,2027,[('g','Розуміти телефонні розмови')],False),(2,2027,[],False),(3,2027,[],False),(4,2027,[],False),
           (5,2027,[],False),(6,2027,[],False),(7,2027,[],False),(8,2027,[],False),(9,2027,[],False),(10,2027,[],False)]
    def tile(m,y,its,now):
        rows=''.join(item(k,n,'',n.endswith('план'),True).replace(' · план','') for k,n in its) if its else f'<div style="flex: 1; min-height: 44px; border: 1.5px dashed {C["line"]}; border-radius: 10px"></div>'
        return f'<section style="background: {C["card"]}; border-radius: 14px; padding: 10px; display: flex; flex-direction: column; gap: 5px; box-shadow: {"0 0 0 2px "+C["t"] if now else "0 1px 2px rgba(28,31,36,.06)"}"><div style="display: flex; align-items: center; gap: 6px"><span style="width: 8px; height: 8px; border-radius: 50%; background: {MCOL[m]}"></span><b style="font-size: 14px; font-weight: 800; color: {MCOL[m]}">{MFULL[m]}</b><span style="font-size: 12px; font-weight: 700; color: {C["mut"]}">{y}</span><span style="margin-left: auto; font-size: 12px; font-weight: 700; color: {C["mut"]}">{len(its) or ""}</span></div>{rows}</section>'
    html=head('План — місяці на комп’ютері')+f'''<div style="width: 1280px; height: 800px; display: flex; background: {C["bg"]}; color: {C["ink"]}; font-family: Manrope, system-ui, sans-serif; overflow: hidden">
{side}
<main style="flex: 1; min-width: 0; padding: 28px 32px; display: flex; flex-direction: column; gap: 16px">
<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 16px"><div><p style="margin: 0; font-size: 13px; font-weight: 600; color: {C["mut"]}">Грудень 2026 — листопад 2027</p><h1 style="margin: 0; font-size: 30px; font-weight: 800">План</h1></div><div style="width: 420px">{pseg("Місяці")}</div></div>
<div style="flex: 1; min-height: 0; display: flex; gap: 16px">
<div style="width: 230px; flex: none">{tray([item('g','Ранкова зарядка 10 хвилин','Енергія і сон')])}</div>
<div style="flex: 1; min-width: 0; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-auto-rows: minmax(0, 1fr); gap: 12px">{"".join(tile(*t) for t in tiles)}</div>
</div>
</main>
</div>
'''+tail(1280,800)
    open(OUT+'Desktop.dc.html','w').write(html)
if w=='canvas':
    c={"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"Цілі — План: місяці й роки","launch":{"view":"canvas"},"pages":[],
     "boards":{"Main.dc.html":{"x":0,"y":0,"w":390,"h":844,"title":"Телефон · Місяці"},"Years.dc.html":{"x":470,"y":0,"w":390,"h":844,"title":"Телефон · Роки"},
               "Desktop.dc.html":{"x":0,"y":964,"w":1280,"h":800,"title":"Комп’ютер · Місяці"}},
     "order":["Main.dc.html","Years.dc.html","Desktop.dc.html"],
     "notes":{"rules":{"x":940,"y":0,"w":420,"fill":"teal","text":"Як елементи потрапляють у місяць і рік\n\n• Ціль із датою завершення → її місяць.\n• Програма, період якої в межах одного місяця → цей місяць.\n• Програма на 2+ місяці → її рік.\n• Програма через межу років → у кожен із цих років (смуга зі стрілками ← →).\n• Програма має або обидві дати (початок і кінець), або жодної. Без дат — у «Без плану», звідти тягнеш на місяць чи рік."},
              "plan":{"x":940,"y":520,"w":420,"fill":"blue","text":"Окреме поле «план»\n\nПеретягування цілі чи програми на місяць або рік записує тільки «план» — дата завершення й період не змінюються.\n«План» має пріоритет над датами; позначка «план» на картці.\nБез дати й без плану — у «Без плану» вгорі, звідти тягнеш."}},
     "designSystems":[]}
    json.dump(c,open(OUT+'canvas.json','w'),ensure_ascii=False,indent=1)
