import math, json
L=dict(bg='#F6F5F1',card='#FFFFFF',ink='#1C1F24',mut='#5E6470',line='#E6E4DE',t='#1F6F66',tl='#E4F0EE',td='#164F49',am='#C8791F',soft='#EFEDE7',on='#FFFFFF',up='#2F9E5B',r='#B3261E')
D=dict(bg='#141615',card='#1E2120',ink='#EDEFEC',mut='#A5ACA8',line='#303533',t='#5DBFB2',tl='#1D3532',td='#9ADCD2',am='#E39A45',soft='#262A28',on='#0D2724',up='#5FD38D',r='#F2948E')
HC=['#D07A1A','#2A8C7F','#6A5FD6','#C2457A','#2F7FC1','#7C9A1F','#A0582C','#8B4FB8']
S8=['Здоровʼя','Стосунки','Оточення','Призначення','Забезпеченість','Самовдосконалення','Яскравість життя','Духовність']
def f1(x): return '—' if x is None else (('%g'%(round(x*10)/10)).replace('.',','))
def fv(v): return '—' if v is None else ('%g'%v).replace('.',',')
def frac(v): return 0 if v is None else .1+.9*max(0,min(1,(v-1)/9))
def wheel(names,vals,prev,size,th):
    N=max(1,len(names));C=100;R=94;st=2*math.pi/N;gp=.014 if N>1 else 0
    an=lambda i:-math.pi/2+i*st
    pt=lambda rr,a:'%.2f %.2f'%(C+rr*math.cos(a),C+rr*math.sin(a))
    def wedge(rr,a0,a1): return 'M%d %dL%sA%.2f %.2f 0 %d 1 %sZ'%(C,C,pt(rr,a0),rr,rr,1 if a1-a0>math.pi else 0,pt(rr,a1))
    g=''.join('<circle cx="100" cy="100" r="%.1f" fill="none" stroke="%s" stroke-width=".7"></circle>'%(R*f,th['line']) for f in (.25,.5,.75,1))
    for i,n in enumerate(names):
        a0=an(i)+gp;a1=an(i+1)-gp;col=HC[i%8];v=vals.get(i) if vals else None
        g+='<path d="%s" fill="%s" opacity=".13"></path>'%(wedge(R,a0,a1),col)
        if v is not None: g+='<path d="%s" fill="%s"></path>'%(wedge(R*frac(v),a0,a1),col)
        if prev and prev.get(i) is not None:
            rr=R*frac(prev[i]);g+='<path d="M%sA%.2f %.2f 0 0 1 %s" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="3 2.5" stroke-linecap="round" opacity=".6"></path>'%(pt(rr,a0),rr,rr,pt(rr,a1),th['ink'])
    g+='<circle cx="100" cy="100" r="2.5" fill="%s" opacity=".5"></circle>'%th['mut']
    lab=', '.join('%s: %s'%(n,fv(vals.get(i)) if vals and vals.get(i) is not None else 'немає оцінки') for i,n in enumerate(names))
    return '<svg viewBox="0 0 200 200" width="%d" height="%d" role="img" aria-label="Колесо. %s" style="flex: none; overflow: visible">%s</svg>'%(size,size,lab,g)
def summ(names,last,lastDate,prev,th):
    if last is None: return ''
    xs=[last[i] for i in range(len(names)) if last.get(i) is not None];avg=sum(xs)/len(xs)
    pa=None
    if prev:
        ps=[prev[i] for i in range(len(names)) if prev.get(i) is not None];pa=sum(ps)/len(ps)
    d=None if pa is None else avg-pa
    rated=[i for i in range(len(names)) if last.get(i) is not None]
    lo=sorted(rated,key=lambda i:last[i])[0];hi=sorted(rated,key=lambda i:-last[i])[0]
    dl=''
    if d is not None and abs(d)>=.05: dl=' · <b style="color: %s">%s%s</b>'%(th['up'] if d>0 else th['r'],'+' if d>0 else '−',f1(abs(d)))
    h='<div style="color: %s; font-size: 13px; font-weight: 600">%s</div>'%(th['mut'],lastDate)
    h+='<div style="font-size: 28px; font-weight: 800; line-height: 1.1">%s <span style="color: %s; font-size: 13px; font-weight: 600">середнє%s</span></div>'%(f1(avg),th['mut'],dl)
    if hi!=lo: h+='<div style="margin-top: 6px; line-height: 1.45; color: %s; font-size: 13px; font-weight: 600">Найвище: <b style="color: %s">%s %s</b><br>Найнижче: <b style="color: %s">%s %s</b></div>'%(th['mut'],th['ink'],names[hi],fv(last[hi]),th['ink'],names[lo],fv(last[lo]))
    return h
