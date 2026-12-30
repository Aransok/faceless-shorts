"""How Did People Wake Up Before Alarm Clocks? First long video, 16:9."""
import sys
from stickman.long.wide import *
from stickman.engine import render
assert W==1920,'run with STICKMAN_WIDE=1'
X=T('alarm_clocks'); w=X.word; L=X.raw
def W_(i,sub,n=0):
    """time of a word inside line i"""
    return [q['s'] for q in X.words if q['line']==i and sub.lower() in q['w'].lower()][n]
PEA='#8fd14a'
def pea(c,t,t0,a,b,d=.35):
    k=prog(t,t0,t0+d)
    if 0<k<1: circ(c,lerp(a[0],b[0],k),lerp(a[1],b[1],k)-60*math.sin(k*math.pi),13,PEA,6)
    if 1<=k and t<t0+d+.25: flash(c,b[0],b[1],60,.7)
def chapter(c,t,u,m,n,title,draw,a,b,size=120):
    wburst(c,t,a,b); draw(); host(c,330,t,m,1.25,1010,look=(.8,-.2),rh=(130,-70),mood=-.1,smile=.6)
    T_(c,f'NUMBER {n}',150,96,L_(n)-.05,t,INK,'#FFE14D'); T_(c,title,300,size,L_(n)+.35,t)
CH={1:6,2:14,3:22,4:30,5:38}
def L_(n): return L[CH[n]][0]
# ---- cold open
def pea_street(c,t,z=1,cx=0,x=960,y=540):
    wcam(c,z,x,y); wstreet(c,t,True,120,lit=.12); box(c,1290,240,300,300,'#8a5a4a',6,10); windowed(c,1330,280,220,210,'#22305c')
def s0(c,t,u,m,j):
    a=W_(0,'And')-.1; p=W_(0,'peas')-.1
    if t<a: wcam(c,1+.03*u); wstreet(c,t,True,0,lit=.1); clock(c,1350,470,200,4,0,ring=0,bells=False); host(c,420,t,m,1.3,1020,look=(.7,-.3),mood=.4,rh=(130,-60)); T_(c,'4:00 AM',170,170,-1,t,'#FFE14D')
    else:
        pea_street(c,t); mary(c,900,985,1.15,t,-34,look=(.8,-.9),rh=(100,-60),mood=-.3); [pea(c,t,p-.5+k*.45,(1230,420),(1400,390)) for k in range(5)]; host(c,330,t,m,1.1,985,look=(.9,-.4),mood=1,smile=-.2); T_(c,'PEAS',170,170,p,t,PEA)
def s1(c,t,u,m,j):
    s=W_(1,'Sixpence')-.1; pea_street(c,t); mary(c,980,985,1.15,t,None,look=(-.6,.1),lh=(-120,-60),smile=.9); host(c,520,t,m,1.1,985,look=(.8,0),rh=(120,-50),mood=.5); t>s and circ(c,770,650-30*math.sin(prog(t,s,s+.5)*math.pi),46,'#cfd6df',9); t>s and text(c,'6d',770,672,'big',54,INK); T_(c,'SHE WORKS FOR YOU',150,110,L[1][0],t); T_(c,'SIXPENCE A WEEK',280,90,s,t,INK,'#FFE14D')
def s2(c,t,u,m,j):
    b=W_(2,"don't")-.2; o=W_(2,'oversleep')-.3; q=W_(2,'lose')-.2
    if t<b: full(c,('#6b7488','#a9adb8')); [box(c,900+k*330,360,300,520,'#8a4a3a',4) or box(c,960+k*330,130,70,240,'#7a3f32',4) or [circ(c,995+k*330+30*math.sin(t+j_)+j_*26,90-j_*46-(t*30)%46,40+j_*10,'#c9ccd6',0) for j_ in range(4)] for k in range(3)]; ground(c,G,('#5a5e6b','#3a3d47')); text(c,'FACTORY',1230,520,'big',120,'#fff6e6',1,10,INK); host(c,400,t,m,1.2,1000,look=(.7,-.3),rh=(120,-60),mood=.6)
    elif t<o: wroom(c,t); sleeper(c,1000,985,1.25,t); host(c,430,t,m,1.15,985,look=(.8,.1),rh=(120,-40)); T_(c,'NO ALARM CLOCK',170,130,b,t,'#ffffff','#e2392f')
    else:
        wroom(c,t,('#f2b35a','#f7d79a')); windowed(c,1500,150,260,270,'#bfe6f2'); circ(c,1630,260,60,'#fff3b0',0); sleeper(c,1000,985,1.25,t,awake=t>q,mood=1,smile=-.8); host(c,430,t,m,1.15,985,look=(.8,.1),rh=(110,-100),lh=(-90,-90),mood=1,smile=-.6); T_(c,'FIRED',170,170,q,t,'#ffffff','#e2392f') if t>q else T_(c,'OOPS',170,170,o,t,'#FFE14D')
def s3(c,t,u,m,j):
    h=W_(3,'So')-.1; wburst(c,t,'#4a7ac0','#223a7a',960,560); k=(t*1.0)
    for i,(hat_,sh) in enumerate(((laurel,'#ffffff'),(tophat,'#7a5a9a'),(flatcap,'#8a6a4a'),(grey,'#4a8a7a'))): me(c,760+i*300,960,1.0,t,None,seed=i,hatfn=hat_,shirt=sh,lh=(-60,-150),rh=(60,-150) if t>h else (70,40),mood=.8,smile=-.5,look=(math.sin(t*2+i)*.7,-.6))
    host(c,330,t,m,1.25,1010,look=(.6,-.3),rh=(120,-70)); T_(c,'NO ALARM CLOCKS',160,120,L[3][0],t) if t<h else T_(c,'SO HOW???',180,190,h,t,'#FFE14D')
def s4(c,t,u,m,j):
    f=W_(4,'fire')-.3; o=W_(4,'one')-.2
    if t<f: wburst(c,t,'#4fb0d9','#1f5f8f'); waterclock(c,1250,960,1.15,t,.5); T_(c,'WATER',180,180,L[4][0]+.3,t,'#bfe6f2')
    elif t<o: wburst(c,t,'#ff9a3c','#a8322a'); dragon(c,1330,880,1.0,t,prog(t,f,o)*.6); T_(c,'FIRE',180,180,f,t,'#FFE14D')
    else: wburst(c,t,'#8a9a5a','#4a5a2a'); cabinet(c,1300,980,1.15,t,ring=1 if t>o+1.4 else 0,face='A'); T_(c,'THE STUBBORN CLOCK',170,130,o+.5,t)
    host(c,360,t,m,1.25,1010,look=(.8,-.2),rh=(130,-60),mood=.2)
