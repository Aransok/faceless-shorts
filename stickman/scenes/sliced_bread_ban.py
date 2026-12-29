from stickman.kit import *
X=T('sliced_bread_ban'); w=X.word; A=[l[0] for l in X.lines]
CR,CB='#b9702c','#f8e2b2'
# ---- props
def shape():
    p=skia.Path(); p.moveTo(-95,0); p.lineTo(95,0); p.quadTo(112,0,112,-20); p.lineTo(112,-130); p.cubicTo(168,-150,152,-252,70,-246); p.lineTo(-70,-246); p.cubicTo(-152,-252,-168,-150,-112,-130); p.lineTo(-112,-20); p.quadTo(-112,0,-95,0); p.close(); return p
SH=shape()
def slice_(c,x,y,s=1.,rot=0,face=None,t=0,dry=0.,look=0,smile=.8,mood=0,arms=None,legs=False,hatf=None):
    """a slice with a face, x,y = bottom centre. arms = (lh,rh) from the sides"""
    with at(c,x,y,s,rot):
        if legs: [(c.drawLine(q*45,-6,q*(48+6*math.sin(t*9)),64,line(INK,14)),oval(c,q*58,70,30,13,INK,0)) for q in(-1,1)]
        if arms: [(curve(c,[(q*106,-110),(q*112+hx*.6,-90+hy*.3),(q*112+hx,-110+hy)],13),circ(c,q*112+hx,-110+hy,16,SKIN,7)) for q,(hx,hy) in zip((-1,1),arms)]
        c.drawPath(SH,fill(mix(CR,'#6e4524',dry))); c.drawPath(SH,line(INK,10)); c.save(); c.translate(0,-122); c.scale(.83,.84); c.translate(0,122); c.drawPath(SH,fill(mix(CB,'#c9a06a',dry))); c.restore()
        for px,py in((-70,-40),(66,-60),(-50,-205),(40,-35),(84,-190),(0,-215)): c.drawOval(skia.Rect.MakeXYWH(px,py,14,9),fill('#d9b374'))
        if dry>.3: [c.drawPath(path(p),line('#5a3a1c',6,prog(dry,.3,.7))) for p in([(-100,-60),(-66,-76),(-58,-48),(-26,-52)],[(98,-90),(70,-80),(74,-52)],[(24,-232),(14,-212),(34,-196)])]
        if face is not None:
            eyes(c,0,-150,1.25,look,0); [c.drawLine(e*35-20,-190-e*mood*9,e*35+20,-190+e*mood*9,line(INK,9)) for e in(-1,1)]; mouth(c,0,-92,66,np.array(MS[face]),smile,7,INK)
        if hatf: c.translate(0,-240); hatf(c,.9)