CHK='<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"></path></svg>'
CHART='<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 19V5M4 19h16M8 15l4-4 3 3 5-6"></path></svg>'
EDIT='<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20h4L19 9l-4-4L4 16z"></path></svg>'
def plural(n,a,b,c):
    m10=n%10;m100=n%100
    return '%d %s'%(n,a if m10==1 and m100!=11 else b if 2<=m10<=4 and not 12<=m100<=14 else c)
def btn(th,label,primary=True,flex=True,icon=''):
    bg,fg=(th['t'],th['on']) if primary else (th['soft'],th['ink'])
    return '<button type="button" style="%smin-height: 46px; border: 0; border-radius: 12px; background: %s; color: %s; font: inherit; font-weight: 800; font-size: 15px; padding: 0 16px; display: inline-flex; align-items: center; justify-content: center; gap: 8px">%s%s</button>'%('flex: 1; ' if flex else '',bg,fg,icon,label)
def slide(th,prog,name,names,last,lastDate,prev,done):
    ring=th['line'] if done else th['am']
    chip=' <span style="display: inline-flex; align-items: center; vertical-align: 3px; border-radius: 6px; padding: 3px 8px; background: %s; color: %s">%s</span>'%(th['tl'],th['td'],CHK) if done else ''
    lab='Оцінити'
    sm=summ(names,last,lastDate,prev,th)
    return ('<div style="background: %s; border-radius: 18px; padding: 16px; box-shadow: 0 0 0 2px %s; color: %s">'%(th['card'],ring,th['ink'])+
     '<div style="font-size: 17px; font-weight: 800">Колесо балансу%s</div>'%chip+
     '<div style="display: flex; gap: 16px; margin-top: 12px; align-items: center">%s<div style="flex: 1; min-width: 0">%s</div></div>'%(wheel(names,last,None,124,th),sm)+
     '<div style="display: flex; gap: 8px; margin-top: 14px">%s%s</div></div>'%(btn(th,lab),btn(th,'Аналітика',False,False,CHART)))
def tile(th,prog,name,rem,names,last,lastDate,prev):
    li=''
    for i,n in enumerate(names):
        v=last.get(i) if last else None;pv=prev.get(i) if prev else None;d=None if v is None or pv is None else v-pv
        ds='' if not d else ('+' if d>0 else '−')+fv(abs(d))
        li+='<li style="display: flex; align-items: center; gap: 8px; font-size: 14px; font-weight: 600; min-height: 30px"><i style="width: 10px; height: 10px; border-radius: 3px; flex: none; background: %s"></i><span style="flex: 1; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">%s</span><b>%s</b><small style="width: 24px; font-weight: 800; font-size: 12px; color: %s">%s</small></li>'%(HC[i%8],n,fv(v),th['up'] if d and d>0 else th['r'],ds)
    return ('<section style="background: %s; border-radius: 18px; padding: 16px; box-shadow: 0 1px 2px rgba(28,31,36,.06); color: %s">'%(th['card'],th['ink'])+
     '<div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 8px"><div><div style="font-size: 12px; font-weight: 800; color: %s; text-transform: uppercase; letter-spacing: .05em">%s</div><h2 style="margin: 2px 0 0; font-size: 22px; font-weight: 800; line-height: 1.25">%s</h2><p style="margin: 2px 0 0; color: %s; font-size: 13px; font-weight: 600">%s</p></div><button type="button" aria-label="Редагувати колесо" style="width: 44px; height: 44px; border: 0; border-radius: 12px; background: transparent; color: %s; display: flex; align-items: center; justify-content: center; flex: none">%s</button></div>'%(th['t'],prog,name,th['mut'],rem,th['ink'],EDIT)+
     '<div style="display: flex; gap: 16px; margin-top: 12px; align-items: center">%s<div style="flex: 1; min-width: 0">%s</div></div>'%(wheel(names,last,prev,150,th),summ(names,last,lastDate,prev,th))+
     '<ul style="list-style: none; padding: 0; margin: 12px 0 16px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 4px 18px">%s</ul>'%li+
     '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">%s%s</div></section>'%(btn(th,'Оцінити зараз',False),btn(th,'Аналітика',False,True,CHART)))
def item(th,num,title,cond,card):
    return '<div style="display: flex; flex-direction: column; gap: 12px"><div><div style="font-size: 15px; font-weight: 800; color: %s">%s · %s</div><div style="font-size: 13px; font-weight: 600; color: %s; margin-top: 2px">%s</div></div>%s</div>'%(th['ink'],num,title,th['mut'],cond,card)
