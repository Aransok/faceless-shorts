from stickman.kit import *
X=T('ice_cream_navy'); w=X.word; A=[l[0] for l in X.lines]
PINK,MINT,VAN='#ff9ec4','#9be3c0','#fff3cf'
# ---- props
def gob(c,s=1,co=None):
    with at(c,0,0,s): blob(c,[(-70,4),(-66,-62),(0,-78),(66,-62),(70,4)],'#ffffff',9); blob(c,[(-88,14),(-92,-34),(0,-22),(92,-34),(88,14),(0,26)],'#ffffff',9)
def sailor(c,x,y,s,t,**k): k.setdefault('shirt','#2f5aa8'); me(c,x,y,s,t,None,hatfn=gob,**k)
def cone(c,x,y,s=1.,rot=0,cols=(PINK,VAN,MINT),face=None,scoops=3):
    """x,y = tip of the cone"""
    with at(c,x,y,s,rot):
        poly(c,[(-66,-170),(66,-170),(0,0)],'#e2a04e',9); c.save(); c.clipPath(path([(-66,-170),(66,-170),(0,0)],True),skia.ClipOp.kIntersect,True)
        for k in range(-4,6): c.drawLine(k*34-80,-180,k*34+20,10,line('#a8662a',5)); c.drawLine(k*34+80,-180,k*34-20,10,line('#a8662a',5))
        c.restore(); c.drawPath(path([(-66,-170),(66,-170),(0,0)],True),line(INK,9))
        for q in range(scoops):
            yy=-205-q*84; r=78-q*8; circ(c,0,yy,r,cols[q%3]); curve(c,[(-r*.55,yy-r*.2),(-r*.4,yy-r*.55),(-r*.05,yy-r*.7)],9,'#ffffff')
            if q==0: [circ(c,j*34,yy+58-6*abs(j),19,cols[0],0) for j in(-1.6,-.6,.5,1.5)]
        if scoops==3: circ(c,6,-452,20,'#e2392f',7)
        if face and scoops: eyes(c,0,-215,1); mouth(c,0,-172,46,np.array(MS[face]),.9,6,INK)
def tub(c,x,y,s=1.,txt='10 GAL'):
    with at(c,x,y,s): [circ(c,dx,-190-dy,52,co,8) for dx,dy,co in((-62,0,PINK),(62,0,MINT),(0,34,VAN))]; poly(c,[(-120,-180),(120,-180),(98,0),(-98,0)],'#ffffff'); poly(c,[(-114,-136),(114,-136),(104,-50),(-104,-50)],'#3b82f6',0); text(c,txt,0,-68,'big',66,'#ffffff'); c.drawPath(path([(-120,-180),(120,-180),(98,0),(-98,0)],True),line(INK,10))
def barge(c,x,y,s=1.,t=0,face='X',parlor=True):
    """concrete barge, x,y = waterline"""
    with at(c,x,y+8*math.sin(t*2),s,1.2*math.sin(t*1.5)):
        if parlor:
            cone(c,0,-170,1.15,3*math.sin(t*3),face=face); box(c,-250,-290,500,170,'#fff6e6',6); [box(c,q-55,-235,110,115,'#5f88a8',6,8) for q in(-150,150)]
            box(c,-66,-235,132,115,'#8a5a34',6,8)
            for k in range(10): c.drawPath(path([(-280+k*56,-300),(-224+k*56,-300),(-224+k*56,-250),(-252+k*56,-226),(-280+k*56,-250)],True,False),fill('#e2392f' if k%2 else '#ffffff')); c.drawPath(path([(-280+k*56,-300),(-224+k*56,-300),(-224+k*56,-250),(-252+k*56,-226),(-280+k*56,-250)],True),line(INK,7))
        poly(c,[(-400,-126),(400,-126),(350,70),(-350,70)],'#a9adb3',12)
        for k in range(26): c.drawCircle(-330+(k*137)%660,-100+(k*53)%140,3+k%5,fill('#6f747c',.8))
        curve(c,[(-290,-120),(-265,-70),(-285,-40),(-250,-5)],6,'#6f747c'); c.drawLine(-400,-126,400,-126,line('#d6d9de',8))
def bill(c,x,y,s=1.,rot=0):
    with at(c,x,y,s,rot): box(c,-76,-40,152,80,'#8fd19a',8,8); c.drawCircle(0,0,27,fill('#d9f5dd')); text(c,'$',0,19,'big',52,'#2c6b3a')