def loaf(c,x,y,s=1.,rot=0,cut=False,face=None,n=9,t=0,smile=.9):
    """whole loaf seen from the end, body goes back to the right. cut=True shows the slices"""
    with at(c,x,y,s,rot):
        dx=26
        if not cut: [(c.save(),c.translate(k*dx,-k*9),c.drawPath(SH,line(INK,20)),c.restore()) for k in range(n)]
        for k in range(n-1,-1,-1):
            c.save(); c.translate(k*dx*(1.25 if cut else 1),-k*9); c.drawPath(SH,fill(mix(CR,'#ffd08a',.12+.03*(k%2) if cut else .12)))
            if cut: c.drawPath(SH,line(INK,8))
            c.restore()
        if not cut: [curve(c,[(k*dx*2-20,-262-k*18),(k*dx*2+30,-238-k*18),(k*dx*2+92,-236-k*18)],9,'#f0c27a') for k in range(n//2)]
        c.drawPath(SH,fill(CB if cut else '#cf8a3e')); c.drawPath(SH,line(INK,9))
        if face: eyes(c,0,-150,1.25); mouth(c,0,-92,66,np.array(MS[face]),smile,7,INK)
def knife(c,x,y,s=1.,rot=0,t=0):
    """x,y = the grip, blade goes right"""
    with at(c,x,y,s,rot): blob(c,[(40,-26),(330,-26),(400,0),(330,30),(40,30)],'#dfe6ee',9); [c.drawLine(80+k*24,30,92+k*24,20,line(INK,5)) for k in range(10)]; c.drawLine(80,-8,300,-8,line('#ffffff',8)); box(c,-60,-24,112,50,'#7a4526',14,9); [circ(c,q,1,6,'#e8c98a',0) for q in(-34,0,30)]
def roll(c,x,y,s=1.,rot=0,L=200):
    """wax paper roll, lying, end facing left"""
    with at(c,x,y,s,rot): box(c,-10,-52,L,104,'#ffe9a8',10,9); c.drawRect(skia.Rect.MakeXYWH(52,-36,L-78,72),fill('#3a8fd9')); text(c,'WAX',52+(L-78)/2,26,'big',62); oval(c,0,0,34,52,'#ffffff',9); oval(c,0,0,13,21,'#a8763e',6)
def cell(c,x,y,W_,H_,lift=0.):
    box(c,x-W_/2,y-H_,W_,H_,'#2a2f45',10,16); box(c,x-W_/2+20,y-130,W_-40,130,'#4a5270',6,8)
def bars(c,x,y,W_,H_,lift=0.):
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x-W_/2,y-H_,W_,H_)); c.translate(0,-lift*(H_+20))
    n=5
    for k in range(n): q=x-W_/2+W_*(k+.5)/n; c.drawLine(q,y-H_,q,y,line(INK,30)); c.drawLine(q,y-H_,q,y,line('#aab4c8',14))
    for yy in(y-H_+70,y-70): c.drawLine(x-W_/2,yy,x+W_/2,yy,line(INK,34)); c.drawLine(x-W_/2,yy,x+W_/2,yy,line('#8792aa',18))
    c.restore(); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-W_/2,y-H_,W_,H_),10,10),line(INK,18))
def machine(c,x,y,s,t,run=1.):
    """bread slicer, x,y = bottom centre"""
    with at(c,x,y,s):
        j=6*math.sin(t*46)*run; box(c,-230,-150,460,150,'#4f8a8b',14,12); box(c,-190,-110,150,70,'#fff6e6',8,7); text(c,'SLICER',-115,-60,'big',44,INK); circ(c,60,-74,26,'#5fd38a' if run else '#e2392f',8); circ(c,140,-74,26,'#ffd23c',8)
        loaf(c,-120+50*run*(t*.8%1),-160,.72,0,cut=False,n=9); box(c,-20,-470,200,44,'#3c6c6d',10,10); [c.drawLine(k*30,-430+j*(1 if k%2 else -1),k*30,-160,line(INK,11)) or c.drawLine(k*30,-430+j*(1 if k%2 else -1),k*30,-160,line('#e8eef5',5)) for k in range(6)]; box(c,-30,-168,220,24,'#3c6c6d',6,8)
        if run: [slice_(c,250+k*34,-150,.6,6*math.sin(t*14+k)) for k in range(2)]
def thumb(c,x,y,s,t):
    with at(c,x,y+5*math.sin(t*24),s,3*math.sin(t*19)):
        blob(c,[(-150,0),(-170,-150),(-90,-230),(120,-230),(180,-120),(160,0)],'#f7c9a0',12); blob(c,[(-100,-160),(-112,-420),(-70,-520),(0,-545),(70,-520),(104,-420),(84,-160)],'#f7c9a0',12); c.drawRect(skia.Rect.MakeXYWH(-88,-220,160,90),fill('#f7c9a0'))
        blob(c,[(-54,-430),(-50,-510),(0,-530),(50,-510),(54,-430),(0,-410)],'#ffe6d2',8); [curve(c,[(40,-190+k*56),(120,-196+k*56),(165,-176+k*56)],9) for k in range(3)]
        eyes(c,-4,-345,1.45,-.8,.2); [c.drawLine(e*42-24,-398-e*12,e*42+18,-398+e*12,line(INK,10)) for e in(-1,1)]; mouth(c,-4,-262,80,np.array(MS['B']),-.9,8,INK)
        for k in range(3): u=(t*1.3+k/3)%1; q=(-1,1,1)[k]; blob(c,[(q*(120+60*u),-470+190*u),(q*(120+60*u)-14,-436+190*u),(q*(120+60*u)+14,-436+190*u)],'#7cc4ff',6)
