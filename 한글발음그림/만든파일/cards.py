import base64,sys
S=4.1; X0=162; Y0=321
def P(p): return ((X0-p[0])*S,(Y0-p[1])*S)
def path(pts,closed=True,k=6.0):
    q=[P(p) for p in pts];n=len(q);g=lambda i:q[i%n] if closed else q[max(0,min(n-1,i))]
    s=f"M{q[0][0]:.1f},{q[0][1]:.1f}"
    for i in range(n if closed else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        s+=f"C{b[0]+(c[0]-a[0])/k:.1f},{b[1]+(c[1]-a[1])/k:.1f} {c[0]-(d[0]-b[0])/k:.1f},{c[1]-(d[1]-b[1])/k:.1f} {c[0]:.1f},{c[1]:.1f}"
    return s+("Z" if closed else "")
INK='#5b3a34'; SK='#ffd9b8'; AIR='#fff3ea'; PAL='#f59a94'; TON='#ee5f73'
top=[(121,318),(122,307),(125,297),(131,285),(137,274),(137,264),(131,257)]
mid=[(127,212),(128,202),(125,192),(115,186),(95,181),(80,172),(74,150)]
D={}
D['N']=dict(ch='ㄴ',col='#3b9fd8',bg='#e6f4fc',t='혀끝을 윗잇몸에 대요',c=['혀끝이 <b>윗니 뒤 잇몸</b>에 닿아요','소리는 <b>코</b>로 나와요'],w='나비',note='ㄴ은 혀 모양을 본뜬 글자예요',
 up=[(131,250),(134,242),(133,237),(128,235)],lo=[(127,229),(132,226),(132,219)]+[(x,y-2) for x,y in mid],
 tongue=[(47,145),(48,190),(50,215),(56,231),(70,240),(86,242),(100,241),(108,244),(113,243),(116,239),(115.5,232),(114,224),(109,217),(98,211),(80,203),(65,185),(58,145)],
 floor=[(48,190),(75,205),(100,210),(119,214)],lt=[(118,213),(123,214),(122.5,226),(120.5,227)],vel=0)
D['M']=dict(ch='ㅁ',col='#f08a3c',bg='#fff0e2',t='두 입술을 꼭 붙여요',c=['<b>두 입술</b>이 딱 붙어요','소리는 <b>코</b>로 나와요'],w='모자',note='ㅁ은 입 모양을 본뜬 글자예요',
 up=[(131,250),(134,242),(134,236),(129,233)],lo=[(129,232.6),(134,229),(133,221)]+mid,
 tongue=[(47,145),(48,190),(50,215),(57,231),(72,238),(88,236),(102,231),(112,229),(117,226),(113,221),(102,215),(90,208),(78,200),(65,185),(58,145)],
 floor=[(48,190),(75,205),(100,212),(119,216)],lt=[(118,215),(123,216),(122.5,229),(120.5,230)],vel=0)
D['A']=dict(ch='ㅏ',col='#e2536f',bg='#fdeaee',t='입을 크게 벌려요',c=['턱을 내리고 <b>입을 크게</b> 벌려요','혀는 <b>아래로</b> 내려가요'],w='아기',note='',
 up=[(131,250),(134,242),(132,236),(127,235)],lo=[(118,210),(124,208),(125,202),(119,194),(117,184),(114,174),(104,168),(88,165),(76,158),(72,145)],
 tongue=[(46,150),(43,180),(43,205),(47,221),(57,228),(70,227),(85,220),(98,211),(107,207),(111,203),(107,198),(97,193),(85,186),(70,175),(58,150)],
 floor=[(46,175),(75,186),(98,191),(113,197)],lt=[(111,196),(116,195),(119.5,208),(118,210)],vel=1)
D['U']=dict(ch='ㅜ',col='#4aa564',bg='#e8f6ea',t='입술을 동그랗게 내밀어요',c=['입술을 <b>동그랗게 모아</b> 내밀어요','혀 <b>뒤쪽</b>이 위로 올라가요'],w='우산',note='',
 up=[(133,252),(140,248),(144,242),(141,236),(133,235)],lo=[(132,227),(139,226),(141,220),(136,214),(128,210),(126,202),(124,192),(115,186),(95,181),(80,172),(74,150)],
 tongue=[(47,145),(50,190),(51,215),(54,235),(62,246),(73,249),(85,244),(97,234),(107,228),(113,225),(110,220),(100,214),(80,204),(65,185),(58,145)],
 floor=[(48,190),(75,205),(100,211),(119,214)],lt=[(118,213),(123,214),(122.5,225),(120.5,226)],vel=1)
AIRN=[(35,185),(35,225),(36,252),(48,270),(75,276),(105,272),(124,264),(134,256),(149,248)]
AR={'N':AIRN,'M':AIRN,'A':[(35,185),(35,220),(42,238),(65,242),(95,236),(120,223),(152,221)],'U':[(35,185),(37,225),(46,244),(60,250.5),(75,252),(90,247),(110,236),(130,231),(156,231)]}
def side(k):
    d=D[k]; skin=[(118,345)]+top+d['up']; low=d['lo']
    head=path(skin,False)
    # skin outline: upper contour, jump to inside of the mouth, lower contour
    a=path(skin,False); b=path(low,False)
    first=P(low[0]); inn=[P((118,238)),P((116,215 if k!='A' else 205))]
    fill=a+f"L{inn[0][0]},{inn[0][1]}L{inn[1][0]},{inn[1][1]}L{first[0]},{first[1]}"+b[b.index('C'):]+"L700,900L900,900L900,-100Z"
    f=d['floor']; air=[(135,259),(131,268),(116,280),(95,287),(65,286),(42,277),(30,262),(28,240),(28,200),(28,145),(44,145)]
    airp=path(air,False)+"".join("L%.1f,%.1f"%P(p) for p in f+[(123,232 if k!='A' else 212),(124,240),(126,256)])+"Z"
    pal=[(127,257),(124,249),(121,240),(116,240.5),(110,245),(101,250),(88,253.5),(72,254.5),(62,254)]
    pal+=[(52,252.5),(41,250),(33,248),(28,254),(36,261),(50,262)] if d['vel'] else [(54,249),(48,240),(45,231),(41.5,231),(41,241),(45,253),(53,260)]
    pal+=[(64,260),(90,261),(115,261)]
    sw=f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
    o=f'<path d="{fill}" fill="{SK}"/><path d="{airp}" fill="{AIR}"/>'
    o+=f'<path d="{path(d["tongue"])}" fill="{TON}" {sw}/><path d="{path(pal)}" fill="{PAL}" {sw}/>'
    o+=f'<path d="{path([(119,243),(123.5,243),(125.5,234),(123.5,232.5),(121,236)],k=9)}" fill="#fff" {sw.replace("5","4",1)}/><path d="{path(d["lt"],k=9)}" fill="#fff" {sw}/>'
    # lips
    u=d['up'];l=d['lo']
    o+=f'<path d="{a}" fill="none" {sw}/><path d="{b}" fill="none" {sw}/>'
    lip='stroke="#e0606a" stroke-width="13" stroke-linecap="round" fill="none"'
    LP={'N':([(131,247),(134.5,243),(134,238),(129,235.5),(126,238),(127,243)],[(126,228),(130,229.5),(133.5,226),(133,221),(129,218),(126,222)]),
     'M':([(131,247),(135,243),(135,237),(130,233),(126,234),(126,241)],[(126,232),(130,232.8),(135,229),(134,223),(129,219),(126,225)]),
     'A':([(131,247),(135,243),(133.5,237),(128,234.5),(125,238),(127,243)],[(117,206),(119,210.5),(124.5,209),(126,204),(122,199),(118,201)]),
     'U':([(136,250),(142,247.5),(145,242),(142,236),(134,234.5),(130,240)],[(130,223),(133,227.5),(140,226.5),(142,220.5),(137,215),(131,217)])}[k]
    for q in LP: o+=f'<path d="{path(q)}" fill="#ea7480" {sw}/>'
    ex,ey=P((108,301)); o+=f'<ellipse cx="{ex}" cy="{ey}" rx="11" ry="17" fill="{INK}"/><circle cx="{ex-4}" cy="{ey-6}" r="4.5" fill="#fff"/><path d="M{ex-22},{ey-36}q22,-16 44,-2" fill="none" {sw}/>'
    o+=f'<path d="M60,-20 L800,-20 L800,400 Q640,330 600,190 Q570,70 400,60 Q250,50 160,-20Z" fill="#6b4a3f"/>'
    if k=='N':
        z=[P((109.5,239)),P((104,223)),P((60,223))]; o+=f'<path d="M{z[0][0]},{z[0][1]+6}L{z[1][0]-14},{z[1][1]}L{z[2][0]},{z[2][1]}" stroke="#fff" stroke-opacity=".85" stroke-width="15" stroke-linejoin="round" stroke-linecap="round" fill="none"/>'
    o+=f'<path d="{path(AR[k],False)}" fill="none" stroke="{d["col"]}" stroke-width="9" stroke-dasharray="4 17" stroke-linecap="round"/>'
    (x1,y1),(x2,y2)=P(AR[k][-2]),P(AR[k][-1]); import math; an=math.degrees(math.atan2(y2-y1,x2-x1))
    o+=f'<path d="M-6,-19L24,0L-6,19Z" fill="{d["col"]}" transform="translate({x2},{y2}) rotate({an})"/>'
    ring={'N':(114,242,34),'M':(132,233,42)}.get(k)
    if ring: x,y=P(ring[:2]); o+=f'<circle cx="{x}" cy="{y}" r="{ring[2]}" fill="none" stroke="#ffb400" stroke-width="8"/>'
    lab=lambda t,p,c='#fff',an='middle':(lambda q:f'<text x="{q[0]}" y="{q[1]}" font-size="30" text-anchor="{an}" fill="{c}" stroke="{INK if c=="#fff" else "#fff"}" stroke-width="6" paint-order="stroke">{t}</text>')(P(p))
    o+=lab('혀',{'N':(80,231),'M':(80,221),'A':(66,206),'U':(72,228)}[k])+lab('코',(80,280),INK)
    if k=='N': o+=lab('윗잇몸',(107,251.5),INK,'middle')
    return o
MO={'N':'<path d="M-52,-6Q0,-22 52,-6Q0,44 -52,-6Z" fill="#8d2f3c" {s}/><path d="M-34,-10Q0,-17 34,-10L30,1Q0,6 -30,1Z" fill="#fff"/><path d="M-20,13Q0,-10 20,13Q0,22 -20,13Z" fill="#ee5f73"/>',
'M':'<path d="M-46,0Q0,8 46,0" fill="none" stroke="#e0606a" stroke-width="20" stroke-linecap="round"/><path d="M-50,0Q0,8 50,0" fill="none" {s}/>',
'A':'<path d="M-50,-14Q0,-46 50,-14Q58,70 0,74Q-58,70 -50,-14Z" fill="#8d2f3c" {s}/><path d="M-37,-20Q0,-38 37,-20L33,-7Q0,-16 -33,-7Z" fill="#fff"/><path d="M-37,45Q0,12 37,45Q24,68 0,69Q-24,68 -37,45Z" fill="#ee5f73"/>',
'U':'<ellipse cx="0" cy="8" rx="36" ry="34" fill="#e87a80" {s}/><ellipse cx="0" cy="8" rx="15" ry="13" fill="#8d2f3c" {s}/>'}
def front(k):
    s=f'stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'; dy=26 if k=='A' else 0
    o=f'<ellipse cx="-168" cy="20" rx="30" ry="38" fill="{SK}" {s}/><ellipse cx="168" cy="20" rx="30" ry="38" fill="{SK}" {s}/>'
    o+=f'<path d="M-170,-20C-170,-230 170,-230 170,-20C172,100 100,{185+dy} 0,{185+dy}C-100,{185+dy} -172,100 -170,-20Z" fill="{SK}" {s}/>'
    o+=f'<path d="M-176,-10C-200,-250 200,-250 176,-10C150,-50 140,-90 110,-112C60,-80 -40,-76 -92,-116C-130,-90 -150,-50 -176,-10Z" fill="#6b4a3f" {s}/>'
    for x in(-66,66): o+=f'<ellipse cx="{x}" cy="0" rx="14" ry="20" fill="{INK}"/><circle cx="{x-5}" cy="-7" r="6" fill="#fff"/><path d="M{x-22},-40q22,-14 44,0" fill="none" {s}/><ellipse cx="{x*1.72}" cy="62" rx="26" ry="16" fill="#ff9c93" opacity=".55"/>'
    o+=f'<path d="M-9,42q9,9 18,0" fill="none" {s}/><g transform="translate(0,104)">{MO[k].replace("{s}",s)}</g>'
    if k=='M': o+='<rect x="-72" y="66" width="144" height="80" rx="6" fill="none" stroke="#ffb400" stroke-width="8" stroke-dasharray="16 12"/>'
    return o
FONT="".join(f"@font-face{{font-family:J;src:url(data:font/woff2;base64,{base64.b64encode(open(f'font/package/files/jua-{x}-400-normal.woff2','rb').read()).decode()});unicode-range:{r}}}" for x,r in(('korean','U+1100-11FF,U+3000-D7FF'),('latin','U+0000-00FF')))
def card(k):
    d=D[k]; cap="".join(f'<div class="c"><i style="background:{d["col"]}">{i+1}</i><span>{t}</span></div>' for i,t in enumerate(d['c']))
    return f'''<section style="background:{d['bg']};--c:{d['col']}"><header><div class="l">{d['ch']}</div><h1>{d['t']}</h1><div class="w">{d['w']}</div></header>
<div class="p" style="left:50px;width:610px"><h2>앞에서 보면</h2><svg viewBox="-305 -260 610 610" width="610" height="610">{f'<g transform="translate(0,20) scale(1.22)">{front(k)}</g>'}</svg></div>
<div class="p" style="left:690px;width:860px"><h2>옆에서 보면</h2><svg viewBox="-150 0 860 660" width="860" height="660">{side(k)}</svg></div>
<footer>{cap}</footer>{f'<div class="n">{d["note"]}</div>' if d['note'] else ''}</section>'''
html=f'''<meta charset=utf8><style>{FONT}@page{{size:1600px 1000px;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:J;color:{INK}}}section{{width:1600px;height:1000px;position:relative;overflow:hidden;page-break-after:always}}
header{{position:absolute;left:50px;right:50px;top:24px;display:flex;align-items:center;gap:32px}}.l{{width:130px;height:130px;border-radius:34px;background:var(--c);color:#fff;font-size:104px;line-height:130px;text-align:center}}h1{{font-size:72px;font-weight:400;flex:1}}.w{{font-size:54px;background:#fff;border-radius:28px;padding:10px 34px;color:var(--c)}}
.p{{position:absolute;top:178px;height:662px;background:#fff;border-radius:36px;overflow:hidden}}.p h2{{position:absolute;left:24px;top:16px;font-size:34px;font-weight:400;z-index:2;background:#fffc;border-radius:14px;padding:2px 14px}}svg{{display:block;position:absolute;bottom:0}}svg text{{font-family:J}}
footer{{position:absolute;left:50px;right:50px;bottom:28px;display:flex;gap:28px}}.c{{flex:1;background:#fff;border-radius:28px;height:104px;display:flex;align-items:center;gap:20px;padding:0 24px;font-size:40px;white-space:nowrap}}.c i{{font-style:normal;color:#fff;width:56px;height:56px;border-radius:50%;text-align:center;line-height:56px;flex:none}}b{{font-weight:400;color:var(--c)}}
.n{{position:absolute;left:70px;width:570px;top:774px;text-align:center;font-size:34px;color:var(--c)}}</style>'''+"".join(card(k) for k in 'NMAU')
open('cards.html','w').write(html)
