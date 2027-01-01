from stickman.kit import *
X=T('sushi_impostor'); w=X.word; A=[l[0] for l in X.lines]
LUMP=[(-150,0),(-176,-50),(-130,-110),(-120,-170),(-50,-190),(-16,-262),(34,-232),(60,-176),(122,-160),(130,-100),(176,-46),(150,0),(0,14)]
def brows(c,x,y,s,mood=-1):
    [c.drawLine(x+e*50*s,y-mood*-9*s,x+e*14*s,y-mood*9*s,line(INK,11*s)) for e in(-1,1)]
def lump(c,x,y,s=1.,t=0,face=None,look=0,mood=None,rot=0,shades=False,stache=False,co='#8cc63f'):
    """the green stuff, x,y = bottom centre"""
    with at(c,x,y,s,rot):
        blob(c,[(a+3*math.sin(t*5+k),b) for k,(a,b) in enumerate(LUMP)],co,13); [curve(c,p,8,mix(co,'#ffffff',.45)) for p in([(-96,-120),(-60,-150),(-20,-146)],[(-20,-216),(4,-226),(24,-210)],[(40,-120),(80,-130),(104,-112)])]
        if face is not None:
            eyes(c,0,-96,1.35,look); mood is not None and brows(c,0,-134,1.3,mood); mouth(c,0,-40,70,np.array(MS[face]),.7,8,INK)
        if shades: box(c,-84,-124,74,48,INK,14,6); box(c,10,-124,74,48,INK,14,6); c.drawLine(-14,-106,14,-106,line(INK,12)); [c.drawLine(q-62,-114,q-44,-92,line('#ffffff',6,.7)) for q in(0,94)]
        if stache: blob(c,[(0,-62),(-34,-74),(-84,-50),(-60,-34),(0,-46),(60,-34),(84,-50),(34,-74)],INK,0)
def mystery(c,x,y,s,t,rot=0,q=True,eye=None):
    with hidden(c): lump(c,x,y,s,t,rot=rot)
    if q: text(c,'?',x,y-34*s,'big',170*s,'#FFE14D')
    if eye is not None: [oval(c,x+e*40*s,y-84*s,18*s,max(3,18*s*eye),'#FFE14D',0) for e in(-1,1)]
def nigiri(c,x,y,s=1.,t=0,face='X',look=0,up=0.,rot=0):
    with at(c,x,y,s,rot):
        if up: [(curve(c,[(q*170,-70),(q*(215),-100),(q*(205+8*math.sin(t*16)),-100-130*up)],15),circ(c,q*(205+8*math.sin(t*16)),-112-130*up,22,SKIN,8)) for q in(-1,1)]
        blob(c,[(-170,0),(-190,-60),(-150,-120),(150,-120),(190,-60),(170,0)],'#ffffff',12); [c.drawOval(skia.Rect.MakeXYWH(a,b,26,13),fill('#dcd8cf')) for a,b in((-140,-34),(-96,-20),(104,-28),(130,-60),(-150,-70),(66,-16))]
        p=[(-216,-96),(-196,-176),(-60,-206),(100,-196),(206,-160),(222,-90),(150,-106),(0,-122),(-150,-104)]; blob(c,p,'#ff8a4a',12); [curve(c,[(k*62-20,-188+abs(k)*6),(k*62+6,-160),(k*62-4,-126+abs(k)*3)],9,'#ffd0ae') for k in(-2,-1,0,1,2)]
        eyes(c,0,-76,1.2,look); mouth(c,0,-32,56,np.array(MS[face]),.7,7,INK)
def onigiri(c,x,y,s=1.,t=0,face='X',look=0,up=0.):
    with at(c,x,y,s):
        if up: [(curve(c,[(q*110,-70),(q*168,-100),(q*(160+8*math.sin(t*16+2)),-100-120*up)],15),circ(c,q*(160+8*math.sin(t*16+2)),-112-120*up,22,SKIN,8)) for q in(-1,1)]
        blob(c,[(-150,0),(-168,-50),(-60,-230),(0,-262),(60,-230),(168,-50),(150,0),(0,10)],'#ffffff',12); box(c,-52,-60,104,66,'#24382f',6,9); [c.drawOval(skia.Rect.MakeXYWH(a,b,24,12),fill('#dcd8cf')) for a,b in((-110,-50),(84,-46),(-20,-214),(60,-170))]
        eyes(c,0,-144,1.2,look); mouth(c,0,-96,56,np.array(MS[face]),.7,7,INK)