def s5(c,t,u,m,j):
    q=W_(5,'Who')-.1; pea_street(c,t); mary(c,1050,985,1.2,t,-20 if t<q else None,look=(.6,-.6) if t<q else (0,-.2),rh=(100,-60) if t<q else (70,40),mood=0 if t<q else .9,smile=.4 if t<q else -.3); host(c,480,t,m,1.15,985,look=(.9,-.2),rh=(130,-70),mood=.8)
    if t>q: text(c,'?',1050,360+14*math.sin(t*5),'big',260,'#FFE14D',1,16,INK); T_(c,'WHO WAKES HER?',130,110,q,t)
# ---- 1 Plato
def waterclock(c,x,y,s,t,level,rush=False,whistle=False):
    with at(c,x,y,s):
        box(c,-240,-560,200,150,'#c98a5a',14,10); c.drawRect(skia.Rect.MakeXYWH(-230,-530+60*level,180,110-60*level),fill('#4fb0e8')); c.drawLine(-140,-410,-140,-380,line(INK,16))
        if not rush: [circ(c,-140,-370+((t*230+k*75)%150),9,'#4fb0e8',4) for k in range(2) if level<1]
        box(c,-250,-220,220,220,'#d9a86a',14,10); h=200*(level if not rush else .15); c.drawRect(skia.Rect.MakeXYWH(-240,-10-h,200,h),fill('#4fb0e8'))
        c.drawPath(path([(-30,-60),(60,-60),(60,-30)]),line(INK,30)); c.drawPath(path([(-30,-60),(60,-60),(60,-30)]),line('#4fb0e8' if rush else '#c98a5a',14))
        box(c,30,-230,200,230,'#c98a5a',14,10); 
        if rush: hh=30+170*min(1,(t*1.4)%1.4); c.drawRect(skia.Rect.MakeXYWH(40,-10-hh,180,hh),fill('#4fb0e8'))
        poly(c,[(110,-230),(110,-330),(90,-350),(170,-350),(150,-330),(150,-230)],'#e2b23e',9)
        if whistle: [curve(c,[(130+k*34*q,-380-abs(k)*4),(130+k*50*q,-450-10*math.sin(t*30+k)),(130+k*62*q,-520)],11,'#ffffff') for k in(1,2) for q in(-1,1)]
def pcol(c,x,h=620): box(c,x-46,G-h,92,h,'#f3ead8',4,9); [c.drawLine(x-24+k*24,G-h+20,x-24+k*24,G-10,line('#cfc3a8',6)) for k in range(3)]; box(c,x-70,G-h-34,140,40,'#fff6e6',5,9)
def athens(c,t,dawn=False):
    wland(c,t,('#f7a86a','#ffd9a0','#fff0cf') if dawn else ('#5cb8e8','#bfe6ef','#fff3d0'),('#d9c79a','#b39a6a'),sun=(1560,560 if dawn else 230,90)); [pcol(c,x,560) for x in(900,1240,1580,1920)]; box(c,820,G-640,1300,56,'#fff6e6',4,9)
def ch1(c,t,u,m,j): chapter(c,t,u,m,1,'THE PHILOSOPHER',lambda: plato(c,1330,1000,1.35,t,look=(-.6,-.1),rh=(70,-150),lh=(-100,-20),smile=.6),'#5aa0d9','#2a4f8f')
def s7(c,t,u,m,j):
    p=W_(7,'Plato')-.1; y=W_(7,'Yes')-.05; athens(c,t); plato(c,1300,985,1.25,t,look=(-.7,0) if t<y else (0,0),rh=(80,-140) if t<y else (100,-60),lh=(-90,50),mood=-.1 if t<y else -.7,smile=.6 if t<y else -.2); host(c,440,t,m,1.15,985,look=(.8,-.1),rh=(130,-60)); T_(c,'ATHENS, 2,400 YEARS AGO',140,96,L[7][0],t) if t<p else T_(c,'PLATO' if t<y else 'YES, THAT PLATO',150,150,p if t<y else y,t,'#FFE14D')
def s8(c,t,u,m,j):
    s=W_(8,'His')-.1; athens(c,t,True); plato(c,840,985,1.15,t,look=(.8,0),rh=(150,-90+wave_(t)),mood=-.6,smile=.5 if t<s else -.8)
    for k in range(3): sleeper(c,1180+k*30,790+k*98,.62,t+k*.5,blanket=['#c2504a','#4a8a7a','#d9a23c'][k],hair=bare,cap=False)
    host(c,330,t,m,1.1,985,look=(.8,0),rh=(110,-40)); T_(c,'LESSON AT SUNRISE' if t<s else 'STUDENTS: ZZZ',140,110,L[8][0] if t<s else s,t,'#ffffff' if t<s else '#FFE14D')
def s9(c,t,u,m,j):
    o=W_(9,'Out')-.1; athens(c,t); waterclock(c,1330,985,1.25,t,.35); plato(c,900,985,1.15,t,look=(.8,-.3),rh=(150,-60),lh=(-90,50),smile=1); host(c,400,t,m,1.15,985,look=(.8,-.1),mood=.4); T_(c,'AN ALARM CLOCK',150,120,L[9][0]+.8,t); T_(c,'MADE OF WATER',280,96,o,t,INK,'#bfe6f2')
def s10(c,t,u,m,j):
    D=[W_(10,'Drip',k)-.05 for k in range(3)]; night(c,t); ground(c,G,('#5a6a8a','#3a4560')); lv=.2+.75*prog(t,L[10][0],L[10][1]); waterclock(c,1250,985,1.35,t,lv); host(c,420,t,m,1.15,985,look=(.8,.1),rh=(110,-20),mood=.2); [text(c,'DRIP',760+k*330,190+(k%2)*70,'big',110*pop(t,D[k]),'#bfe6f2',1,10,INK) for k in range(3) if t>D[k]]
def s11(c,t,u,m,j):
    r=W_(11,'rushes')-.1; p=W_(11,'air')-.1; wburst(c,t,'#4fb0d9','#1f5f8f'); waterclock(c,1250,1010,1.55,t,1,rush=t>r,whistle=False); host(c,360,t,m,1.2,1000,look=(.9,-.1),rh=(130,-60),mood=.6); T_(c,'FULL!',160,150,L[11][0]+.4,t) if t<p else T_(c,'AIR GOES OUT HERE',130,100,p,t,'#FFE14D')
    if t>p: curve(c,[(1130,190),(1290,210),(1400,370)],16,'#FFE14D'); poly(c,[(1366,352),(1430,344),(1410,410)],'#FFE14D',8)