def bun(c,s=1,co=None):
    with at(c,0,0,s): circ(c,0,-88,42,'#a8482a',9); blob(c,[(-100,84),(-112,10),(-70,-62),(0,-74),(70,-62),(112,10),(100,84),(80,20),(40,-8),(-30,-4),(-78,24)],'#a8482a',9)
def kid(co):
    def f(c,s=1,_=None):
        with at(c,0,0,s): blob(c,[(-94,40),(-96,-20),(-60,-66),(-20,-60),(0,-92),(24,-60),(64,-64),(96,-20),(94,40),(50,0),(-40,2)],co,9)
    return f
def mom(c,x,y,s,t,**k): me(c,x,y,s,t,None,shirt='#d9588a',hatfn=bun,**k)
def boss(c,x,y,s,t,**k): me(c,x,y,s,t,None,shirt='#39415e',hatfn=tophat,**k)
def window(c,x,y,night=False): box(c,x-130,y-150,260,300,'#1a2450' if night else '#9fdcf5',8,14); night and circ(c,x+50,y-70,34,'#fff8df',0); c.drawLine(x,y-150,x,y+150,line(INK,10)); c.drawLine(x-130,y,x+130,y,line(INK,10))
def table(c,y=1420,co='#c98a4a'): box(c,-400,y,W+800,54,co,4,11); c.drawRect(skia.Rect.MakeLTRB(-400,y+54,W+400,H+400),fill(mix(co,'#3a2010',.45))); [c.drawLine(k*180,y+60,k*180,H+300,line(INK,6,.35)) for k in range(-2,9)]
def crumbs(c,x,y,t,n=12): [circ(c,x+((k*.618)%1-.5)*230*(1+u),y-60*math.sin(u*3.1)+130*u*u,9,CB,4) for k in range(n) for u in[(t*1.9+k/n)%1]]
# ---- shots
def s0(c,t,u,m):
    n=w('Not')-.1; j=w('Just')-.1
    if n<t<j:
        burst(c,t,'#7fcf8a','#2f8f5b',720,1250); box(c,480,1480,480,400,'#fff6e6',10,12); loaf(c,660,1480,1.35*pop(t,n,.2),0,face='D',t=t); oval(c,660,1085-10*math.sin(t*6),110,24,'#ffd23c',9) if t>n+.15 else 0
        me(c,240,1700,1.4,t,m,look=(.9,-.1),rh=(130,-70),lh=(-80,50),mood=.4,smile=.7); tag(c,'BREAD',290,180,n,t,'#ffffff'); tag(c,'LEGAL',440,120,n+.1,t,'#ffffff','#2f8f5b',rot=2); return
    z=1.04+.04*prog(t,0,2) if t<n else lerp(1.05,1.13,out(prog(t,j,j+.3))); cam(c,z,540,1060 if t<n else 1090); full(c,('#ffb52e','#e2592f')); [c.drawRect(skia.Rect.MakeXYWH(k*120,-400,60,2700),fill('#ffffff',.07)) for k in range(-4,14)]; ground(c,1480,('#8a4a3a','#5a2a24'))
    cell(c,715,1640,520,860); q=9*math.sin(t*20) if t>j else 0; slice_(c,715+q,1510,1.52,2*math.sin(t*3),'C' if t>j else 'X',t,look=-.6,smile=-.9,mood=1,arms=((-6,-40),(6,-40))); bars(c,715,1640,520,860)
    me(c,225,1700,1.42,t,m,look=(.9,-.1),rh=(100,-90+wave_(t)),lh=(-70,50),mood=.8,smile=-.2,blink=t>.4)
    tag(c,'SLICED BREAD',290,158,-1,t,'#ffffff'); tag(c,'BANNED' if t<n else 'ILLEGAL',445,130,-1 if t<n else j,t,'#ffffff','#e2392f',rot=2)
