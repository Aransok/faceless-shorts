"""Sets and props for the long 16:9 videos (1920x1080). Run with STICKMAN_WIDE=1. Ground is at y 830, people stand near y 975."""
from stickman.kit import *
G=830 if W==1920 else 1400   # Shorts may borrow the people and props. The wide sets need STICKMAN_WIDE=1
def T_(c,s,y,size,t0,t,co='#ffffff',bg=None,x=960,rot=-2): tag(c,s,max(y,size*1.12+16),size,t0,t,co,bg,x,rot)
def host(c,x,t,m,s=1.12,y=985,**k): me(c,x,y,s,t,m,**k)
def wcam(c,z,x=960,y=540,r=0): c.translate(960,540); c.scale(z,z); c.rotate(r); c.translate(-x,-y)
def wburst(c,t,a,b,x=1250,y=620): burst(c,t,a,b,x,y)
def wroom(c,t,wall=('#5b6a9a','#8a97c2'),fl=('#8d6a4c','#5a3d2a'),y=G,stripe=True):
    full(c,wall)
    if stripe: [c.drawRect(skia.Rect.MakeXYWH(k*120,-400,60,y+400),fill('#ffffff',.05)) for k in range(-4,22)]
    c.drawRect(skia.Rect.MakeXYWH(-400,y-40,W+800,40),fill('#ffffff',.14)); ground(c,y,fl)
def wland(c,t,sky=('#5cb8e8','#bfe6ef','#fff3d0'),gr=('#7cb85a','#3f7d3c'),y=G,sun=(1500,260,90),clouds=5):
    full(c,sky)
    if sun: c.drawCircle(sun[0],sun[1],sun[2]*2.2,skia.Paint(Shader=rad(sun[0],sun[1],sun[2]*2.2,[col('#fff6cf',.7),col('#fff6cf',0)]))); c.drawCircle(*sun,fill('#fff8df'))
    for k in range(clouds):
        x=(k*470+t*14)%(W+500)-250; yy=170+k*97%230
        for dx,r in((-60,34),(0,50),(62,36)): c.drawCircle(x+dx,yy,r,fill('#ffffff',.8))
    blob(c,[(-300,y+30),(200,y-130),(700,y+30)],mix(gr[0],'#ffffff',.2),0); blob(c,[(1100,y+40),(1650,y-170),(2300,y+40)],mix(gr[0],'#ffffff',.14),0); ground(c,y,gr)
def night(c,t,y=G):
    full(c,('#0e1738','#2c3f73','#54699b')); [c.drawCircle((k*197)%W,(k*131)%520,1.5+k%3,fill('#ffffff',.5+.4*math.sin(t*2+k))) for k in range(70)]; circ(c,1640,190,74,'#fff8df',0); circ(c,1610,172,62,'#1a2750',0) if 0 else None