def sky(c,t,cols=('#3fa9e0','#a5e0f0','#fff0cf'),y=1080,sun=(870,600,80)): land(c,t,cols,('#2f8fc0','#15507f'),y,sun)
def deck(c,y=1450,co='#c9955a'):
    c.drawRect(skia.Rect.MakeLTRB(-400,y,W+400,H+400),fill(co)); c.drawLine(-400,y,W+400,y,line(INK,11)); [c.drawLine(k*170-60,y,k*230-220,H+400,line('#8a5a30',7)) for k in range(-3,10)]
def rail(c,y,h=170,co='#ffffff'):
    for q in(0,.5): c.drawLine(-400,y-h*(1-q),W+400,y-h*(1-q),line(INK,20)); c.drawLine(-400,y-h*(1-q),W+400,y-h*(1-q),line(co,8))
    for k in range(-1,6): c.drawLine(k*230,y,k*230,y-h,line(INK,24)); c.drawLine(k*230,y,k*230,y-h,line(co,11))
def warship(c,x,y,s=1.,t=0,co='#8794a6',num='45'):
    with at(c,x,y+6*math.sin(t*1.7),s):
        box(c,-130,-330,230,190,co,8); box(c,-80,-450,130,130,co,8); c.drawLine(-15,-450,-15,-600,line(INK,12)); [circ(c,-85+k*68,-250,22,'#d8f0fa',7) for k in range(3)]; box(c,130,-300,80,170,mix(co,'#1b1420',.25),8)
        box(c,-300,-220,110,80,co,14); c.drawLine(-300,-185,-410,-215,line(INK,24)); poly(c,[(-480,-150),(440,-150),(400,70),(-380,70)],co,12); text(c,num,290,20,'big',120,'#ffffff')
def carrier(c,x,y,s=1.):
    with at(c,x,y,s): box(c,120,-300,120,190,'#76849a',6); c.drawLine(180,-300,180,-400,line(INK,12)); poly(c,[(-520,-120),(520,-120),(440,60),(-420,60)],'#76849a',12); box(c,-540,-136,1080,34,'#4d596c',4); [poly(c,[(q-60,-136),(q-10,-190),(q+60,-136)],'#2f5aa8',7) for q in(-380,-220,-60)]
def heart(c,x,y,s,co='#ff4f7b'):
    with at(c,x,y,s): p=skia.Path(); p.moveTo(0,44); p.cubicTo(-80,-10,-44,-66,0,-26); p.cubicTo(44,-66,80,-10,0,44); c.drawPath(p,fill(co)); c.drawPath(p,line(INK,7))
def bottle(c,x,y,s=1.,rot=0):
    with at(c,x,y,s,rot): blob(c,[(-36,0),(-38,-100),(-14,-142),(-14,-200),(14,-200),(14,-142),(38,-100),(36,0)],'#4f9a55',9); box(c,-34,-86,68,50,'#fff6e6',4,6); text(c,'XX',0,-48,'big',36,INK); box(c,-16,-222,32,28,'#b98a4e',4,7)
# ---- shots
def s0(c,t,u,m):
    cam(c,1.03+.05*prog(t,0,3.4)); sky(c,t); barge(c,665,1195,.92,t,'D'); waves(c,t,1210); deck(c,1590)
    d=w('million')-.1
    for k in range(9):
        q=(t*.55+k/9)%1; f=1.4 if t>d else 1.; bill(c,lerp(330,650,q),lerp(1390,980,q)-230*math.sin(q*math.pi),(.55+.25*f)*(1-.5*q),q*400+k*40) if k<(9 if t>d else 4) else 0
    me(c,235,1730,1.45,t,m,look=(.8,-.5),lh=(-80,50),rh=(135,-70+wave_(t)),mood=.7,smile=.7,blink=t>.5); tag(c,'$1,000,000',285,170,-1,t,'#8dffb0'); tag(c,'ICE CREAM SHIP',435,108,-1,t,INK,'#fff6e6',rot=2)
