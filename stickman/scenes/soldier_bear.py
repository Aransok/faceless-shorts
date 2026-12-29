from stickman.kit import *
X=T('soldier_bear'); w=X.word; A=[l[0] for l in X.lines]
def sol(c,x,y,s,t,**k): me(c,x,y,s,t,None,shirt='#7c8450',hatfn=helmet,**k)
def camp(c,t): land(c,t,('#e8a868','#f3d09a','#fff0cf'),('#d9ae68','#a8783e'),1130,sun=(840,600,95),clouds=2); [poly(c,[(x-190,1240),(x,950),(x+190,1240)],'#8a9160') or poly(c,[(x-40,1240),(x,1050),(x+40,1240)],'#4a5030') for x in(150,930)]
def shade(c,*a,**k):
    with hidden(c): bear(c,*a,**k)
def s0(c,t,u,m):
    cam(c,1.02+.05*prog(t,0,3.5)); camp(c,t)
    with hidden(c): bear(c,740,1700,1.5,t,None,look=-.7,hatf=helmet,rh=(120,40),smile=.9)
    text(c,'?',740,1330,'big',330,'#FFE14D'); me(c,250,1720,1.4,t,m,look=(.9,-.5),rh=(130,-80+wave_(t)),mood=.7,smile=.2); tag(c,'WHO IS HE?',285,170,-1,t,'#FFE14D'); tag(c,'POLISH ARMY',430,100,-1,t,INK,'#fff6e6',rot=2)
def s1(c,t,u,m):
    g=w('grew')-.1; k=lerp(.55,1.75,smooth(prog(t,g,g+.9))); camp(c,t); bear(c,720,1700,k,t,None,look=-.6,lh=(-60,-60) if t<g else (-120,40),rh=(-10,-60) if t<g else (120,40)); 
    if t<g: box(c,655,1470,46,80,'#ffffff',12,7); box(c,662,1444,32,30,'#ffd2a8',6,6)
    me(c,250,1720,1.35,t,m,look=(.8,.1 if t<g else -.8),rh=(120,20) if t<g else (110,-110),mood=.1 if t<g else 1,smile=.7 if t<g else -.4); tag(c,'WOJTEK',300,200,w('Wojtek')-.1,t,'#ffffff'); t>g and tag(c,'BIG BOY',440,110,w('lot')-.15,t,'#ffffff','#e2392f',rot=2)
def s2(c,t,u,m):
    n=w('pets')-.35; p=w('bear')-.25; land(c,t,y=1050,gr=('#b9a78c','#8b7a62')); waves(c,t,900,amp=8); c.drawRect(skia.Rect.MakeLTRB(-400,1180,W+400,H+400),fill('#a8835a')); [c.drawLine(k*140,1180,k*170-150,H+300,line('#6b4a2f',7)) for k in range(-1,9)]; blob(c,[(480,560),(1300,520),(1300,1180),(600,1180)],'#6b778a'); [circ(c,700+k*130,800,34,'#c3e6f2') for k in range(3)]
    with hidden(c,t<p): bear(c,760,1720,1.35,t,None,look=-.5,hatf=helmet if t>p else None,rh=(24,-190) if t>p else (120,40),smile=-.6 if n<t<p else .9)
    me(c,270,1730,1.4,t,m,look=(.8,-.4),rh=(120,-60)); tag(c,'NO PETS' if t<p else 'NOT A PET. A PRIVATE.',300,180 if t<p else 104,n if t<p else p,t,'#ffffff','#e2392f' if t<p else '#2f8f5b')
def s3(c,t,u,m):
    s=w('saluted')-.15; b=w('beer')-.7; camp(c,t)
    if t<s: a=6*math.sin(t*9); shade(c,640+a,1700,1.4,t,None,look=.6,lh=(-90,20),rh=(170,20)); sol(c,880+a,1700,1.15,t,look=(-.8,-.5),lh=(-110,-20),rh=(-90,-40),lean=-8,mood=.5,smile=1); tag(c,'WRESTLES',300,160,w('wrestled')-.1,t,'#ffffff')
    elif t<b: shade(c,720,1700,1.5,t,None,look=0,hatf=helmet,rh=(24,-190)); tag(c,'SALUTES',300,170,s,t,'#ffffff')
    else:
        shade(c,720,1700,1.5,t,None,look=-.3,rh=(30,-120),smile=1.2); 
        with at(c,790,1190+8*math.sin(t*5),.8,-14): c.drawArc(skia.Rect.MakeXYWH(50,-170,100,110),-90,180,False,line(INK,34)); box(c,-80,-210,160,210,'#f0a81e',16); [circ(c,-60+q*40,-212,34,'#ffffff',8) for q in range(4)]
        tag(c,'DRINKS BEER',300,150,b,t,'#FFE14D')
    me(c,240,1730,1.3,t,m,look=(.8,-.3),rh=(110,-60),smile=.6)
def s4(c,t,u,m):
    p=w('promoted')-.15; full(c,('#6b5a6a','#b98a6a','#e0b48a')); ground(c,1300,('#8a7a5a','#5a4e38')); 
    for k in range(3): q=(t*.9+k*.37)%1; circ(c,200+k*340,900-k*60,(40+90*q),'#ffb25e',0) if q<.4 else 0
    x=lerp(1250,700,out(prog(u,0,1.2))); shade(c,x,1710+8*math.sin(t*12),1.45,t,None,look=-.6,hatf=helmet,lh=(-70,40),rh=(70,40),crate=lambda cc:crate(cc,0,-190,1.35,'AMMO')); me(c,220,1730,1.3,t,m,look=(.8,-.4),rh=(110,-80),mood=.6); 
    if t>p: [curve(c,[(x-70,1040+q*34-20),(x,1080+q*34-20),(x+70,1040+q*34-20)],16,'#FFE14D') for q in range(0)]
    tag(c,'HEAVY LIFTER' if t<p else 'CORPORAL ???',300,140,A[4]+.3 if t<p else p,t,'#ffffff' if t<p else '#FFE14D')
def s5(c,t,u,m):
    burst(c,t,'#c23a4a','#7a1f2e'); k=pop(t,A[5]+.2,.35)
    with at(c,700,1010,k): circ(c,0,0,300,'#fff6e6',14); circ(c,0,0,262,'#7c8450',8); bear(c,-20,190,.78,t,None,lh=(-30,30),rh=(90,30)); 
    with at(c,760,1140,1.1*k,-18): box(c,-32,-150,64,150,'#e8b23e',8); blob(c,[(-32,-146),(0,-230),(32,-146)],'#c0673a')
    me(c,230,1720,1.35,t,m,look=(.8,-.5),rh=(110,-90),smile=.8); tag(c,'OFFICIAL BADGE',300,130,A[5]+.3,t,'#FFE14D')
def s6(c,t,u,m):
    land(c,t,y=1150); box(c,470,720,540,90,'#8a5a34',10); text(c,'EDINBURGH ZOO',740,788,'big',66,'#fff6e6'); [box(c,q,800,40,460,'#8a5a34',4) for q in(480,960)]; bear(c,745,1700,1.4,t,None,look=-.4,rh=(110,-190+wave_(t,10,20)),smile=1.1)
    for q in(-1,1): circ(c,745+q*44,1030,40,'#22222c',8)
    c.drawLine(745-20,1024,745+20,1024,line(INK,12)); me(c,240,1730,1.4,t,m,look=(.8,-.3),lh=(-110,-110+wave_(t,9,18)),smile=.8); tag(c,'RETIRED',300,180,A[6]+.3,t,'#ffffff')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6])
if __name__=='__main__': cli('soldier_bear',draw,X.dur)