def s1(c,t,u,m):
    b=w('Sliced',1)-.1; p=w('needs')-.15
    if t<b:
        street(c,t,True); [c.drawPath(path([(x,1330),(x+500*math.sin(t*1.2+k*2)-90,-300),(x+500*math.sin(t*1.2+k*2)+90,-300)],True),fill('#fff6c0',.22)) for k,x in enumerate((180,900))]; [plane(c,(200+k*420+u*260)%1400-150,790-k*70,.55,t) for k in range(2)]
        me(c,540,1720,1.6,t,m,look=(.5*math.sin(t*3),-.8),lh=(-100,-40),rh=(100,-40),hatfn=helmet,mood=.9,smile=-.3); tag(c,'1943',300,230,A[1],t,'#FFE14D'); t>w('Wartime')-.1 and tag(c,'WARTIME',450,110,w('Wartime')-.1,t,'#ffffff','#5a6438',rot=2)
    elif t<p:
        d=smooth(prog(t,w('dries')-.1,p-.2)); cam(c,1.1,540,1080); room(c,t,('#f7c55a','#f0925a'),('#a8643c','#6e3a24'),deco='tile'); window(c,790,760); circ(c,840,720,50,'#fff3b0',0); table(c)
        slice_(c,330,1420,1.8*(1-.08*d),-4*d+5*d*math.sin(t*30),'X' if d<.2 else 'D',t,dry=d,look=.4,smile=.9 if d<.2 else -.6,mood=d); d>.3 and crumbs(c,330,1300,t)
        me(c,800,1760,1.4,t,m,look=(-.9,-.2),lh=(-110,-60),rh=(70,50),mood=.8,smile=-.4); tag(c,'FRESH' if d<.35 else 'CRUNCHY',300,170,b if d<.35 else w('out')-.1,t,'#ffffff','#2f8f5b' if d<.35 else '#a8642c')
    else:
        cam(c,1.1,540,1080); room(c,t,('#5fb8b0','#2f8088'),('#a8643c','#6e3a24'),deco='tile'); k=(t>w('needs'))+(t>w('thicker')-.05)+(t>w('wax')-.05)+(t>w('paper',0)-.05); table(c); g=1.5+.07*k; slice_(c,700,1420,g,0,'X',t,look=-.4,smile=.2,mood=.9)
        with at(c,700,1420,g,2*math.sin(t*12)):
            for q in range(k):
                y0=-8-q*22; [poly(c,[(e*128,y0-52),(e*(186+q*6),y0-92),(e*(180+q*6),y0+2),(e*(192+q*6),y0+10),(e*128,y0+0)],'#e6f2e4',8) for e in(-1,1)]; box(c,-134-q*3,y0-62,268+q*6,66,'#f4faf0',12,9); c.drawLine(-100,y0-30,60,y0-42,line('#b9d2bd',6))
        me(c,230,1730,1.4,t,m,look=(.9,0),rh=(140,-20+20*math.sin(t*14)),lh=(-60,30),mood=.3,smile=.5); tag(c,'WAX PAPER',290,160,p,t,'#FFE14D'); k>2 and tag(c,'EXTRA THICK',440,104,w('wax')-.05,t,INK,'#fff6e6',rot=2)