def root(c,x,y,s=1.,t=0,face='X',look=0,mood=None,rot=0,arms=None,smile=.8,leaf=True):
    """horseradish"""
    with at(c,x,y,s,rot):
        if leaf: [blob(c,[(q*16-10,-380),(q*60-30,-500),(q*84,-590+abs(q)*40),(q*60+34,-490),(q*16+10,-380)],'#5fae45',9) for q in(-1,1,0)]
        for q in(-1,1): curve(c,[(q*28,-20),(q*32,16)],13)
        if arms: [(curve(c,[(q*80,-200),(q*80+h[0]*.55+q*14,-190+h[1]*.4),(q*80+h[0],-200+h[1])],15),circ(c,q*80+h[0],-200+h[1],20,SKIN,8)) for q,h in zip((-1,1),arms) if h]
        blob(c,[(0,10),(-56,-20),(-76,-130),(-108,-250),(-92,-370),(-40,-400),(40,-400),(92,-370),(108,-250),(76,-130),(56,-20)],'#f0dfb8',13); [curve(c,p,7,'#b89a62') for p in([(-84,-330),(-50,-322),(-26,-332)],[(30,-60),(50,-66),(62,-62)],[(-66,-110),(-40,-100),(-20,-108)],[(50,-346),(74,-340),(90,-348)])]
        eyes(c,0,-270,1.5,look); mood is not None and brows(c,0,-312,1.4,mood); mouth(c,0,-196,76,np.array(MS[face]),smile,8,INK)
def plant(c,x,y,s=1.,t=0,face='X',rot=0,shades=True,crown_=False,leaf=True,mood=None,cut=0.):
    """the real one: knobbly green stem with heart leaves"""
    with at(c,x,y,s,rot):
        if leaf:
            for k,(a,b,r) in enumerate(((-130,-470,-28),(0,-540,0),(130,-470,28))):
                curve(c,[(0,-350),(a*.5,-420),(a,b+40)],11,'#3f8a3c')
                with at(c,a,b,1,r+5*math.sin(t*2+k)): blob(c,[(0,50),(-70,10),(-74,-50),(-36,-72),(0,-44),(36,-72),(74,-50),(70,10)],'#4fa84a',10); c.drawLine(0,34,0,-30,line('#2f7a36',6))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-400,-700,400,30-380*cut))
        for q in range(7): poly(c,[((-1)**q*76,-30-q*48),((-1)**q*104,-44-q*48),((-1)**q*78,-66-q*48)],'#7cab4a',8)
        blob(c,[(0,10),(-62,0),(-84,-90),(-74,-200),(-86,-300),(-50,-366),(50,-366),(86,-300),(74,-200),(84,-90),(62,0)],'#a4cf62',13); [curve(c,[(-70,-44-k*52),(0,-30-k*52),(70,-44-k*52)],6,'#6b9a3c') for k in range(6)]
        c.restore()
        if shades: box(c,-88,-274,80,56,INK,16,6); box(c,8,-274,80,56,INK,16,6); c.drawLine(-14,-254,14,-254,line(INK,13)); [c.drawLine(q-66,-262,q-46,-236,line('#ffffff',7,.7)) for q in(0,96)]
        else: eyes(c,0,-246,1.5); mood is not None and brows(c,0,-290,1.4,mood)
        mouth(c,0,-176,66,np.array(MS[face]),-.5 if face=='X' else .5,8,INK)
        if crown_: 
            with at(c,0,-356,.8,6): crown(c)