def page(title,h1,sub,th,items,w,h,cols=3):
    return '''<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&amp;display=swap" rel="stylesheet">
<style>
body{margin:0}
</style>
</helmet>
<div style="width: %dpx; min-height: %dpx; box-sizing: border-box; padding: 48px; background: %s; color: %s; font-family: Manrope, system-ui, sans-serif; display: flex; flex-direction: column; gap: 32px">
<div><h1 style="margin: 0; font-size: 30px; font-weight: 800; line-height: 1.2">%s</h1><p style="margin: 6px 0 0; font-size: 15px; font-weight: 600; color: %s">%s</p></div>
<div style="display: grid; grid-template-columns: repeat(%d, minmax(0, 1fr)); gap: 44px 40px; align-items: start">
%s
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":%d,"height":%d}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
'''%(title,w,h,th['bg'],th['ink'],h1,th['mut'],sub,cols,'\n'.join(items),w,h)
P='Колесо балансу';N='Колесо життєвого балансу'
prev26={i:v for i,v in enumerate([6,7,5,6,4,6,4,6])}
last3={i:v for i,v in enumerate([6,8,6,7,5,6,5,6])}
down3={i:v for i,v in enumerate([5,7,4,6,4,5,4,5])}
part={0:7,1:8,2:6}
done={i:v for i,v in enumerate([7,8,6,7,5,7,6,6.5])}
eq={i:6 for i in range(8)}
W=1250
def mk(th):
    return [
    item(th,'1','Ще не оцінювали','Сьогодні день оцінки, замірів ще не було. Порожнє колесо, оранжева рамка.',slide(th,P,N,S8,None,'',None,False)),
    item(th,'2','Перший замір у минулому','Чекає оцінки. Є лише один попередній замір, тому зміни середнього немає.',slide(th,P,N,S8,last3,'3 груд',None,False)),
    item(th,'3','Чекає оцінки · покращення','Є два й більше замірів, середнє зросло — зміна зелена.',slide(th,P,N,S8,last3,'3 груд',prev26,False)),
    item(th,'4','Чекає оцінки · погіршення','Те саме, але середнє впало — зміна червона.',slide(th,P,N,S8,down3,'3 груд',prev26,False)),
    item(th,'5','Оцінено частково сьогодні','Візард закрили на 3-й сфері з 8. Рамка оранжева, дата «Сьогодні», середнє лише з трьох сфер.',slide(th,P,N,S8,part,'Сьогодні',last3,False)),
    item(th,'6','Оцінено сьогодні','Усі сфери оцінені. Нейтральна рамка, позначка ✓; «Оцінити» відкриває сьогоднішню оцінку для змін.',slide(th,P,N,S8,done,'Сьогодні',last3,True)),
    ]
open('/home/claude/design/project/Main.dc.html','w').write(page('Картка Колеса — основні стани','Картка «Колесо балансу» на екрані «Сьогодні»','Шість станів, які бачить користувачка в каруселі. Світла тема, ширина картки як на iPhone.',L,mk(L),W,1020))
S3=['Робота','Сімʼя','Я сам']
edge=[
 item(L,'7','Усі сфери однакові','Найвище й найнижче не показуються, бо вони збігаються.',slide(L,'Колесо балансу','Колесо життєвого балансу',S8,eq,'3 груд',eq,False)),
 item(L,'8','Колесо з 3 сфер','Власне колесо з 3 сфер. Назва картки однакова для всіх коліс.',slide(L,'Робота','Баланс між роботою, сімʼєю та собою цього кварталу',S3,{0:7,1:5,2:8},'5 груд',{0:6,1:6,2:7},False)),
 item(L,'9','Колесо без сфер','Колесо створене, але сфер ще немає. Кнопка «Оцінити» зараз нічого не відкриває.',slide(L,'Колесо балансу','Нове колесо',[],None,'',None,False)),
]
open('/home/claude/design/project/Edge.dc.html','w').write(page('Картка Колеса — крайні випадки','Крайні випадки','Рідкісні, але можливі комбінації даних.',L,edge,W,620))
dk=[
 item(D,'1','Ще не оцінювали','Темна тема.',slide(D,P,N,S8,None,'',None,False)),
 item(D,'3','Чекає оцінки · покращення','Темна тема.',slide(D,P,N,S8,last3,'3 груд',prev26,False)),
 item(D,'6','Оцінено сьогодні','Темна тема.',slide(D,P,N,S8,done,'Сьогодні',last3,True)),
]
open('/home/claude/design/project/Dark.dc.html','w').write(page('Картка Колеса — темна тема','Темна тема','Ті самі стани з системною темною темою iPhone.',D,dk,W,560))
tl=[
 item(L,'A','Плитка без оцінок','Програми → Колеса балансу. Значень немає — прочерки.',tile(L,P,N,'Нд о 20:00',S8,None,'',None)),
 item(L,'B','Плитка з історією','Останній замір, зміни по кожній сфері від попереднього.',tile(L,P,N,'Нд о 20:00',S8,last3,'3 груд',prev26)),
 item(L,'C','Плитка · темна тема','Те саме в темній темі.',tile(D,P,N,'Нд о 20:00',S8,last3,'3 груд',prev26)),
]
open('/home/claude/design/project/Tile.dc.html','w').write(page('Плитка Колеса в Програмах','Плитка колеса в «Програмах»','Звідси колесо оцінюють поза розкладом, редагують і відкривають аналітику.',L,tl,W,800))