def s12(c,t,u,m,j):
    k=W_(12,'kettle')-.6; th=W_(12,'Thank')-.1; sh=4 if t<th else 0; c.translate(boil(t*4,1,sh),boil(t*4,2,sh)); athens(c,t,True); waterclock(c,960,985,1.1,t,1,True,True)
    for q in range(2): sleeper(c,1300+q*40,840+q*140,.75,t,awake='shout',mood=1,smile=-.8,blanket=['#c2504a','#4a8a7a'][q],hair=bare,cap=False)
    plato(c,640,985,1.1,t,look=(.8,0),lh=(-70,-120),rh=(90,-150),smile=1.2,mood=-.4); host(c,250,t,m,1.1,985,look=(.8,0),lh=(-30,-125),rh=(30,-125),mood=1,smile=-.3); T_(c,'FWEEEEEEEE!',150,170,L[12][0],t) if t<th else T_(c,'THANK YOU, PLATO',150,130,th,t,'#FFE14D')
def s13(c,t,u,m,j):
    l=W_(13,'They')-.1; wland(c,t,y=G,gr=('#a8b85a','#6b7d3a')); box(c,1080,530,560,310,'#c98a5a',6); poly(c,[(1030,540),(1360,350),(1690,540)],'#8a3f35'); box(c,1300,600,130,240,'#5a3a2a',6); windowed(c,1130,590,120,130,'#5f88a8'); host(c,430,t,m,1.2,1000,look=(.8,-.2),rh=(120,-60),mood=.3)
    if t>l:
        with hidden(c): rooster(c,1370,372,.85*pop(t,l,.3),t)
        T_(c,'CHEAPER. LOUDER.',130,110,l,t,'#FFE14D',x=800)
    else: T_(c,'NORMAL PEOPLE',130,120,L[13][0],t)
# ---- 2 rooster
def ch2(c,t,u,m,j): chapter(c,t,u,m,2,'THE ROOSTER',lambda: rooster(c,1330,1000,2.1,t,crow=max(0,math.sin((t-L[14][0])*5))),'#f2a03c','#c2452a')
def farm(c,t,dark=False): wland(c,t,('#1a2450','#5a5a8a','#e08a5a') if dark else ('#7cc4e8','#dff0ea','#fff3d0'),('#8fae5a','#5a7a3a')); [box(c,k*150-60,G-90,26,120,'#a8703f',5,7) for k in range(14)]; box(c,-100,G-66,2200,20,'#a8703f',4,7)
def s15(c,t,u,m,j):
    b=W_(15,'batteries')-.4; n=W_(15,'nobody')-.1; farm(c,t); cr=1 if t>n+.4 and int(t*3)%3 else 0; rooster(c,1290,985,1.7,t,crow=cr); host(c,430,t,m,1.15,985,look=(.8,-.1),rh=(120,-60) if t<n else (30,-125),lh=(-90,50) if t<n else (-30,-125),smile=.6 if t<n else -.4,mood=0 if t<n else .9); T_(c,'PRICE: FREE',150,130,L[15][0]+.1,t,'#8dffb0') if t<b else T_(c,'BATTERIES: 0' if t<n else 'VOLUME: YES',150,130,b if t<n else n,t,'#FFE14D')
def s16(c,t,u,m,j):
    r=W_(16,'Wrong')-.08; farm(c,t); circ(c,1650,300,110,'#fff3b0',8); rooster(c,1250,985,1.6,t,crow=1 if .4<u%1.6<1.1 else 0); host(c,430,t,m,1.15,985,look=(.8,-.3) if t<r else (0,0),rh=(120,-70),mood=0 if t<r else -.5); T_(c,'SUN = COCK-A-DOODLE?',150,104,L[16][0]+.5,t)
    if t>r:
        k=pop(t,r)
        with at(c,1450,600,k): c.drawLine(-260,-260,260,260,line(INK,80)); c.drawLine(260,-260,-260,260,line(INK,80)); c.drawLine(-260,-260,260,260,line('#e2392f',54)); c.drawLine(260,-260,-260,260,line('#e2392f',54))
def s17(c,t,u,m,j):
    n=W_(17,'still')-.2; full(c,('#2a3350','#3f4a6e')); ground(c,G,('#4a5570','#2f3850')); box(c,800,200,1000,640,'#39435f',10,14); [rooster(c,960+k*240,810,.95,t,crow=1 if t>n and (t*2+k*.3)%1.4<.8 else 0,co=['#ffffff','#d9a25a','#c9ccd6','#8a5a3a'][k]) for k in range(4)]; me(c,560,985,1.05,t,None,shirt='#ffffff',hatfn=bare,look=(.8,-.2),rh=(90,-30),mood=.5); box(c,620,700,80,110,'#fff6e6',6,7); host(c,270,t,m,1.1,985,look=(.8,-.1),rh=(110,-50)); T_(c,'NO SUNRISE',130,120,L[17][0]+1.2,t) if t<n else T_(c,'STILL ON TIME',130,130,n,t,'#8dffb0')
def s18(c,t,u,m,j): wburst(c,t,'#7a5ac0','#3f2a7a'); rooster(c,1270,1010,2.2,t); clock(c,1262,755,88,5,(t*20)%60,bells=False,ring=.3,t=t); host(c,400,t,m,1.25,1010,look=(.8,-.2),rh=(130,-60),smile=.7); T_(c,'CLOCK INSIDE',150,140,L[18][0]+.4,t,'#FFE14D')
def s19(c,t,u,m,j):
    b=W_(19,'boss')-.1; o=W_(19,'others')-.1; farm(c,t,True); cr=1 if b+.3<t<o else 0; box(c,830,860,220,110,'#a8703f',8); rooster(c,940,862,1.35,t,crow=cr,boss=True); [rooster(c,1230+k*210,985,.95,t,co=['#d9a25a','#c9ccd6','#8a5a3a'][k],flip=-1,lid=True) for k in range(3)]; host(c,400,t,m,1.15,985,look=(.8,-.2),rh=(120,-60)); T_(c,'BOSS FIRST',150,140,b,t,'#FFE14D') if t<o else T_(c,'WAIT FOR YOUR TURN',150,116,o,t)