def board(c,y=1500): box(c,-200,y,1500,70,'#c98a4e',10); c.drawRect(skia.Rect.MakeLTRB(-400,y+70,W+400,H+400),fill('#7a3f2a')); [c.drawLine(-400,y+150+k*90,W+400,y+150+k*90,line('#5a2a1c',7,.6)) for k in range(5)]
def bar(c,t,a=('#22405e','#4f8a9a')):
    full(c,a); [(c.drawLine(k*260+60,-400,k*260+60,560,line(INK,5)),box(c,k*260+4+6*math.sin(t*2+k),520,112,150,'#e2392f',50),c.drawLine(k*260+16,595,k*260+104,595,line('#8a1a1a',6))) for k in range(-1,5)]
def sticks(c,x,y,s,rot,gap=10):
    with at(c,x,y,s,rot): [(c.save(),c.rotate(q*gap*.5),c.drawLine(0,0,330,0,line(INK,24)),c.drawLine(0,0,330,0,line('#e0a050',11)),c.restore()) for q in(-1,1)]
def s0(c,t,u,m):
    burst(c,t*2.5,'#e2564a','#8a1a3a',690,1280); cam(c,1.02+.07*prog(t,0,1.9),600,1100)
    oval(c,680,1560,470,110,'#2a2f45',14); oval(c,680,1545,420,84,'#3d4666',6)
    nigiri(c,510,1450,.8,t,'C',look=.9); onigiri(c,930,1520,.85,t,'C',look=-.9); mystery(c,715,1610,1.35*(1+.03*math.sin(t*9)),t,5*math.sin(t*6))
    me(c,262,1790,1.4,t,m,look=(.9,.1),lh=(-50,-120),rh=(120,-90+wave_(t,10,16)),mood=1,smile=-.4,blink=False,lean=-3); sticks(c,262+1.4*150,1790-1.4*340+16*math.sin(t*10),.8,-30)
    tag(c,'WHICH ONE IS FAKE?',300,130,-1,t,'#FFE14D'); tag(c,'SUSHI IMPOSTOR',440,104,-1,t,'#ffffff','#e2392f',rot=2)
def stamp(c,x,y,t,t0,s='NOT ME'):
    if t>t0:
        with at(c,x,y,lerp(1.8,1,pop(t,t0,.2)),-10): box(c,-130,-56,260,92,'#ffffff',12,10); text(c,s,0,18,'big',70,'#2f8f5b')
def s1(c,t,u,m):
    sa,ri,bu,no=w('salmon')-.15,w('rice')-.15,w('But')-.05,w('nose')-.2
    if t<bu:
        bar(c,t,('#3a2a5e','#7a5a9a')); board(c,1480)
        for x,on in((540,t<ri),(890,t>ri)): on and c.drawPath(path([(x-60,-400),(x+60,-400),(x+250,1500),(x-250,1500)],True),fill('#fff3b0',.28))
        nigiri(c,540,1484,.82 if t<ri else .74,t,'D' if sa<t<ri else 'X',up=pop(t,sa)*(t>sa)); onigiri(c,900,1484,.85 if t<ri else 1.05,t,'D' if t>ri else 'X',up=pop(t,ri)*(t>ri))
        stamp(c,540,1160,t,sa); stamp(c,880,1030,t,ri); me(c,185,1800,1.25,t,m,look=(.9,-.3),lh=(-50,60),rh=(110,-70),mood=-.6,smile=0)
        tag(c,'THE SALMON?' if t<ri else 'THE RICE?',300,170,A[1] if t<ri else ri,t,'#ffffff')
    else:
        burst(c,t*4,'#ff8a1f','#c21f1f',540,1250); k=prog(t,no-.35,no+.15); cam(c,1.02+.05*k,540,1200); mystery(c,905,1560,.8,t,8*math.sin(t*9),eye=1)
        j=boil(t*4,2,8); me(c,470+j,1990,2.1,t,m,look=(0,.3),lh=(-140,-90),rh=(140,-90),mood=1,smile=-.8,blink=False)
        nx,ny=470+j,1990-2.1*322
        for q in(-1,1):
            with at(c,nx+q*14,ny+10,1,-q*(58+6*math.sin(t*30))): L=(90+230*k)*(1+.12*math.sin(t*40+q)); blob(c,[(-10,0),(10,0),(54*k+14,L*.6),(0,L),(-54*k-14,L*.6)],'#ff5a1f',9); blob(c,[(-5,4),(5,4),(24*k+6,L*.5),(0,L*.74),(-24*k-6,L*.5)],'#ffe14d',0)
        tag(c,'NOSE ON FIRE',300,180,bu,t,'#FFE14D')
