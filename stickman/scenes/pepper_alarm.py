from stickman.kit import *
X=T('pepper_alarm'); w=X.word; A=[l[0] for l in X.lines]
def pepper(c,x,y,s=1.,t=0,face='X',rot=0,evil=True,look=0,arms=None,cold=False):
    """x,y = middle of the body, about 260 wide and 460 high"""
    with at(c,x,y,s,rot):
        if arms: [(curve(c,[(q*80,-20),(q*80+(hx-q*80)*.5,-20+(hy+20)*.5+30),(hx,hy)],16),circ(c,hx,hy,20,'#fff6e6',8)) for q,(hx,hy) in zip((-1,1),arms)]
        curve(c,[(0,-190),(6,-250),(44,-290)],40); curve(c,[(0,-190),(6,-250),(44,-290)],22,'#4f9a3a')
        blob(c,[(-90,-190),(-128,-90),(-104,40),(-40,150),(50,232),(104,240),(82,170),(100,60),(126,-70),(96,-190),(0,-214)],'#e2322a',13)
        blob(c,[(-104,-176),(-60,-232),(60,-232),(108,-176),(56,-150),(0,-178),(-52,-148)],'#4f9a3a',10); curve(c,[(-92,-90),(-86,-20),(-62,40)],15,'#ff9a8a')
        eyes(c,0,-74,1.6,look); evil and [c.drawLine(e*70,-126,e*18,-102,line(INK,12)) for e in(-1,1)]; mouth(c,0,6,76,np.array(MS[face]),.8,8,INK)
def flame(c,x,y,L,t,s=1.,rot=0):
    """a jet from a mouth at x,y"""
    with at(c,x,y,s,rot):
        for k,(co,q) in enumerate((('#ff5a1f',1),('#ff9a1f',.74),('#ffe14d',.46))):
            l=L*q; v=lambda j:16*q*math.sin(t*22+j*2.1+k); blob(c,[(-6,-16*q),(l*.3,-72*q+v(0)),(l*.62,-128*q+v(1)),(l*.86,-96*q+v(2)),(l*1.08,-120*q+v(3)),(l*.98,-20*q+v(4)),(l*1.12,50*q+v(5)),(l*.8,74*q+v(6)),(l*.6,116*q+v(7)),(l*.3,58*q+v(8)),(-6,18*q)],co,12 if k==0 else 0)
def brain(c,x,y,s,t,face='D'):
    with at(c,x,y,s):
        for dx,dy,r in((-120,20,84),(120,20,84),(-70,-66,84),(70,-66,84),(0,40,110),(0,-90,70)): circ(c,dx,dy,r,'#f59ab8',22)
        for dx,dy,r in((-120,20,84),(120,20,84),(-70,-66,84),(70,-66,84),(0,40,110),(0,-90,70)): c.drawCircle(dx,dy,r,fill('#f59ab8'))
        curve(c,[(0,-150),(12,-110),(-8,-70)],9,'#c9587f'); [curve(c,[(q*170,0),(q*130,-20),(q*140,30),(q*100,40)],9,'#c9587f') for q in(-1,1)]; [curve(c,[(q*110,-100),(q*70,-80),(q*90,-50)],9,'#c9587f') for q in(-1,1)]
        eyes(c,0,10,1.7,math.sin(t*20)*.8); mouth(c,0,86,90,np.array(MS[face]),-.3,8,INK); c.translate(0,-120); blob(c,[(-130,20),(-104,-70),(-40,-118),(40,-118),(104,-70),(130,20)],'#e2322a',12); c.drawLine(-160,20,160,20,line(INK,26)); circ(c,0,-50,30,'#ffd23c',9)
def seed(c,x,y,s,t,k=0,hop=1.):
    with at(c,x,y-26*abs(math.sin(t*9+k))*hop,s): 
        for q in(-1,1): curve(c,[(q*40,-40),(q*70,-70),(q*(74+8*math.sin(t*12+k)),-116)],10)
        oval(c,0,-52,54,60,'#fff0b8',10); eyes(c,0,-62,.85); mouth(c,0,-24,38,np.array(MS['D']),.8,5,INK)