def s20(c,t,u,m,j): wroom(c,t,('#4a6a8a','#8ab0c9')); windowed(c,1130,120,520,240,'#ffd9a0'); [rooster(c,x,800,.95,t,crow=1 if (t*2.4+k*.37)%1<.5 else 0,co=q,boss=k==0,flip=f) for k,(x,q,f) in enumerate(((880,'#ffffff',1),(1150,'#d9a25a',1),(1480,'#c9ccd6',-1),(1750,'#8a5a3a',-1)))]; box(c,740,800,1160,56,'#7a4a2a',8); [box(c,q,850,50,200,'#5a3a2a',6) for q in(820,1770)]; [box(c,940+k*300,770,90,34,'#fff6e6',4,6) for k in range(3)]; host(c,380,t,m,1.2,1000,look=(.8,-.1),lh=(-30,-125),rh=(30,-125),mood=1,smile=-.4); T_(c,'MONDAY MEETING',130,120,W_(20,'loud')-.4,t)
def s21(c,t,u,m,j):
    s=W_(21,'set')-.2; d=W_(21,'Sunday')-.9; farm(c,t); rooster(c,1290,985,1.7,t,crow=1 if t>d and int(t*4)%2 else 0); host(c,560,t,m,1.15,985,look=(.8,0),rh=(230,-60) if s<t<d else (110,-40),mood=.6 if t<d else 1,smile=-.3)
    if s<t<d:
        with at(c,1010,560,1,-4): box(c,-150,-70,300,140,'#22303a',14); text(c,'5:30',0,36,'big',110,'#8dffb0')
    T_(c,'SETTINGS: NONE',150,130,s,t) if t<d else T_(c,'SUNDAY, 4:52 AM',150,130,d,t,'#ffffff','#e2392f')
# ---- 3 dragon
def ch3(c,t,u,m,j): chapter(c,t,u,m,3,'THE DRAGON',lambda: dragon(c,1330,850,1.15,t,.2),'#c23a4a','#5e1626')
def hall(c,t): full(c,('#5e1626','#8a2f3a')); [box(c,x,-60,80,G+60,'#a8322a',4,9) for x in(640,1240,1840)]; [box(c,x-90,60,60,90,'#ffb03a',20,8) for x in(980,1560)]; ground(c,G,('#7a4a2a','#4a2a18'))
def s23(c,t,u,m,j): f=W_(23,'incense')-.2; hall(c,t); me(c,1500,985,1.1,t,None,hatfn=grey,shirt='#c9a227',look=(-.8,.2),lh=(-110,-20),smile=.6); box(c,1080,800,240,60,'#5a3a2a',8); [c.drawLine(1140+k*60,800,1140+k*60,600,line('#8a5a34',10)) or circ(c,1140+k*60,600,8,'#ff7a1f',0) or curve(c,[(1140+k*60+14*math.sin(t*2+k+q*.7),590-q*40) for q in range(6)],8,'#dfe6ee') for k in range(3)]; host(c,420,t,m,1.15,985,look=(.8,-.1),rh=(120,-50)); T_(c,'CHINA' if t<f else 'INCENSE',150,140,L[23][0] if t<f else f,t,'#FFE14D')
def s24(c,t,u,m,j):
    q=prog(t,L[24][0]+.3,L[24][1]); hall(c,t); box(c,720,640,1100,90,'#5a3a2a',12); c.drawLine(760,685,1780,685,line('#8a7a6a',22)); c.drawLine(lerp(760,1700,q),685,1780,685,line('#d9a25a',26)); circ(c,lerp(760,1700,q),685,18,'#ff7a1f',0); [curve(c,[(lerp(760,1700,q)+12*math.sin(t*3+k*.7),660-k*34) for k in range(6)],9,'#dfe6ee')]; [text(c,f'{10+k if k<3 else k-2} PM' if k<2 else f'{12 if k==2 else k-2} AM',800+k*230,810,'big',64,'#fff6e6',1,7,INK) for k in range(5)]; host(c,380,t,m,1.15,985,look=(.8,-.1),rh=(130,-40)); T_(c,'SLOW AND STEADY',150,120,L[24][0]+.4,t) if t<W_(24,'So') else T_(c,'= A CLOCK',150,150,W_(24,'clock')-.2,t,'#FFE14D')
def s25(c,t,u,m,j): d=W_(25,'dragon')-.2; wburst(c,t,'#e2a02e','#a8322a'); t>d and dragon(c,1300,880,1.25*pop(t,d,.35),t,.05); t<d and (circ(c,1300,560,130,'#FFE14D',12),box(c,1250,680,100,80,'#c9ccd6',10)); host(c,370,t,m,1.25,1010,look=(.8,-.4),rh=(120,-130),mood=-.2,smile=1); T_(c,'BRILLIANT IDEA' if t<d else 'DRAGON',150,130,L[25][0] if t<d else d,t)
def s26(c,t,u,m,j): a=W_(26,'And')-.1; hall(c,t); dragon(c,1270,800,1.3,t,.0,gone=0 if t>a else 4); host(c,300,t,m,1.1,985,look=(.8,-.1),rh=(120,-60)); T_(c,'INCENSE ON HIS BACK' if t<a else 'WEIGHTS ON THREADS',130,104,L[26][0]+.3 if t<a else a,t)
def s27(c,t,u,m,j):
    g=W_(27,'clang')-.05; q=.05+.12*prog(t,L[27][0],g); hall(c,t); sh=16*max(0,1-(t-g)*2) if t>g else 0; wcam(c,1.25,1330+boil(t*4,1,sh),640+boil(t*4,2,sh)); dragon(c,1270,800,1.3,t,q,gone=1 if t>g-.12 else 0); f=prog(t,g-.12,g+.04); xx=1270+190*1.3
    if t>g-.12: circ(c,xx,lerp(844,975,f*f),26,'#aab2c0',9)
    if g<t<g+.5: flash(c,xx,980,120,1-(t-g))
    c.setMatrix(skia.Matrix()); host(c,250,t,m,1.1,1010,look=(.8,.1),rh=(110,-40),mood=.3 if t<g else 1,smile=.2 if t<g else -.4); T_(c,'CLANG!',180,200,g,t,'#FFE14D')
def s28(c,t,u,m,j):
    a=W_(28,'So')-.1; h=W_(28,'Three')-.1
    if t<a: hall(c,t); [curve(c,[(900+k*330+26*math.sin(t*2+k+q*.8),780-q*70) for q in range(7)],34,['#ff9ec4','#9be3c0','#c9a0f0'][k]) or text(c,['1 AM','2 AM','3 AM'][k],900+k*330,880,'big',80,'#fff6e6',1,8,INK) for k in range(3)]; T_(c,'SMELL THE TIME',150,130,L[28][0]+1,t); host(c,400,t,m,1.15,985,look=(.8,-.3),rh=(110,-60))
    else: wroom(c,t,('#22305c','#3f4d86'),('#3a3355','#241f3a')); [curve(c,[(700+q*90,420+40*math.sin(t*2+q*.9)+k*46) for q in range(6)],26,'#c9a0f0') for k in range(2)]; sleeper(c,1000,985,1.35,t,awake=True,look=(-.6,-.5),smile=.5); host(c,400,t,m,1.15,985,look=(.8,-.1)); T_(c,'SNIFF...' if t<h else "3 O'CLOCK",150,150,a if t<h else h,t,'#FFE14D')