def s2(c,t,u,m):
    g=w('govern')-.15; s=w('stop')-.12
    if t<s:
        cam(c,1.1,540,1080); room(c,t,('#f7b0a0','#f3d9a0'),('#8fa3ad','#66797f'),deco='tile'); box(c,420,790,560,120,'#e2392f',12); text(c,'BAKERY',700,886,'big',96,'#fff6e6'); machine(c,690,1500,1.0,t)
        if t>g: boss(c,lerp(1400,850,out(prog(t,g,g+.45))),1720,1.4,t,look=(-.8,0),lh=(-130,-110+wave_(t,16,16)),rh=(50,50),mood=-1,smile=-.7)
        me(c,220,1700,1.4,t,m,look=(.9,-.1),rh=(120,-10) if t<g else (90,-100),lh=(-60,50) if t<g else (-80,-90),mood=-.1 if t<g else 1,smile=.7 if t<g else -.5); tag(c,'SAVE PAPER' if t<g else 'UH OH',300,165,A[2] if t<g else g+.15,t,'#FFE14D' if t<g else '#ffffff',None if t<g else '#39415e')
    else:
        k=pop(t,s,.18); j=14*(1-prog(t,s,s+.35)); cam(c,1.03,540+boil(t*4,1,j),960+boil(t*4,2,j)); burst(c,t,'#ff6a4a','#a81f2a',700,1050)
        with at(c,800,800,k,2*math.sin(t*5)): c.drawLine(0,0,0,640,line(INK,40)); c.drawLine(0,0,0,640,line('#d9dde6',22)); o=lambda r:[(r*math.cos(math.pi/8+q*math.pi/4),r*math.sin(math.pi/8+q*math.pi/4)) for q in range(8)]; poly(c,o(225),'#ffffff',14); poly(c,o(198),'#e2392f',0); text(c,'STOP',0,58,'big',160)
        boss(c,600,1760,1.4,t,look=(-.4,.2),lh=(-70,50),rh=(115,-60),mood=-1,smile=-.8)
        me(c,220,1700,1.4,t,m,look=(.9,-.5),rh=(70,-110),lh=(-70,-110),mood=1,smile=-.7); tag(c,'NO MORE SLICING',300,122,s+.1,t,'#FFE14D')
def s3(c,t,u,m):
    b=w('Big')-.1; s=w('Sleepy')-.1; n=w('Nervous')-.1
    if t<s:
        cam(c,1.1,540,1080); room(c,t,('#e86a7a','#f2a08a'),deco='stripe'); window(c,860,800); saw=60*math.sin(t*15); me(c,350,1700,1.5,t,m,look=(.8,.4) if t<b else (.8,-.6),lh=(150,40) if t<b else (-90,40),rh=(170+saw*.5,-10) if t<b else (120,-90),mood=.2 if t<b else .9,smile=.2,lean=4 if t<b else 0); table(c)
        if t<b: loaf(c,650,1420,1.2,2*math.sin(t*15),n=9); knife(c,632+saw,1150+34*prog(t,A[3],b),.85,6); crumbs(c,680,1360,t); tag(c,'DO IT YOURSELF',300,130,w('themselves')-.45,t,'#FFE14D')
        else: loaf(c,700,1420,1.0,0,n=8,face='B',smile=-.8); knife(c,560,1120,pop(t,b,.2)*1.4,-50+3*math.sin(t*7)); flash(c,930,690,46*(.6+.4*math.sin(t*14)),2); tag(c,'BIG KNIFE',300,180,b,t,'#ffffff')
    elif t<n:
        room(c,t,('#1c2650','#3f4d86'),('#3a3355','#241f3a')); window(c,840,860,True); nod=14*abs(math.sin(t*3.2)); me(c,340,1700,1.5,t,m,look=(.2,.9),tilt=8+nod,rh=(150,50),lh=(-80,60),mood=1,smile=-.5); table(c,co='#6a5a7a')
        poly(c,[(540,1420),(560,1190),(620,1120),(780,1150),(900,1360),(930,1420)],CR,12); poly(c,[(575,1405),(592,1215),(640,1155),(765,1180),(870,1370),(885,1405)],CB,0); eyes(c,690,1270,1.2); mouth(c,695,1340,60,np.array(MS['B']),-.7,7,INK)
        [text(c,'Z',470+k*70+14*math.sin(t*3+k),900-k*75,'big',70+k*26,'#ffffff',1,10,INK) for k in range(3) if 900-k*75>740]; tag(c,'NAILED IT',300,180,s,t,'#FFE14D')
    else: cam(c,1.08,540,1060); burst(c,t,'#8a6ad9','#4a2f8a',690,1250); thumb(c,690,1720,1.35*lerp(.8,1,pop(t,n,.2)),t); me(c,215,1710,1.35,t,m,look=(.9,-.2),lh=(-50,40),rh=(-10,-60),mood=1,smile=-.6); tag(c,'NERVOUS THUMB',300,130,n,t,'#ffffff')