def s0(c,t,u,m):
    cam(c,1.03+.05*prog(t,0,1.4),540+boil(t*4,1,10),960+boil(t*4,2,10)); burst(c,t*3,'#ffb03a','#c9321e',380,1230)
    me(c,330,1900,1.95,t,m,look=(.7,-.4),lh=(-90,-120),rh=(60,40),mood=1,smile=-.5,blink=False,tilt=-4); L=520+60*math.sin(t*15); flame(c,395,1300,L,t,1.1,-9)
    pepper(c,830,860,.95,t,'X',8+5*math.sin(t*8),look=-.8); tag(c,'MOUTH ON FIRE',310,170,-1,t,'#FFE14D'); tag(c,'SEND HELP',450,100,-1,t,'#ffffff','#e2322a',rot=2)
def s1(c,t,u,m):
    i=w("isn't")-.1; n=w('Nothing')-.1; room(c,t,('#3a8fc0','#a8dcef'),('#6b9ab0','#3f6b84'),deco='tile')
    me(c,280 if t<n else 225,1740,1.45 if t<n else 1.35,t,m,look=(.6,.1) if t<n else (.9,-.4),lh=(-80,50),rh=(90,30) if t<n else (100,-90),mood=.5 if t<n else .2,smile=-.1)
    if t<n:
        if t<i: flame(c,345,1284,lerp(480,120,prog(t,A[1],i)),t,1.0,-6)
        else: [circ(c,390+q*66+10*math.sin(t*5+q),1240-q*46-160*prog(t,i,n+.3),24+q*9,'#e8eef5',7) for q in range(4)]
        pepper(c,800,1330,1.35,t,'X',4*math.sin(t*6),look=-.7); tag(c,'WAIT...' if t<i else 'NO FIRE',300,190,A[1] if t<i else i,t,'#ffffff')
    else:
        pepper(c,640,1280,1.65*lerp(1.1,1,pop(t,n)),t,'B',2*math.sin(t*4),look=.7,arms=((-190,-60),(170,-120))); box(c,870,820,66,620,'#ffffff',32); v=prog(t,n,n+.35); c.drawRect(skia.Rect.MakeXYWH(889,1220,28,240),fill('#3a8fe0')); circ(c,903,1470,62,'#3a8fe0'); [c.drawLine(936,860+k*70,970,860+k*70,line(INK,8)) for k in range(6)]
        tag(c,'ROOM TEMPERATURE',300,122,n,t,'#ffffff'); t>w('hot')-.1 and tag(c,'NOT HOT',440,110,w('hot')-.1,t,'#ffffff','#2a6fb0',rot=2)
def s2(c,t,u,m):
    p=w('pressed')-.05; b=w('And')-.05
    if t<b:
        on=t>p; room(c,t,(('#8a1a1a','#e2503a') if int(t*8)%2 else ('#5e1020','#a82a2a')) if on else ('#5a4a7a','#a08ac0'),('#4a3a5a','#2a2036'),deco='stripe')
        d=34 if on else 0; box(c,660,1500,280,320,'#5a6472',12); box(c,570,1250,460,250,'#8a94a3',16); box(c,690,1190+d,220,70,'#e2322a',26,12); box(c,590,1305,420,130,'#ffe14d',10); text(c,'HEAT ALARM',800,1403,'big',88,INK)
        y=lerp(730,985,smooth(prog(t,p-.18,p))); pepper(c,790,y,.98,t,'X' if not on else 'D',lerp(-8,0,prog(t,p-.2,p)),arms=((-150,60 if not on else 150),(150,60 if not on else 150)),look=-.4)
        if on: [c.drawLine(800+math.cos(a)*260,1220+math.sin(a)*150,800+math.cos(a)*350,1220+math.sin(a)*230,line('#FFE14D',14)) for a in(3.3,3.8,5.6,6.1)]
        me(c,240,1740,1.4,t,m,look=(.9,-.3),lh=(-60,60) if not on else (-60,-110),rh=(100,-60) if not on else (60,-110),mood=.3 if not on else 1,smile=0 if not on else -.6); tag(c,'WHAT IS THIS BUTTON?' if not on else 'BEEP BEEP',300,116 if not on else 190,A[2] if not on else p,t,'#ffffff' if not on else '#FFE14D')
    else:
        burst(c,t*4,'#e2503a','#7a1020',640,1150); f=w('believed')-.1; brain(c,680+boil(t*4,1,9),1170,1.3*lerp(.8,1,pop(t,b,.3)),t,'D' if int(t*6)%2 else 'C')
        if t>f: k=prog(t,f,f+.3); [circ(c,250+130*math.cos(q)*k*1.2+30,1190+70*math.sin(q*1.7)+(t*500+q*60)%260,18,'#8fdcff',6) for q in range(9)]
        me(c,235,1750,1.4,t,m,look=(.9,-.3),lh=(-60,60),rh=(70,-100),mood=.8,smile=-.4); tag(c,'FIRE! FIRE! FIRE!' if t<f else 'IT IS SALSA, KEVIN',300,140 if t<f else 122,b if t<f else f,t,'#FFE14D' if t<f else '#ffffff',None if t<f else '#e2322a')