def s2(c,t,u,m):
    g=w('green')-.35; n=w('nobody')-.1; p=smooth(prog(t,g,g+.5)); room(c,t,('#4a3a7a','#c07aa8'),('#8d6a4c','#4a2d3a'),y=1470,deco='stripe')
    # dressing table mirror with bulbs
    box(c,440,640,560,720,'#f3c04a',30,13); box(c,490,690,460,620,'#bfe6ef',16,9); [circ(c,x,y,20,'#fff6b0' if int(t*6+x+y)%3 else '#ffffff',6) for x in(465,975) for y in range(700,1360,125)]
    if t<n: mystery(c,720,1600,1.45,t,3*math.sin(t*8),eye=1) if p<=0 else None
    if p>0:
        with hidden(c,True): lump(c,720,1600,1.45,t)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0,1180,W+300,lerp(1190,1640,p))); lump(c,720,1600,1.45,t,shades=t>n,stache=t>n); c.restore()
    if g-.3<t<n:
        with at(c,660,980,1.2,lerp(0,112,smooth(prog(t,g-.25,g)))): poly(c,[(-80,-100),(80,-100),(60,70),(-60,70)],'#d9dde6',11); box(c,-54,-52,108,76,'#4fa83a',8,7); text(c,'DYE',0,8,'big',54,'#ffffff')
        if t>g: blob(c,[(720,1010),(775,1000),(800,1200),(790,1380),(660,1380),(680,1180)],'#8cc63f',10)
    me(c,215,1760,1.35,t,m,look=(.9,-.3),lh=(-60,60),rh=(110,-90) if t<n else (60,-120),mood=.2 if t<n else -.5,smile=.6)
    tag(c,'THE DISGUISE',300,160,A[2],t,'#ffffff') if t<g else tag(c,'GREEN DYE',300,200,g,t,INK,'#a4e05a') if t<n else tag(c,'LOOKS LEGIT',300,180,n,t,'#FFE14D')
def s3(c,t,u,m):
    h=w('horseradish')-.15; cs=w('costume')-.15; b=w('But',1)-.08; burst(c,t*2.5,'#8cc63f' if t<h else '#f3b23c' if t<b else '#7a5ad0','#2f7a3a' if t<h else '#d9602a' if t<b else '#3a2470',700,1200)
    if t<h:
        lump(c,705,1560,1.75,t,'X',look=-.8,mood=.9,rot=3*math.sin(t*16)); tag(c,'THE WASABI!',300,180,A[3],t,'#ffffff')
    else:
        k=pop(t,h,.3); root(c,700,1600,1.5*lerp(.7,1,k),t,'C' if t<cs else 'E',look=-.7,mood=1,arms=((-90,-110),(90,-110)) if t<cs else ((-60,60),(60,60)),smile=-.6,rot=4*math.sin(t*12) if t<cs else 0)
        # the green coat falls off and lies open around its feet
        y=lerp(0,0,k)
        for q in(-1,1):
            with at(c,700+q*lerp(60,205,k),lerp(1560,1640,k),1.25,q*lerp(0,28,k)): blob(c,[(0,10),(-q*60,-10),(-q*30,-120),(q*20,-210),(q*80,-150),(q*112,-60),(q*96,6)],'#8cc63f',12); curve(c,[(-q*52,-20),(-q*30,-116),(q*14,-196)],8,'#d9dde6')
        tag(c,'HORSERADISH',300,170,h,t,'#ffffff','#e2392f') if t<cs else tag(c,'IN A COSTUME',300,160,cs,t,'#FFE14D') if t<b else tag(c,'BUT WHY?',300,220,b,t,'#FFE14D')
    me(c,225,1750,1.4,t,m,look=(.9,-.3) if t<b else (0,0),lh=(-60,60) if t<h else (-60,-110),rh=(105,-60) if t<h else (70,-120),mood=-.5 if t<h else 1,smile=-.2)