def s4(c,t,u,m):
    q=w('Twenty')-.12
    if t<q:
        room(c,t,('#4a8fb8','#8fc8d8'),deco='stripe'); mom(c,770,1700,1.42,t,look=(-.6,.8),lh=(-110,30+6*math.sin(t*22)),rh=(80,40),mood=-1,smile=-.8); table(c); [curve(c,[(870+k*40,1030-k*26),(900+k*40,1000-k*26),(890+k*40,965-k*26)],12,'#ffffff') for k in range(2)]
        with at(c,600,1400,1,-5): box(c,-120,-150,230,150,'#ffffff',4,9); [c.drawLine(-95,-122+k*28,lerp(-95,80,prog(t,A[4]+k*.3,A[4]+.3+k*.3)),-122+k*28,line('#39415e',7)) for k in range(4)]; 
        f=w('New')-.1; me(c,235,1730,1.4,t,m,look=(.8,-.1),rh=(110,-60),lh=(-70,50),mood=.4,smile=.3)
        if t>f:
            with at(c,560,770,1.25*pop(t,f),-6+4*math.sin(t*6)): box(c,-250,-110,500,220,'#fff6e6',8,12); c.drawPath(path([(-250,-110),(0,10),(250,-110)]),line(INK,9)); box(c,170,30,60,60,'#e2392f',4,6); text(c,'NEW YORK TIMES',-30,82,'big',54,INK)
        tag(c,'DEAR SIR...',300,170,A[4]+.1,t,'#FFE14D')
    else:
        room(c,t,('#f2a03c','#e2592f'),deco='tile'); k=int(round(22*prog(t,q,w('hurry')))); 
        [me(c,x,1545,.82,t+x,None,seed=x%7,shirt=co,hatfn=kid(h),look=(l,-.6),lh=(-50,-70+wave_(t+x,14,16)),rh=(50,-70-wave_(t+x,14,16)),mood=.3,smile=1) for x,co,h,l in((420,'#4a8a7a','#3a2a20',.4),(715,'#5a6ab8','#d9a23c',-.4))]; mom(c,915,1700,1.25,t,look=(-.9,.3),lh=(-120+50*math.sin(t*34),20),rh=(40,60),mood=-1,smile=-.9); table(c)
        for j in range(k): x=565+j*.6*math.sin(t*5+j*.12); box(c,x-92,1420-(j+1)*25,184,25,CB,10,7); c.drawLine(x-80,1420-j*25-6,x+80,1420-j*25-6,line(CR,6))
        knife(c,740+44*math.sin(t*34),1370,.5,172); me(c,195,1730,1.32,t,m,look=(.9,-.7),rh=(70,-90),lh=(-60,-60),mood=1,smile=-.3); tag(c,f'{k} SLICES',300,190,q,t,'#ffffff'); tag(c,'HURRY!',455,110,w('hurry')-.12,t,'#ffffff','#e2392f',rot=2)
def s5(c,t,u,m):
    b=w('already')-.2
    if t<b:
        room(c,t,('#5a6a8a','#8a9ab8'),('#6a5a4a','#463a30')); box(c,480,900,460,22,'#8a5a34',4,8); box(c,480,1180,460,22,'#8a5a34',4,8); box(c,470,760,22,760,'#8a5a34',4,8); box(c,928,760,22,760,'#8a5a34',4,8); roll(c,640,1128,.95,0,170); [c.drawPath(path([(500+k*8,922),(500+k*60,922+(60 if k==0 else 20))]),line('#ffffff',4,.6)) for k in range(3)]
        boss(c,800,1720,1.25,t,look=(-.8,0),lh=(-100,-50),rh=(100,-50),mood=1,smile=-.4); me(c,270,1710,1.45,t,m,look=(.8,-.3),rh=(130,-70),lh=(-50,60),mood=-.7,smile=-.2); tag(c,'PAPER SHORTAGE?',300,126,A[5],t,'#ffffff')
    else:
        k=u-(b-A[5]); cam(c,1.02+.05*prog(t,b,A[6]),540+boil(t*3,1,3),960); full(c,('#c98a3a','#7a4a24')); 
        for r in range(13): [roll(c,q*250-(120 if r%2 else 0)-60,260+r*112,1,0,236) for q in range(-1,6)]
        for q in range(9): f=prog(t,b+.05+q*.13,b+.6+q*.13); roll(c,520+(q*181)%440,lerp(200,1680-(q%3)*106,f*f),1.1,(q*47+260*(1-f)) if f<1 else (q*23)%24-12,210) if f>0 else 0
        me(c,290,1740,1.5,t,m,look=(.6*math.sin(t*5),-.7),lh=(-90,-100),rh=(90,-100),mood=1,smile=-.3); [roll(c,20+q*210,1800+(q%2)*20,1.2,(q*31)%20-10,220) for q in range(5)]; tag(c,'OOPS',300,210,b,t,'#FFE14D'); tag(c,'MONTHS OF PAPER',455,96,w('months')-.3,t,INK,'#fff6e6',rot=2)