def s1(c,t,u,m):
    b=w('banned')-.1; f=w('Sailors')-.12
    if t<f:
        sky(c,t,y=1130); waves(c,t,1130,amp=9); deck(c,1430); rail(c,1430); k=prog(t,b,b+.9)
        sailor(c,560,1500,1.0,t,look=(.7,.2) if t>b else (-.2,0),mood=1 if t>b else 0,smile=-.9 if t>b else .8,lh=(-50,-90) if t>b else (-60,50),rh=(60,-90) if t>b else (60,40),seed=3)
        for j in range(5): q=clamp(k*1.5-j*.1); bottle(c,700+j*62+q*260,1450+(j%2)*34-900*q+1000*q*q,.95,q*420+j*3)
        me(c,250,1740,1.45,t,m,look=(.8,.1) if t<b else (.8,-.5),lh=(-90,50),rh=(125,-10) if t<b else (120,-110),mood=-.3 if t<b else 1,smile=.4 if t<b else -.8)
        tag(c,'1914',300,190,A[1]+.1,t,'#ffffff'); tag(c,'NO MORE BOOZE',445,112,b,t,'#ffffff','#e2392f',rot=2)
    else:
        burst(c,t,'#ff8fb8','#e0527f',540,900); k=pop(t,f+.1,.35); ground(c,1480,('#ffc2d6','#e88aac')); cone(c,540,1115+10*math.sin(t*4),1.4*k,5*math.sin(t*5),face='D')
        for j in range(8): q=(t*.6+j*.31)%1; heart(c,90+(j*283)%900,1400-900*q,.6+.5*(j%3)/2*(1-q)+.2)
        sailor(c,170,1560,1.1,t,look=(.8,-.5),lh=(-40,40),rh=(80,-90),smile=1.1,seed=2); sailor(c,910,1560,1.1,t+1,look=(-.8,-.5),lh=(-80,-90),rh=(40,40),smile=1.1,seed=5)
        me(c,540,1850,1.4,t,m,look=(0,-.8),lh=(-120,-80+wave_(t,9)),rh=(120,-80-wave_(t,9)),mood=.6,smile=1); tag(c,'TRUE LOVE',300,180,f+.1,t,'#ffffff')
def s2(c,t,u,m):
    n=w('had')+.04; tr=w('Tragic')-.1
    if t>tr: cam(c,lerp(1,1.42,out(prog(t,tr,tr+.22))),lerp(540,390,out(prog(t,tr,tr+.22))),lerp(960,1130,out(prog(t,tr,tr+.22))))
    sad=smooth(prog(t,tr,tr+.2)); sky(c,t,(mix('#3fa9e0','#4b5870',sad),mix('#a5e0f0','#8a94a8',sad),mix('#fff0cf','#b9bfcc',sad)),1130,None if sad>.5 else (170,600,80)); warship(c,730,1200,.95,t)
    for j,x in enumerate((560,900)): 
        if t<tr: sailor(c,x,1075,.5,t+j,look=(-.8,.4),lh=(-60,-40),rh=(70,-30),smile=1.2,seed=j+3); cone(c,x+52,1000,.36,8)
    waves(c,t,1200,amp=12); by=10*math.sin(t*2.6)
    with at(c,0,by):
        me(c,330,1640,1.4,t,m,look=(.8,-.4) if t<n else (.7,.1) if t<tr else (0,.1),lh=(-90,40),rh=(120,-40),mood=.3 if t<n else 1,smile=.3 if t<n else -.9); hx=330+1.4*150; cone(c,hx+4,1385,.8,6,scoops=0)
        if t>n and t<tr: c.drawLine(hx-22,1215,hx-62,1165,line('#ffffff',12)); c.drawLine(hx+20,1205,hx+20,1145,line('#ffffff',12)); c.drawLine(hx+56,1215,hx+100,1170,line('#ffffff',12))
        if t>tr:
            for q in(-1,1):
                for j in range(4): z=((t-tr)*1.8+j*.25)%1; c.drawOval(skia.Rect.MakeXYWH(330+q*(62+110*z)-12,1170+240*z*z-70*z*(1-z),24,34),fill('#5cc4ff')); c.drawOval(skia.Rect.MakeXYWH(330+q*(62+110*z)-12,1170+240*z*z-70*z*(1-z),24,34),line(INK,5))
        blob(c,[(20,1590),(330,1625),(640,1590),(660,1570),(560,1790),(110,1790),(0,1570)],'#d6452e',12); box(c,120,1670,330,86,'#fff6e6',10,8); text(c,'SMALL SHIP',285,1738,'big',66,INK)
    waves(c,t+2,1770,amp=12)
    if t<tr: tag(c,'BIG SHIP: ICE CREAM',290,112,A[2]+.1,t,'#ffffff'); tag(c,'SMALL SHIP: NOPE',430,112,n,t,'#ffffff','#e2392f',rot=2)
    else: tag(c,'TRAGIC',310,220,tr,t,'#8fd8ff')