def stream(c,t,y):
    for k in range(7):
        yy=y+k*72; c.drawPath(path([(x,yy+12*math.sin(x*.016+t*(4+k*.5)+k*2)) for x in range(-400,W+401,30)],sm=True),line('#dff6ff',10,.75))
def s4(c,t,u,m):
    d=w('diva')-.15; mo=w('mountain')-.35; y_=w('years')-.35; land(c,t,('#4f9ad8','#a8dcf0','#f4f0d8'),('#5ca85a','#2f6d3c'),y=1260,sun=(170,620,70),clouds=2)
    for x,h,co in((180,420,'#7a8ab0'),(880,560,'#8a9ac0')): poly(c,[(x-380,1262),(x,1262-h),(x+380,1262)],co,11); poly(c,[(x-95,1262-h*.75),(x,1262-h),(x+95,1262-h*.75),(x+40,1262-h*.68),(x,1262-h*.76),(x-45,1262-h*.67)],'#ffffff',8)
    c.drawRect(skia.Rect.MakeLTRB(-400,1400,W+400,H+400),fill('#3fa4d8')); c.drawLine(-400,1400,W+400,1400,line(INK,9)); stream(c,t,1450)
    [oval(c,x,1600,r,44,'#9aa0b0',11) for x,r in((560,90),(880,110))]; plant(c,725,1580,1.5,t,'X' if t<d or int(t*5)%2 else 'E',rot=-4+3*math.sin(t*2),crown_=t>d)
    [c.drawPath(path([(725+q*130+14*math.sin(k+t*7),1530+k*26) for k in range(4)],sm=True),line('#ffffff',12)) for q in(-1,1)]
    me(c,215,1770,1.35,t,m,look=(.9,-.5),lh=(-50,60),rh=(105,-90+34*math.sin(t*11)),mood=.8,smile=.1)
    with at(c,215+1.35*140,1770-1.35*335+46*math.sin(t*11),1.0,20+22*math.sin(t*11)): blob(c,[(0,10),(-50,-60),(-46,-130),(0,-160),(46,-130),(50,-60)],'#ffd23c',10); c.drawLine(0,10,0,60,line(INK,14))
    if t>y_: n=1+int((t-y_)*5)%3; tag(c,'FOR YEARS',300,200,y_,t,'#ffffff','#e2392f')
    else: tag(c,'REAL WASABI',300,180,A[4],t,INK,'#a4e05a') if t<d else tag(c,'TOTAL DIVA',300,190,d,t,'#FFE14D') if t<mo-.5 else tag(c,'FRESH WATER ONLY',300,140,mo-.5,t,'#ffffff')