def s6(c,t,u,m):
    a=w('ban',-1)-.1; b=w('Best')-.12
    if t<a:
        full(c,('#7cc4e8','#fff0cf')); ground(c,1480,('#8a4a3a','#5a2a24')); k=smooth(prog(t,A[6]+.1,A[6]+.6)); cell(c,715,1640,520,860); bars(c,715,1640,520,860,k); slice_(c,lerp(715,690,k),lerp(1510,1435,k)-50*abs(math.sin(t*9))*k,1.52,6*math.sin(t*9)*k,'D',t,look=-.5,smile=1,mood=.2,arms=((-30,-90),(30,-90)),legs=True)
        me(c,225,1700,1.42,t,m,look=(.9,-.1),lh=(-70,-90),rh=(80,-100),smile=1,mood=.3); tag(c,'7 WEEKS LATER',300,145,A[6],t,'#ffffff')
    elif t<b:
        room(c,t,('#5fc0a0','#2f8f7a'),deco='tile'); 
        for q in range(3): f=prog(t,w('toast',-1)-.18+q*.06,b+.35); slice_(c,560+q*150,1330-(610-q%2*110)*math.sin(f*math.pi*.62) if f>0 else 1330,.85,(q-1)*16*f,'D',t,look=0,dry=.25,smile=1,arms=((-20,-80),(20,-80)))
        box(c,450,1190,520,270,'#dfe6ee',60,14); box(c,480,1215,460,26,'#8792aa',12,0); c.drawLine(520,1290,520,1390,line('#ffffff',16)); box(c,955,1270,44,70,'#e2392f',10,9); text(c,'THE BAN',710,1380,'big',96,INK); table(c,1460)
        me(c,220,1740,1.4,t,m,look=(.8,-.8),lh=(-70,-60),rh=(90,-100),smile=1,mood=.4); tag(c,'TOAST!',300,210,w('toast',-1)-.12,t,'#FFE14D')
    else:
        burst(c,t,'#ffc93c','#f0702e',690,1200); box(c,470,1490,460,420,'#ffd23c',10,13); text(c,'1',700,1765,'big',190,INK); slice_(c,700,1430,1.25,4*math.sin(t*6),'D',t,look=-.5,smile=1,arms=((-20,-90),(20,-90)),legs=True,hatf=crown)
        [box(c,(k*173+t*60)%1200-60,(k*227+t*420)%1500,22,34,['#e2392f','#3a8fd9','#ffffff','#2f8f5b'][k%4],4,5) for k in range(20) if not (190<(k*227+t*420)%1500<520)]
        me(c,225,1700,1.42,t,m,look=(.9,-.2),rh=(115,-80+wave_(t)),lh=(-70,50),smile=1,mood=.3); tag(c,'BEST THING',290,165,b,t,'#ffffff'); tag(c,'SINCE...',445,125,w('since')-.1,t,'#ffffff','#e2392f',rot=2)
draw=play(X,[s0,s1,s2,s3,s4,s5,s6])
if __name__=='__main__': cli('sliced_bread_ban',draw,X.dur)