def s3(c,t,u,m):
    k=w('Made')-.1; e=w('With')-.1
    if t<k:
        sky(c,t,y=1080); x=lerp(1500,640,out(prog(t,A[3],w('barge')))); barge(c,x,1210,1.05,t,parlor=False); waves(c,t,1230); deck(c,1590)
        me(c,240,1740,1.45,t,m,look=(.9,-.2),rh=(130,-90),lh=(-80,50),mood=.8,smile=.9)
        with at(c,x+30,1088+8*math.sin(t*2)): sailor(c,0,0,.8,t,look=(-.6,0),shirt='#7c8450',rh=(80,-110+wave_(t,12,20)),smile=1,seed=4); sign(c,190,-70,['ARMY'],1,size=76)
        tag(c,'ONE GIANT BARGE',290,126,w('giant')-.1,t,'#FFE14D'); tag(c,'BORROWED',430,100,w('borrowed'),t,INK,'#fff6e6',rot=2)
    elif t<e:
        full(c,('#b4b8be','#8d929a')); [c.drawCircle((j*197)%1500-200,(j*331)%2200-100,5+j%9,fill('#6f747c',.6)) for j in range(120)]; [c.drawLine(-400,q,W+400,q,line('#777c85',9)) for q in(680,1330)]; [c.drawLine(q,-400,q,1330,line('#777c85',9)) for q in(-60,1010)]; ground(c,1640,('#c9955a','#8a5a30'))
        h=abs(math.sin((t-k)*11)); x=742-46*h
        if h<.45: [c.drawLine(772+60*math.cos(a),1130+60*math.sin(a),772+120*math.cos(a),1130+120*math.sin(a),line('#ffffff',13)) for a in(-1.2,-.5,.2,.9,1.6)]
        curve(c,[(772,1130),(810,1210),(780,1270),(850,1370)],9); curve(c,[(810,1210),(880,1230),(905,1290)],7)
        me(c,380,1770,1.6,t,m,look=(.9,0),lh=(-90,50),rh=((x-428)/1.6,-28),mood=.9,smile=-.2); tag(c,'SOLID CONCRETE',300,132,k,t,'#ffffff','#5b616b')
    else:
        room(c,t,('#3c4756','#66758a'),('#4a505c','#2c313a'),1450,'tile'); c.drawPath(path([(720,620),(430,1660),(1040,1660)],True),fill('#fff3b0',.25))
        q=skia.Paint(Color=col('#ffffff'),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=11,PathEffect=skia.DashPathEffect.Make([34,26],t*40)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(540,1010,390,390),24,24),q); text(c,'ENGINE',735,1190,'big',96,'#ffffff'); text(c,'GOES HERE',735,1285,'big',72,'#ffffff')
        y=960+40*math.sin(t*5); c.drawLine(890,640,890,y,line('#ffffff',5)); [curve(c,[(890,y),(890+d*44,y-26+j*18),(890+d*64,y+10+j*20)],6) for d in(-1,1) for j in range(3)]; circ(c,890,y,32,'#4a2a5e',7); eyes(c,890,y-2,.42)
        me(c,275,1750,1.5,t,m,look=(.8,-.1),lh=(-110,-50),rh=(110,-50),mood=1,smile=-.7); tag(c,'ENGINE: MISSING',300,130,e,t,'#ffffff','#e2392f')