def wstreet(c,t,dark=True,cx=0,y=G,cols=('#d98f5c','#c9715a','#e0b46a','#8fae8a'),lit=.3):
    if dark: night(c,t,y)
    else: full(c,('#7cc4e8','#cfe9ee','#fff0cf'))
    d='#1a2450'
    for k in range(-1,10):
        x=k*262-(cx%262); i=int(k+cx//262); h=[430,520,390,480][i%4]; co=mix(cols[i%4],d,.55 if dark else 0)
        box(c,x,y-h,258,h+20,co,4); poly(c,[(x-12,y-h+6),(x+129,y-h-90),(x+270,y-h+6)],mix('#8a3f35',d,.5 if dark else 0))
        for r in range(2):
            for q in range(2): box(c,x+42+q*108,y-h+60+r*150,68,92,('#ffd873' if (i*7+r*3+q*5)%10<lit*10 else '#22305c') if dark else '#5f88a8',6,8)
        box(c,x+88,y-120,82,140,mix('#5a3a2a',d,.4 if dark else 0),6,8)
    ground(c,y,('#4a4f66','#2e3247') if dark else ('#b9a78c','#8b7a62')); [c.drawOval(skia.Rect.MakeXYWH((k*173-cx)%2200-120,y+26+(k*67)%230,58,16),fill('#000000',.12)) for k in range(36)]
# ---- heads and hats
def nightcap(c,s=1,co='#7fb0e8'):
    b=path([(-80*s,18*s),(-60*s,-50*s),(10*s,-110*s),(110*s,-70*s),(150*s,10*s),(96*s,-20*s),(78*s,18*s)],True,True); c.drawPath(b,fill('#7fb0e8')); c.drawPath(b,line(INK,9)); circ(c,150*s,14*s,20*s,'#ffffff',7); box(c,-88*s,0,176*s,34*s,'#ffffff',14,8)
def bonnet(c,s=1,co=None): blob(c,[(-104*s,60*s),(-112*s,-20*s),(-60*s,-86*s),(20*s,-92*s),(92*s,-50*s),(108*s,20*s),(96*s,70*s),(70*s,8*s),(0,-22*s),(-70*s,8*s)],'#7a5a9a',9); circ(c,-96*s,-34*s,28*s,'#8a6a4a',8)
def laurel(c,s=1,co=None):
    for e in(-1,1): [oval(c,e*(26+k*20)*s,(-40+k*k*7)*s,17*s,10*s,'#6fae5a',6) for k in range(4)]
def grey(c,s=1,co=None): blob(c,[(-92*s,36*s),(-96*s,-20*s),(-50*s,-66*s),(30*s,-70*s),(88*s,-30*s),(92*s,34*s),(60*s,-8*s),(0,-26*s),(-60*s,-8*s)],'#cfd3da',8)
def flatcap(c,s=1,co=None): blob(c,[(-96*s,18*s),(-80*s,-40*s),(0,-66*s),(84*s,-36*s),(140*s,10*s),(120*s,24*s)],'#6b6f7a',9)
def beard(c,x,y,s,co='#e9e4da'):
    with at(c,x,y-349*s,s): blob(c,[(-80,26),(-64,110),(0,166),(64,110),(80,26),(40,70),(0,64),(-40,70)],co,8)
def plato(c,x,y,s,t,**k): k.setdefault('shirt','#ffffff'); me(c,x,y,s,t,None,hatfn=laurel,**k); beard(c,x,y,s)
def mary(c,x,y,s,t,tube=None,**k):
    k.setdefault('shirt','#7a5a9a'); me(c,x,y,s,t,None,hatfn=bonnet,**k)
    if tube is not None:
        with at(c,x+30*s,y-306*s,s,tube): c.drawLine(0,0,330,0,line(INK,34)); c.drawLine(4,0,326,0,line('#d9a25a',18))
def sleeper(c,x,y,s,t,awake=False,cap=True,mood=.3,smile=.2,blanket='#c2504a',look=(0,0),hair=None):
    """bed seen from the side, head left. x,y = floor under the head end"""
    with at(c,x,y,s):
        box(c,-150,-250,40,250,'#7a4a2a',8); box(c,560,-190,40,190,'#7a4a2a',8); box(c,-130,-120,710,70,'#8a5a34',8); box(c,-110,-170,680,60,'#fff6e6',16); box(c,-105,-220,220,80,'#ffffff',36)
        with at(c,10,-262,1,-14 if not awake else 0):
            circ(c,0,0,88,SKIN,10)
            if awake: eyes(c,0,-14,1.75,look[0],look[1]); [c.drawLine(e*36-20,-66-e*mood*8,e*36+20,-66+e*mood*8,line(INK,9)) for e in(-1,1)]
            else: [curve(c,[(e*34-18,-10),(e*34,0),(e*34+18,-10)],9) for e in(-1,1)]
            mouth(c,0,40,64,np.array(MS['D' if awake=='shout' else 'X']),smile,8,INK)
            with at(c,0,-62,1.0,-6): (nightcap if cap else hair or bare)(c,.95)
        br=6*math.sin(t*2.2); blob(c,[(80,-120),(90,-250-br),(200,-290-br),(420,-270-br),(570,-220),(580,-90),(330,-70)],blanket,10)
        if not awake: [text(c,'Z',70+k*60+10*math.sin(t*2+k),-400-k*62,'big',56+k*20,'#ffffff',1,8,INK) for k in range(3)]
def windowed(c,x,y,w,h,glass='#22305c',lw=12):
    box(c,x,y,w,h,glass,8,lw+6); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),line('#fff6e6',lw)); c.drawLine(x+w/2,y,x+w/2,y+h,line('#fff6e6',lw)); c.drawLine(x,y+h/2,x+w,y+h/2,line('#fff6e6',lw)); box(c,x-20,y+h,w+40,24,'#fff6e6',6,7)
def clock(c,x,y,r,hh,mm=0,co='#fff6e6',face=None,ring=0,t=0,bells=True):
    q=8*math.sin(t*50)*ring
    with at(c,x+q,y,r/100,q*.6):
        if bells: [circ(c,e*62,-104,36,'#e2b23e',9) for e in(-1,1)]; [c.drawLine(e*50,86,e*76,122,line(INK,18)) for e in(-1,1)]
        circ(c,0,0,100,co,12); [c.drawLine(78*math.sin(k*math.pi/6),-78*math.cos(k*math.pi/6),90*math.sin(k*math.pi/6),-90*math.cos(k*math.pi/6),line(INK,7)) for k in range(12)]
        if face: eyes(c,0,-20,1.1); mouth(c,0,42,50,np.array(MS[face]),.4,7,INK)
        else: a=(hh%12+mm/60)*math.pi/6; b=mm*math.pi/30; c.drawLine(0,0,46*math.sin(a),-46*math.cos(a),line(INK,13)); c.drawLine(0,0,70*math.sin(b),-70*math.cos(b),line(INK,9)); circ(c,0,0,8,'#e2392f',0)