def s29(c,t,u,m,j): wburst(c,t,'#4a8a7a','#1f4f4a'); box(c,820,330,260,480,'#22222c',34,12); text(c,'7:00',950,560,'big',110,'#ffffff'); text(c,'BEEP BEEP',950,660,'big',50,'#c9ccd6'); dragon(c,1600,800,.52,t,.3); text(c,'<',1170,620,'big',200,'#FFE14D',1,14,INK); host(c,400,t,m,1.25,1010,look=(.7,-.1),rh=(120,-40),mood=-.3,smile=-.2); T_(c,'1 POINT FOR THE DRAGON',140,100,W_(29,'cooler')-.2,t)
# ---- 4 Hutchins
def cabinet(c,x,y,s,t,ring=0,face=None,hh=4):
    q=7*math.sin(t*50)*ring
    with at(c,x+q,y,s): box(c,-150,-640,300,640,'#8a5a34',10,12); poly(c,[(-180,-630),(0,-740),(180,-630)],'#7a4a2a',12); box(c,-110,-360,220,310,'#6b4426',8,9); box(c,-80,-330,160,250,'#bfe6ef',6,8); clock(c,0,-490,1.12*100,hh,0,face=face,bells=False); [circ(c,20*math.sin(t*3 if not ring else t*30),-180,34,'#e2b23e',8)]
    if ring: [curve(c,[(x+e*(200+k*44)*s,y-(560-k*20)*s),(x+e*(240+k*52)*s,y-490*s),(x+e*(200+k*44)*s,y-(420+k*20)*s)],13,'#FFE14D') for k in range(2) for e in(-1,1)]
def hutch(c,x,y,s,t,**k): k.setdefault('shirt','#4a6a8a'); me(c,x,y,s,t,None,hatfn=grey,**k)
def shop(c,t,dark=False): wroom(c,t,('#2a3358','#4a5580') if dark else ('#8a9a6a','#c9cf9a'),('#7a5234','#4a3020'))
def ch4(c,t,u,m,j): chapter(c,t,u,m,4,'THE STUBBORN CLOCK',lambda: cabinet(c,1360,1010,1.05,t,0,'A'),'#8a9a5a','#4a5a2a',104)
def s31(c,t,u,m,j): o=W_(31,'rule')-.2; f=W_(31,'four')-.2; shop(c,t); hutch(c,1200,985,1.2,t,look=(0,0),lh=(-80,-40),rh=(80,-40),mood=-.7,smile=-.1); clock(c,1600,420,120,4,0,bells=False); host(c,430,t,m,1.15,985,look=(.8,-.1),rh=(120,-50)); T_(c,'NEW HAMPSHIRE, 1787',130,100,L[31][0],t) if t<o else T_(c,'RULE #1' if t<f else 'RULE #1: 4 AM',130,120,o if t<f else f,t,'#FFE14D')
def s32(c,t,u,m,j): n=W_(32,'likes')-.4; night(c,t); ground(c,G,('#5a7a5a','#33503a')); box(c,1450,380,420,460,'#8a5a4a',6); poly(c,[(1410,390),(1660,210),(1910,390)],'#5a2a24'); hutch(c,1120,985,1.2,t,look=(0,-.6),lh=(-110,-130),rh=(110,-130),smile=1.3,mood=-.1); host(c,480,t,m,1.15,985,look=(.8,0),mood=.9 if t<n else -.2,smile=-.4,rh=(100,20)); T_(c,'BOSS? NOPE.' if t<n else 'JUST LOVES MORNINGS',140,120,L[32][0]+.2 if t<n else n,t)
def s33(c,t,u,m,j): h=W_(33,'hates')-.3; shop(c,t); sleeper(c,1000,985,1.3,t,awake='shout' if t>h else False,mood=-1,smile=-1,hair=grey,cap=False,blanket='#4a6a8a'); clock(c,1640,330,110,5,20,bells=False); host(c,430,t,m,1.15,985,look=(.8,0),mood=.5); T_(c,'5:20 AM' if t<h else 'NOOOOO!',150,160,L[33][0]+.6 if t<h else h,t,'#ffffff','#e2392f' if t>h else None)
def s34(c,t,u,m,j): r=W_(34,'rings')-.25; shop(c,t,True); cabinet(c,1330,985,1.1,t,1 if t>r else 0); hutch(c,900,985,1.1,t,look=(.8,-.4),rh=(110,-20) if t<r else (90,-150),lh=(-80,40) if t<r else (-90,-150),smile=.4 if t<r else 1.3); host(c,380,t,m,1.1,985,look=(.8,-.1),mood=0 if t<r else .9,rh=(100,-40)); T_(c,'DIY',150,150,L[34][0]+.3,t) if t<r else T_(c,'DING! DING! DING!',150,130,r,t,'#FFE14D')
def s35(c,t,u,m,j):
    N=[W_(35,'No',k)-.08 for k in range(3)]; Q=[L[35][0],W_(35,'six')-.4,W_(35,'Sundays')-.5]; i=sum(t>=q for q in Q)-1; wburst(c,t,'#c2504a','#6b1f2a'); cabinet(c,1330,1010,1.15,t,0,'A' if t<N[max(0,i)] else 'C'); host(c,400,t,m,1.25,1010,look=(.8,-.1),rh=(150,-60),mood=.6); T_(c,['5:00?','6:00?','SUNDAY OFF?'][max(0,i)],150,150,Q[max(0,i)],t)
    if t>N[max(0,i)]: text(c,'NO',1330,960,'big',190*pop(t,N[max(0,i)],.15),'#e2392f',1,18,'#ffffff')