def s4(c,t,u,m):
    g=w('ten')-.42
    if t<g:
        cx=t*300; sky(c,t,y=1080); barge(c,745,1175,.72,t*1.3,'D'); waves(c,t*1.6+3,1190,amp=20); by=14*math.sin(t*5)
        rp=[(150,1262+by),(300,1250+by),(420,1215+by),(492,1100+8*math.sin(t*2.6))]; curve(c,rp,24); curve(c,rp,11,'#e2c08a'); circ(c,*rp[-1],20,'#c9a227',8)
        with at(c,0,by,1,-2):
            me(c,265,1560,1.4,t,m,look=(-.7,-.1),lh=(-100,-20),rh=(80,28),lean=-9,mood=-.7,smile=.1)
            box(c,420,1340,170,220,'#fff6e6',10); circ(c,505,1430,46,'#a8ecff',9); box(c,640,1290,90,270,'#e2392f',6); box(c,630,1290,110,50,INK,6,0)
            for j in range(5): z=(t*1.1+j/5)%1; circ(c,690+240*z,1270-150*z,24+40*z,'#e9edf5',0)
            blob(c,[(-30,1530),(420,1570),(840,1530),(900,1520),(830,1800),(80,1800),(-60,1520)],'#d6452e',12); [circ(c,150+j*180,1620,38,INK,0) or circ(c,150+j*180,1620,15,'#d6452e',0) for j in range(4)]
        waves(c,t*1.6,1740,amp=20); tag(c,'HEAVE!',310,210,A[4],t,'#FFE14D')
    else:
        room(c,t,('#4fb8b0','#a5e6d8'),('#e8c9d6','#b98aa0'),1430,'tile'); b=5*math.sin(t*40); n=int(10*prog(t,g+.1,w('seven')))
        c.save(); c.translate(708,1120); c.scale(1.14,1.14); c.translate(-710,-1262)
        box(c,500+b,820,420,400,'#eef1f7',30); circ(c,620+b,950,74,'#ffffff',10); an=-math.pi/2+(t-g)*7; c.drawLine(620+b,950,620+b+52*math.cos(an),950+52*math.sin(an),line('#e2392f',12)); text(c,'7 MIN',620+b,1095,'big',62,INK); [circ(c,755+j*58+b,930,21,co if int(t*8+j)%3 else '#ffffff',7) for j,co in enumerate(('#e2392f','#ffd23c','#2f8f5b'))]; text(c,'BRRR',810+b,1060,'big',70,'#3b82f6'); [poly(c,[(560+j*110,820),(600+j*110,760),(640+j*110,820)],[PINK,VAN,MINT][j],8) for j in range(3)]
        poly(c,[(660+b,1220),(760+b,1220),(735+b,1262),(685+b,1262)],'#8a94a3',9)
        c.restore()
        box(c,440,1440,900,60,'#4a505c',20)
        off=((t-g)*420)%260
        for j in range(4): cone(c,450+j*260+off,1440,.8,0,cols=[(PINK,VAN,MINT),(MINT,PINK,VAN),(VAN,MINT,PINK)][(j-int((t-g)*420//260))%3],face=None,scoops=2) if 450+j*260+off>690 else 0
        me(c,235,1750,1.45,t,m,look=(.8,-.3),lh=(-80,-60),rh=(150,-70+30*math.sin(t*12)),mood=.6,smile=1); tag(c,f'{n} GALLONS',290,180,g,t,'#FFE14D'); tag(c,'EVERY 7 MINUTES',435,104,w('every')-.1,t,INK,'#fff6e6',rot=2)
def pilotguy(c,x,y,s,t,**k): guy(c,x,y,s,t,None,shirt='#7c8450',hatfn=pilot,seed=6,**k)
def s5(c,t,u,m):
    p=w('carrier')-.2
    sky(c,t,('#ff9d5c','#ffc98a','#fff0cf'),1080,(860,620,90))
    if t<p:
        waves(c,t,1090); bx=745; by=1390+14*math.sin(t*4); pilotguy(c,bx,by+230,1.15,t,look=(-.8,-.1),lh=(-60,-130+wave_(t,14,18)),rh=(60,-130-wave_(t,14,18)),mood=1,smile=-.5)
        waves(c,t+1,1400,amp=10)
        o=skia.Rect.MakeXYWH(bx-135,by-42,270,92); c.drawArc(o,-20,220,False,line(INK,62)); c.drawArc(o,-20,220,False,line('#ffffff',42)); [c.drawArc(o,a,30,False,skia.Paint(Color=col('#e2392f'),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=42)) for a in(10,75,140)]
        poly(c,[(-400,1640),(560,1640),(470,2300),(-400,2300)],'#8794a6',12); text(c,'45',250,1840,'big',150,'#ffffff'); curve(c,[(372,1240),(500,1330),(620,by+20)],16); curve(c,[(372,1240),(500,1330),(620,by+20)],7,'#e2c08a')
        me(c,265,1650,1.45,t,m,look=(.9,-.1),lh=(80,-10),rh=(82,-10+wave_(t,10,14)),lean=-7,mood=.5); tag(c,'PILOT OVERBOARD',300,126,A[5],t,'#ffffff','#e2392f')
    else:
        carrier(c,560,1080,.8); waves(c,t,1100,amp=9); deck(c,1500,'#8794a6'); k=out(prog(t,p,p+.5)); d=lerp(-60,46,back(prog(t,w('paid')-.1,w('paid')+.4)))-6*math.sin(t*4)*k
        c.drawLine(690,860,690,1560,line(INK,34)); c.drawLine(690,860,690,1560,line('#c9a227',16)); poly(c,[(590,1600),(790,1600),(690,1530)],'#c9a227'); c.drawLine(500,860-d,880,860+d,line(INK,34)); c.drawLine(500,860-d,880,860+d,line('#c9a227',16)); circ(c,690,860,28,'#ffd23c')
        for x,y in((500,860-d),(880,860+d)): c.drawLine(x,y,x-85,y+370,line(INK,8)); c.drawLine(x,y,x+85,y+370,line(INK,8)); blob(c,[(x-115,y+366),(x+115,y+366),(x+60,y+420),(x-60,y+420)],'#c9a227')
        pilotguy(c,500,1226-d,.62,t,look=(.9,0),lh=(-60,30),rh=(80,-60),mood=-.8,smile=-.8)
        if t>w('paid')-.15: tub(c,880,lerp(700,1226+d,prog(t,w('paid')-.15,w('paid')+.08)),.72,'YUM')
        me(c,215,1760,1.45,t,m,look=(.8,-.5),lh=(-80,50),rh=(90,-100),mood=.3,smile=1); tag(c,'FAIR TRADE',300,180,p,t,'#FFE14D'); tag(c,'PILOT = ICE CREAM',440,100,w('paid'),t,INK,'#fff6e6',rot=2)
def s6(c,t,u,m):
    n=w('Nobody')-.1; y=w('knows')+.4; burst(c,t,'#5cc0e8','#2a6fb0',690,1050); r=2.5*math.sin(t*3); ground(c,1400,('#2f6fae','#1b4474')); shadow(c,700,1470,620)
    with at(c,700,1460,pop(t,A[6]-.1,.35),r):
        poly(c,[(-230,-640),(230,-640),(150,-790),(-150,-790)],'#ffffff',12); box(c,-150,-850,300,70,'#e9edf5',6,12); box(c,-230,-640,460,650,'#ffffff',6,12); c.drawRect(skia.Rect.MakeXYWH(-224,-634,448,130),fill('#e2392f')); text(c,'MISSING',0,-525,'big',118,'#ffffff'); text(c,'MILK',0,-685,'big',80,'#3b82f6')
        box(c,-195,-475,390,300,'#a5e0f0',4,8); c.save(); c.clipRect(skia.Rect.MakeXYWH(-191,-471,382,292)); barge(c,0,-225,.33,t,'D'); c.drawRect(skia.Rect.MakeXYWH(-200,-222,400,60),fill('#2f8fc0')); c.restore(); c.drawRect(skia.Rect.MakeXYWH(-195,-475,390,300),line(INK,8)); text(c,'HAVE YOU',0,-105,'big',66,INK); text(c,'SEEN ME?',0,-35,'big',66,INK)
    if t<n: me(c,240,1750,1.45,t,m,look=(.9,-.2),lh=(-80,50),rh=(70,-70),mood=-.5,smile=-.1)
    elif t<y: me(c,240,1750,1.45,t,m,look=(0,-.4),lh=(-90,-70),rh=(90,-70),mood=1,smile=-.6,sq=.97)
    else: me(c,240,1750,1.45,t,m,look=(.4,0),lh=(-70,50),rh=(95,-90),mood=.4,smile=1); cone(c,240+1.45*125,1345,.6*pop(t,y,.2),8)
    tag(c,'WHERE DID IT GO?' if t<n else 'NOBODY KNOWS',300,128 if t<n else 160,A[6] if t<n else n,t,'#ffffff')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6])
if __name__=='__main__': cli('ice_cream_navy',draw,X.dur)