def rooster(c,x,y,s,t,crow=0.,co='#ffffff',boss=False,flip=1,lid=False):
    with at(c,x,y,1):
        c.scale(s*flip,s); r=-16*crow
        for k,h in enumerate(('#2f8f5b','#3a6fb0','#c23a4a','#e2a02e')): curve(c,[(-90,-150),(-190-k*14,-250+k*30),(-230-k*6,-130+k*44)],38,INK); curve(c,[(-90,-150),(-190-k*14,-250+k*30),(-230-k*6,-130+k*44)],22,h)
        [c.drawLine(q,-60,q+4,0,line('#e2a02e',14)) for q in(-26,26)]; [c.drawLine(q+4,0,q+34,4,line('#e2a02e',12)) for q in(-26,26)]
        blob(c,[(-120,-150),(-60,-70),(50,-60),(100,-130),(80,-230),(0,-200)],co,10); blob(c,[(-70,-160),(0,-190),(30,-130),(-30,-100)],mix(co,'#d9a25a',.35),8)
        with at(c,60,-210,1,r):
            blob(c,[(-46,30),(-30,-90),(10,-140),(60,-120),(66,-60),(46,40)],co,10); blob(c,[(-18,-126),(-20,-170),(6,-146),(16,-184),(34,-150),(56,-172),(56,-118)],'#e2392f',8)
            o=22*crow; poly(c,[(60,-104-o*.4),(118,-88-o),(62,-80)],'#f0b03a',8); poly(c,[(60,-78),(108,-70+o),(56,-60+o*.5)],'#e2a02e',8); blob(c,[(48,-56),(66,-20),(40,-22)],'#e2392f',7)
            if lid: c.drawLine(18,-96,44,-96,line(INK,8))
            else: circ(c,32,-96,15,'#ffffff',6); circ(c,36,-96,6,INK,0)
            if boss:
                with at(c,16,-150,.95): crown(c)
        if boss: poly(c,[(62,-196),(84,-196),(92,-120),(73,-96),(56,-120)],'#c23a4a',7)
def dragon(c,x,y,s,t,burn=0.,gone=0,smoke=True):
    """fire clock: trough along the back, weights on threads. burn 0..1 how far the ember is"""
    with at(c,x,y,s):
        [c.drawLine(q,-40,q-10,70,line(INK,44)) or c.drawLine(q,-40,q-10,66,line('#c9a227',26)) for q in(-260,240)]
        blob(c,[(-420,-130),(-300,-60),(0,-40),(300,-60),(470,-190),(520,-300),(440,-230),(280,-150),(0,-130),(-300,-150)],'#2f8f5b',12); [poly(c,[(q-22,-134),(q,-176),(q+22,-134)],'#e2a02e',7) for q in range(-250,270,74)]
        blob(c,[(-400,-140),(-430,-240),(-540,-270),(-640,-220),(-650,-160),(-560,-130),(-470,-100)],'#2f8f5b',12); circ(c,-520,-226,24,'#ffffff',8); circ(c,-528,-222,10,INK,0); curve(c,[(-630,-170),(-570,-160),(-520,-172)],8); [curve(c,[(-450-k*30,-262),(-420-k*30,-320),(-380-k*30,-330)],14,'#e2a02e') for k in range(2)]; [curve(c,[(-640,-190+k*20),(-710,-200+k*40+8*math.sin(t*4+k)),(-740,-160+k*40)],7,'#c23a4a') for k in range(2)]
        curve(c,[(-360,-118),(-420,-132),(-480,-168)],84,INK); curve(c,[(-352,-116),(-420,-132),(-486,-170)],64,'#2f8f5b')
        box(c,-270,-150,540,26,'#5a3a2a',8,7); ex=lerp(250,-250,burn); c.drawLine(-255,-140,ex,-140,line('#d9a25a',10)); circ(c,ex,-140,11+3*math.sin(t*16),'#ff7a1f',0); circ(c,ex,-140,5,'#fff0a0',0)
        if smoke: [curve(c,[(ex+12*math.sin(t*2+k+j*.8),-170-j*34) for j in range(5)],8,'#dfe6ee') for k in range(1)]
        for k in range(4):
            q=190-k*125
            if k>=gone: c.drawLine(q,-150,q,20+4*math.sin(t*2+k),line('#fff6e6',5)); circ(c,q,34,20,'#aab2c0',7)
        box(c,-300,150,600,24,'#c9ccd6',10,9)