def s36(c,t,u,m,j): wburst(c,t,'#22305c','#0e1738'); z=1.15+.25*u; cabinet(c,1200,1010,z,t,1,'A'); host(c,340,t,m,1.25,1010,look=(.8,-.2),mood=1,smile=-.5,lh=(-80,-80),rh=(80,-80)); T_(c,'4:00. FOREVER.',150,150,L[36][0],t,'#FFE14D')
def s37(c,t,u,m,j): a=W_(37,'just')-.3; shop(c,t); cabinet(c,1560,985,.95,t); hutch(c,1140,985,1.2,t,look=(.5,-.1),rh=(140,-40),smile=1.1 if t>a else .1); host(c,430,t,m,1.15,985,look=(.8,0)); T_(c,'MONEY MADE: 0',140,130,L[37][0]+.3,t) if t<a else T_(c,'BUT AWAKE',140,150,a,t,'#8dffb0')
# ---- 5 knocker-ups
def ch5(c,t,u,m,j): wcam(c,1,960,540); pea_street(c,t); mary(c,1020,985,1.2,t,-30,look=(.8,-.8),rh=(100,-60)); [pea(c,t,L[38][0]+1.2+k*.5,(1350,430),(1420,380)) for k in range(4)]; host(c,400,t,m,1.2,1000,look=(.8,-.3),rh=(120,-60)); T_(c,'NUMBER 5',140,96,L[38][0]-.05,t,INK,'#FFE14D'); T_(c,'YOUR WINDOW',270,110,W_(38,'window')-.5,t)
def s39(c,t,u,m,j):
    a=W_(39,'And')-.1; full(c,('#6b7488','#c9b8a0')); [box(c,720+k*300,330+(k%2)*60,280,520,'#8a4a3a',4) or box(c,780+k*300,110+(k%2)*60,70,240,'#7a3f32',4) or [circ(c,815+k*300+q*24+20*math.sin(t+q),80+(k%2)*60-q*44-(t*30)%44,38+q*9,'#aeb2bd',0) for q in range(4)] for k in range(4)]; ground(c,G,('#5a5e6b','#3a3d47')); clock(c,1310,500,100,6,0,bells=False); [me(c,820+((k*170+t*90)%1000),985,.7,t+k,None,seed=k,hatfn=flatcap,shirt=['#6b6f7a','#8a6a4a','#4a6a8a'][k%3],lf=(-38+30*math.sin(t*9+k),0),rf=(38+30*math.sin(t*9+k+3),0)) for k in range(5)]; host(c,400,t,m,1.2,1000,look=(.8,-.2),rh=(120,-60)); T_(c,'BRITAIN, 1800s',140,120,L[39][0],t) if t<a else T_(c,'6:00 MEANS 6:00',140,120,a,t,'#ffffff','#e2392f')
def s40(c,t,u,m,j): b=W_(40,'cheap')-.3; q=W_(40,'trust')-.6; wroom(c,t,('#8a5a7a','#c99ab0')); box(c,960,700,700,60,'#7a4a2a',8); box(c,1000,750,50,240,'#5a3a2a',6); box(c,1570,750,50,240,'#5a3a2a',6); clock(c,1310,560,120,7 if t<q else 3,0 if t<q else int(t*140)%60,face=None,ring=.4 if t>q else 0,t=t); t>b and sign(c,1560,640,['££££'],.8,post=False,size=80); host(c,420,t,m,1.2,1000,look=(.8,-.1),rh=(130,-40),mood=.5,smile=-.2); T_(c,'TOO EXPENSIVE',150,130,b,t) if t<q else T_(c,'ALSO: A LIAR',150,140,q,t,'#ffffff','#e2392f')
def s41(c,t,u,m,j): k=W_(41,'knocker')-.1; r=W_(41,'real')-.3; wburst(c,t,'#3f5aa8','#1a2450'); me(c,1330,1000,1.35,t,None,hatfn=flatcap,shirt='#6b6f7a',look=(-.5,-.1),rh=(120,-120),lh=(-90,40),smile=.8); c.drawLine(1436,900,1616,150,line(INK,28)); c.drawLine(1436,900,1616,150,line('#d9a25a',14)); host(c,380,t,m,1.25,1010,look=(.8,-.1),rh=(130,-60),mood=.4); T_(c,'NEW JOB:',130,96,L[41][0],t,INK,'#fff6e6'); T_(c,'KNOCKER-UP',290,150,k,t,'#FFE14D'); t>r and T_(c,'(REAL NAME)',410,76,r,t)
def s42(c,t,u,m,j):
    tp=W_(42,'tapped')-.1; walk=t<tp; cx=260*(min(t,tp)-L[42][0]); wstreet(c,t,True,cx,lit=.15); box(c,1330,200,320,320,'#8a5a4a',6,10); windowed(c,1370,240,240,230,'#ffd873' if t>tp+.9 else '#22305c'); a=math.sin(t*9)*40 if walk else 0; tap=10*abs(math.sin(t*14)) if t>tp else 40; me(c,1010,985,1.15,t,None,hatfn=flatcap,shirt='#6b6f7a',look=(.8,-.8),rh=(80,-60),lf=(-38+a,0),rf=(38-a,0)); c.drawLine(1100,680,1440-tap,390+tap,line(INK,24)); c.drawLine(1100,680,1440-tap,390+tap,line('#d9a25a',12)); t>tp and [text(c,'TAP',1240+k*130,170-20*(k%2),'big',70*pop(t,tp+k*.22),'#ffffff',1,8,INK) for k in range(3) if t>tp+k*.22]; host(c,400,t,m,1.1,985,look=(.8,-.3),lf=(-38-a,0),rf=(38+a,0))
def s43(c,t,u,m,j):
    r=W_(43,'rattle')-.3; p=W_(43,'And')-.1; q=W_(43,'pea')-.1; pea_street(c,t)
    if t<p: me(c,1040,985,1.15,t,None,hatfn=flatcap,shirt='#6b6f7a',look=(.8,-.6),rh=(110,-130+30*math.sin(t*14))); xx,yy=1220,560+34*math.sin(t*14); (box(c,xx-50,yy-90,130,70,'#c9ccd6',14),c.drawLine(xx,yy-20,xx-20,yy+90,line('#8a5a34',18))) if t<r else (circ(c,xx,yy-60,52,'#e2a02e'),c.drawLine(xx,yy-8,xx-10,yy+90,line('#8a5a34',18))); T_(c,'SOFT HAMMER' if t<r else 'RATTLE',140,130,L[43][0]+.4 if t<r else r,t)
    else: mary(c,1010,985,1.2,t,-32,look=(.8,-.9),rh=(100,-60),mood=-.4); [pea(c,t,q+k*.3,(1330,420),(1410,380)) for k in range(5)]; T_(c,'MARY SMITH' if t<q else 'PEA SHOOTER',140,140,p if t<q else q,t,'#ffffff' if t<q else PEA)
    host(c,430,t,m,1.15,985,look=(.8,-.3),mood=.3)