def s5(c,t,u,m):
    k=w('kick')-.2; f=w('fifteen')-.2; bar(c,t,('#7a2f3a','#d98a5a')); board(c,1500); q=prog(t,f-.5,A[6]-.2)
    if t<k:
        box(c,520,1330,420,170,'#d9dde6',20,13); [c.drawCircle(560+i*48,1365+r*40,7,fill('#8a90a0')) for i in range(8) for r in range(3)]; gx=730+70*math.sin(t*15); plant(c,gx,1345,1.15,t,'D',shades=False,mood=1,rot=8*math.sin(t*15)); [circ(c,560+(i*83)%370,1345+((t*300+i*47)%150),11,'#a4cf62',5) for i in range(9)]
        hx,hy=gx-100,1100; tag(c,'GRATE IT',300,210,A[5],t,'#ffffff')
        me(c,215,1780,1.4,t,m,look=(.9,-.2),lh=(-60,60),rh=((hx-215)/1.4-30,(hy-1780)/1.4+248),mood=.1,smile=.8)
    else:
        lump(c,500,1510,1.05*lerp(1,.86,q),t,'D' if q<.5 else 'X',mood=1,co=mix('#a4e05a','#9a9a78',q)); fl=lerp(1,.12,q)
        for i in range(3): h=(150+40*math.sin(t*17+i*2))*fl; blob(c,[(500-70+i*70-26*fl,1262+30*q),(500-70+i*70+26*fl,1262+30*q),(500-70+i*70,1262+30*q-h)],['#ff5a1f','#ffb01f','#ff5a1f'][i],8)
        circ(c,810,1120,205,'#ffffff',18); [c.drawLine(810+180*math.cos(a),1120+180*math.sin(a),810+200*math.cos(a),1120+200*math.sin(a),line(INK,10)) for a in[i*math.pi/6 for i in range(12)]]; an=-90+90*smooth(q*1.7); c.drawArc(skia.Rect.MakeXYWH(650,960,320,320),-90,an+90.01,True,fill('#e2392f',.85)); c.drawLine(810,1120,810+150*math.cos(math.radians(an)),1120+150*math.sin(math.radians(an)),line(INK,17)); circ(c,810,1120,16,INK,0)
        x=150; me(c,190,1800,1.25,t,m,look=(.9,-.4),lh=(-50,-110),rh=(60,-130+wave_(t,18,20)),mood=1,smile=-.6)
        tag(c,'THE KICK FADES',300,150,k,t,'#ffffff') if t<f else tag(c,f'{max(1,round(15*min(1,q*1.7)))} MINUTES',300,190,f,t,'#FFE14D')
def s6(c,t,u,m):
    e=w('expensive')-.2; i=w('impostor',-1)-.35; ws=w('work')-.15
    if t<i:
        burst(c,t*1.5,'#7a5ad0','#33205e',720,1150); box(c,560,1440,340,500,'#f3c04a',10,13); plant(c,730,1445,1.35,t,'X',crown_=True,rot=3*math.sin(t*2)); 
        [c.drawLine(x,1470-130,x,1700,line(INK,22)) for x in(500,960)]; curve(c,[(500,1400),(730,1490),(960,1400)],24,'#e2392f')
        if t>e: [cash(c,(k*193+60)%1080,(k*271+t*700)%1900,.9,k*40+t*70) for k in range(10)]
        me(c,225,1770,1.35,t,m,look=(.9,-.4),lh=(-50,60),rh=(90,-100),mood=1,smile=-.2); tag(c,'RARE',300,230,A[6],t,'#FFE14D') if t<e else tag(c,'AND EXPENSIVE',300,150,e,t,'#ffffff','#2f8f5b')
    else:
        bar(c,t); v=smooth(prog(t,i,i+.55)); x=lerp(1250,690,v); board(c,1560)
        oval(c,690,1590,340,60,'#2a2f45',13)
        st=abs(math.sin(t*12))*26*(1-v); root(c,x,1580-st,1.28,t,'X' if int(t*6)%2 else 'D',look=-.5,rot=5*math.sin(t*9)*(1-v),arms=((-50,70),(84,-120+14*math.sin(t*9))),smile=1)
        with at(c,x,1580-st,1.28): 
            for q in(-1,1): blob(c,[(q*10,-10),(q*70,-4),(q*116,-120),(q*120,-176),(q*60,-168),(q*14,-120)],'#8cc63f',11)
            box(c,20,-112,58,40,'#ffffff',6,6); text(c,'HI',49,-80,'big',32,INK)
        with at(c,x-1.28*130,1580-st-1.28*124,1.1): box(c,-62,0,124,86,'#8a5a34',12,11); c.drawArc(skia.Rect.MakeXYWH(-26,-26,52,52),180,180,False,line(INK,12))
        me(c,215,1790,1.35,t,m,look=(.9,-.4) if t<ws else (.2,0),lh=(-60,-100) if t>ws else (-50,60),rh=(100,-100),mood=.1,smile=1); tag(c,'NEVER LATE',300,190,i,t,'#ffffff') if t<ws else tag(c,'EMPLOYEE OF THE MONTH',300,112,ws,t,'#FFE14D')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6],{0:1740,1:lambda t:1700 if t<w('But')-.05 else 1745,2:1740,3:1740,4:1740,5:1700,6:1745})
if __name__=='__main__': cli('sushi_impostor',draw,X.dur)