def s3(c,t,u,m):
    a=w('animals')-.15; q=w('chewing')-.1
    if t<q:
        land(c,t,y=1200,clouds=2); on=t>a; bear(c,760+(boil(t*4,1,8) if on else 0),1720,1.6,t,np.array(MS['D']) if on else None,look=-.7 if not on else 0,lh=(-90,10) if not on else (-40,-150),rh=(60,40) if not on else (40,-150),smile=.9 if not on else -.3)
        if on: flame(c,745,1095,430,t,.9,192)
        else: pepper(c,lerp(470,560,smooth(prog(t,A[3],a))),1380,.5,t,'X',14*math.sin(t*7),look=.7)
        me(c,220,1750,1.35,t,m,look=(.9,-.4),lh=(-60,60),rh=(80,-80) if not on else (50,-130),mood=.1 if not on else 1,smile=.5); tag(c,'HUNGRY BEAR' if not on else 'BAD CHOICE',300,150,A[3] if not on else a,t,'#ffffff',None if not on else '#e2322a')
    else:
        full(c,('#ff7a5a','#c22a22')); k=pop(t,q,.3); curve(c,[(690,760),(700,690),(780,640)],70); curve(c,[(690,760),(700,690),(780,640)],46,'#4f9a3a'); blob(c,[(280,800),(540,690),(880,700),(1070,940),(1070,1320),(890,1700),(540,1760),(310,1520),(260,1120)],'#b3161a',16); blob(c,[(330,860),(400,720),(680,680),(960,730),(1030,880),(860,800),(680,860),(500,800)],'#4f9a3a',14); blob(c,[(350,900),(560,830),(860,840),(1000,990),(1010,1300),(860,1640),(560,1700),(360,1480),(310,1120)],'#ffd0b0',18); [seed(c,x,y,1.25*k,t,j) for j,(x,y) in enumerate(((510,1130),(690,1080),(880,1130),(590,1350),(800,1360)))]
        me(c,205,1750,1.3,t,m,look=(.9,-.4),lh=(-60,-80+wave_(t)),rh=(60,-110),mood=.2,smile=1); tag(c,'SEEDS: SAFE',300,170,q,t,'#FFE14D')
def s4(c,t,u,m):
    room(c,t,('#7a2f5e','#e2705a'),('#a8602f','#6b3420'),deco='stripe'); b=w('back')-.1; box(c,430,1600,900,420,'#8a5a34',12); circ(c,760,1600,0,'#fff6e6',0); oval(c,760,1610,300,60,'#fff6e6',12)
    for j,(x,y,r) in enumerate(((620,1480,-24),(900,1480,22),(760,1440,0),(690,1290,-10),(840,1290,12))): pepper(c,x,y,.62*pop(t,A[4]+j*.05-.1),t+j,'D' if t>b else 'X',r+4*math.sin(t*9+j),look=-.6)
    me(c,265,1760,1.6,t,m,look=(.8,.1),lh=(-80,50),rh=(120,-20) if t<b else (50,-60),mood=.8,smile=1,blink=False); ex,ey=265,1760-1.6*336
    [circ(c,ex+e*(72+40*v),ey+300*v*v-20,13,'#8fdcff',5) for e in(-1,1) for j in range(3) for v in[(t*1.5+j/3)%1]]
    if t>b: pepper(c,392,1296,.34,t,'B',-70,evil=False)
    tag(c,'ROUND TWO',300,190,A[4]-.05,t,'#ffffff')
draw=play(X,[s0,s1,s2,s3,s4])
if __name__=='__main__': cli('pepper_alarm',draw,X.dur)