def s44(c,t,u,m,j): g=W_(44,'dried')-.2; pea_street(c,t,1.3,x=1240,y=460); mary(c,1010,985,1.2,t,-32+3*math.sin(t*6),look=(.8,-.9),rh=(100,-60),mood=-.5); [pea(c,t,g+k*.26,(1330,420),(1410+30*(k%2),370+20*(k%3))) for k in range(8)]; c.setMatrix(skia.Matrix()); host(c,300,t,m,1.15,1010,look=(.8,-.3),rh=(110,-60),smile=.9); T_(c,'3:00 AM',150,150,L[44][0]+.4,t) if t<g else T_(c,'SNIPER',150,170,g,t,PEA)
def s45(c,t,u,m,j):
    a=W_(45,'angry')-.2; night(c,t); box(c,700,40,1300,900,'#7a4a42',4,10); n=int(80*prog(t,L[45][0]+.3,L[45][0]+1.6))
    for r in range(3):
        for k in range(5): x,y=750+k*235,90+r*250; on=(r*5+k)*5<n; windowed(c,x,y,160,170,'#ffd873' if on else '#22305c',9); on and me(c,x+80,y+250,.42,t+k,None,seed=r*5+k,hatfn=nightcap,shirt='#ffffff',mood=-1 if t>a else .3,smile=-1 if t>a else -.1,look=(-.7,.8),rh=(60,-120+wave_(t+k,16,20)) if t>a else (60,40)); box(c,x-10,y+168,180,90,'#7a4a42',0,0); box(c,x-20,y+166,200,22,'#fff6e6',5,6)
    ground(c,930,('#4a4f66','#2e3247')); mary(c,540,1010,1.05,t,None,look=(.8,-.7),smile=1,rh=(90,-110)); host(c,250,t,m,1.1,1010,look=(.8,-.6),mood=.8); T_(c,f'{n} CUSTOMERS' if t<a else '80 ANGRY PEOPLE',170,110,L[45][0]+.2 if t<a else a,t,'#FFE14D' if t<a else '#ffffff',None if t<a else '#e2392f',x=430 if False else 960)
def s46(c,t,u,m,j): s=W_(46,'saw')-.2; b=W_(46,'snooze')-.3; pea_street(c,t); t>s and (c.drawRect(skia.Rect.MakeXYWH(1330,280,220,210),fill('#ffd873')),c.save(),c.clipRect(skia.Rect.MakeXYWH(1330,280,220,210)),me(c,1440,640,.62,t,None,hatfn=nightcap,shirt='#ffffff',mood=-.8,smile=-1,look=(-.6,.7)),c.restore(),c.drawRect(skia.Rect.MakeXYWH(1330,280,220,210),line('#fff6e6',12))); mary(c,1030,985,1.2,t,None,look=(.8,-.8),lh=(-60,-20),rh=(50,-20),mood=-.8,smile=-.4); host(c,430,t,m,1.15,985,look=(.8,-.2),mood=.6); T_(c,'I CAN WAIT',140,140,L[46][0]+.6,t) if t<b else (T_(c,'SNOOZE?',140,140,b,t),T_(c,'NO.',290,140,W_(46,'no.')-.1,t,'#ffffff','#e2392f'))
def s47(c,t,u,m,j): n=W_(47,'nineteen')-.2; g=W_(47,'Your')-.1; full(c,('#e8a05a','#f7d79a')); ground(c,G,('#8a7a6a','#5a4e44')); [box(c,760+k*300,300,280,540,['#5fb0a0','#d98f5c','#e0b46a','#8a9ac9'][k],4) for k in range(4)]; [windowed(c,800+k*300,380,90,110,'#bfe6f2',8) for k in range(4)]; car(c,1560,1000,1.15,'#5fc0a0',t); me(c,1060,985,1.15,t,None,hatfn=flatcap,shirt='#6b6f7a',look=(-.4,-.1),rh=(100,-130)); c.drawLine(1175,800,1265,140,line(INK,24)); c.drawLine(1175,800,1265,140,line('#d9a25a',12)); host(c,430,t,m,1.15,985,look=(.8,-.1),mood=.8); T_(c,'1960',170,200,n,t,'#FFE14D') if t<g else T_(c,'ASK YOUR GRANDMA',150,120,g,t)
# ---- the answer
def s48(c,t,u,m,j): wburst(c,t,'#22305c','#0e1738',960,560); wcam(c,1+.06*u); host(c,960,t,m,1.6,1080,look=(0,-.1),lh=(-90,-70),rh=(90,-70),mood=.5,smile=.4); T_(c,'THE QUESTION',160,150,L[48][0]+.2,t,'#FFE14D')
def s49(c,t,u,m,j): q=W_(49,'But')-.1; pea_street(c,t); mary(c,1050,985,1.25,t,-25 if t<q else None,look=(.7,-.6) if t<q else (0,0),rh=(100,-60) if t<q else (60,40),mood=0 if t<q else 1,smile=.4 if t<q else -.5); host(c,450,t,m,1.15,985,look=(.9,-.1),rh=(130,-60),mood=.8); t>q and [text(c,'?',780+k*270,330+20*math.sin(t*4+k),'big',[150,230,150][k]*pop(t,q+k*.12),'#FFE14D',1,14,INK) for k in range(3)]
def s50(c,t,u,m,j): k=W_(50,'tongue')-.2; wroom(c,t,('#6a5aa8','#a89ad9')); me(c,1330,1000,1.35,t,None,hatfn=flatcap,shirt='#8a6a4a',look=(-.3,.2),mood=1,smile=-.6,lh=(-70,-90),rh=(70,-90)); t>k and (curve(c,[(1330+30*math.sin(q*1.5+t*4)*(q/4),640+q*44) for q in range(8)],44,INK),curve(c,[(1330+30*math.sin(q*1.5+t*4)*(q/4),640+q*44) for q in range(8)],28,'#f0607a')); host(c,400,t,m,1.2,1000,look=(.8,-.1),rh=(120,-50),smile=.7); T_(c,'TONGUE TWISTER',150,130,k,t,'#FFE14D')
def crompton(c,x,y,s,t,**k): k.setdefault('shirt','#5a6a4a'); me(c,x,y,s,t,None,hatfn=flatcap,**k); beard(c,x,y,s,'#dfe2e8')
def s51(c,t,u,m,j): n=W_(51,'William')-.1; a=W_(51,'Seventy')-.1; wstreet(c,t,True,60,lit=.2); crompton(c,1200,985,1.3,t,look=(-.4,-.1),rh=(110,-120),smile=.7); c.drawLine(1337,800,1442,110,line(INK,24)); c.drawLine(1337,800,1442,110,line('#d9a25a',12)); host(c,450,t,m,1.15,985,look=(.8,-.1),rh=(130,-60)); T_(c,'WILLIAM CROMPTON',140,120,n,t); T_(c,'AGE 72, STILL KNOCKING',270,80,a,t,INK,'#FFE14D')
def s52(c,t,u,m,j): k=W_(52,'kept')-.1; full(c,('#5e2a3a','#a84a4a')); ground(c,G,('#5a4a52','#3a2e36')); [clock(c,1250+q*190+20*math.sin(t*3+q),(820-(q%2)*170)+(-abs(math.sin(t*6+q))*50),86,7,q*9,face='F',ring=.6,t=t+q) for q in range(4)]; crompton(c,860,985,1.2,t,look=(.8,-.1),rh=(150,-70),lh=(-80,40),mood=-1,smile=-.5); c.drawLine(1044,690,1154,390,line(INK,22)); c.drawLine(1044,690,1154,390,line('#d9a25a',11)); host(c,380,t,m,1.15,985,look=(.8,0),mood=.8); T_(c,'ALARM CLOCKS ATTACK' if t<k else 'NOT TODAY',150,120,L[52][0] if t<k else k,t)
def crroom(c,t): wroom(c,t,('#1a2450','#3a4a80'),('#3a3355','#241f3a'))
def s53(c,t,u,m,j):
    s=W_(53,'something')-.1; crroom(c,t); sleeper(c,900,985,1.3,t,hair=grey,cap=False,blanket='#5a6a4a'); box(c,1660,700,190,290,'#6b4426',8)
    with hidden(c): clock(c,1755,590,90,4,0)
    text(c,'?',1755,630,'big',120,'#FFE14D') if t>s else 0; host(c,400,t,m,1.15,985,look=(.9,0),rh=(110,-40),lh=(-60,-90)); T_(c,'3:45 AM',150,160,W_(53,'quarter')-.2,t); 
def s54(c,t,u,m,j): a=L[54][0]+.1; j_=10 if t>a else 0; c.translate(boil(t*4,1,j_),boil(t*4,2,j_)); wburst(c,t,'#ffc93c','#f0702e',1240,600); clock(c,1240,560,260,3,45,ring=1.4,t=t,face='D'); crompton(c,1700,1010,1.0,t,look=(-.8,-.3),mood=1,smile=-.5,lh=(-60,-110),rh=(60,-110)); host(c,400,t,m,1.35,1020,look=(.6,-.1),lh=(-100,-130),rh=(100,-130),mood=1,smile=1); T_(c,'AN ALARM CLOCK',150,150,a,t)
def s55(c,t,u,m,j):
    P=[W_(55,'philosopher')-.5,W_(55,'rooster')-.6,W_(55,'peas')-.9]; wroom(c,t,('#2a3a6e','#5a6aa8'),('#3a3355','#241f3a'))
    sleeper(c,1010,985,1.2,t,awake=True,look=(.6,0) if t<P[0] else (-.5,-.3),smile=.8); box(c,1690,740,170,250,'#6b4426',8); clock(c,1775,640,78,7,0,face='D')
    if P[0]<t<P[1]: plato(c,720,985,.95,t,look=(.7,0),smile=.6)
    elif P[1]<=t<P[2]: rooster(c,740,985,1.2,t,crow=1 if int(t*4)%2 else 0)
    elif t>=P[2]: mary(c,700,985,1.0,t,-10,look=(.8,-.2),rh=(100,-60))
    host(c,330,t,m,1.15,985,look=(.8,-.1),rh=(110,-50),smile=.7); i=sum(t>q for q in P); T_(c,['BE NICE TO IT','CHEAPER','QUIETER','NO PEAS'][i],150,140,L[55][0]+.8 if i==0 else P[i-1],t,'#FFE14D' if i else '#ffffff')
def s56(c,t,u,m,j):
    K=[W_(56,'water')-.1,W_(56,'rooster')-.1,W_(56,'dragon')-.1,W_(56,'Mary')-.1]; wburst(c,t,'#4a7ac0','#223a7a',960,560)
    q=[pop(t,k) for k in K]; q[0]>0 and waterclock(c,760,640,.62*q[0],t,.5); q[1]>0 and rooster(c,1210,640,1.1*q[1],t); q[2]>0 and dragon(c,860,900,.5*q[2],t,.3); q[3]>0 and mary(c,1500,960,.72*q[3],t,-20,look=(.7,-.5),rh=(100,-60)); [text(c,s_,x,y,'big',66*min(1,q[i]),'#FFE14D',1,8,INK) for i,(s_,x,y) in enumerate((('WATER',610,700),('ROOSTER',1210,700),('DRAGON',860,985),('MARY',1340,940))) if q[i]>0]
    e=W_(56,'Tell')-.1; host(c,300,t,m,1.3,1020,look=(.7,-.1) if t<e else (0,.5),rh=(130,-60) if t<e else (60,60),smile=.8); T_(c,'PICK ONE',120,110,L[56][0],t,x=960)
    if t>e: k=pop(t,e); [None]; box(c,1660-190*k,220,380*k,120*k,'#ff1f1f',60,12); text(c,'SUBSCRIBE',1660,304,'big',76*k,'#ffffff')
def thumb(c):
    t=1.3; night(c,t); wstreet(c,t,True,120,lit=.08); box(c,1200,60,560,640,'#8a5a4a',8,14); windowed(c,1250,120,460,440,'#ffd873',18)
    c.save(); c.clipRect(skia.Rect.MakeXYWH(1262,132,436,416)); me(c,1480,1010,1.55,t,None,hatfn=nightcap,shirt='#ffffff',mood=1,smile=-.9,look=(-.8,.5)); c.restore(); c.drawRect(skia.Rect.MakeXYWH(1250,120,460,440),line('#fff6e6',18))
    mary(c,560,1090,1.9,t,-24,look=(.9,-.7),rh=(100,-50),mood=-.8); [circ(c,1120+k*66,300-k*26,24,PEA,9) for k in range(2)]; flash(c,1270,235,120,1); text(c,'NO ALARM',1390,860,'big',215,'#FFE14D',1,20,INK); text(c,'CLOCK?',1390,1045,'big',190,'#ffffff',1,20,INK)
SH=[s0,s1,s2,s3,s4,s5,ch1,s7,s8,s9,s10,s11,s12,s13,ch2,s15,s16,s17,s18,s19,s20,s21,ch3,s23,s24,s25,s26,s27,s28,s29,ch4,s31,s32,s33,s34,s35,s36,s37,ch5,s39,s40,s41,s42,s43,s44,s45,s46,s47,s48,s49,s50,s51,s52,s53,s54,s55,s56]
assert len(SH)==len(L),(len(SH),len(L))
def draw(c,t,i):
    s=shot_at(L,t); c.save(); SH[s](c,t,t-L[s][0],X.m(t),0); c.restore(); X.caption(c,t,1030,56,maxw=1500)
if __name__=='__main__' and sys.argv[1:2]==['thumb']: render('alarm_clocks',lambda c,t,i:thumb(c),1,stills=[99])
elif __name__=='__main__': cli('alarm_clocks',draw,X.dur)
