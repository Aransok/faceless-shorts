from stickman.kit import *
X=T('worst_marathon'); w=X.word; A=[l[0] for l in X.lines]; CO=['#3a6fb0','#2f8f5b','#d9a23c','#8a5aa8','#e8743a','#ffffff']
def road(c,t,cx=0): land(c,t,('#e8b868','#f7dca0','#fff3d0'),('#c9b070','#9a8048'),1130,sun=(860,590,100),clouds=2,cx=cx); poly(c,[(-400,1330),(W+400,1330),(W+400,2300),(-400,2300)],'#d9c08a',9); [c.drawOval(skia.Rect.MakeXYWH((k*211-cx)%1500-200,1380+(k*83)%480,70,16),fill('#a88a50',.5)) for k in range(18)]
def run(c,x,y,s,t,k=0,m=None,**q):
    p=t*13+k; q.setdefault('hatfn',bare); q.setdefault('shirt',CO[k%6]); me(c,x,y-abs(math.sin(p))*14*s,s,t,m,lf=(-10+60*math.sin(p),-34*max(0,math.cos(p))),rf=(10-60*math.sin(p),-34*max(0,-math.cos(p))),lh=(-70-20*math.sin(p),-10+40*math.sin(p)),rh=(70-20*math.sin(p),-10-40*math.sin(p)),lean=8,seed=k,**q)
def dog(c,x,y,s,t,flip=1):
    with at(c,x,y,s):
        c.scale(flip,1); p=t*20
        for a,o in((-90,0),(-60,2),(60,1),(90,3)): c.drawLine(a,-70,a+46*math.sin(p+o),0,line(INK,26))
        curve(c,[(-120,-110),(-180,-150),(-190,-210+20*math.sin(p))],22); blob(c,[(-130,-60),(-120,-140),(80,-150),(120,-90),(80,-50)],'#7a4a2a'); blob(c,[(70,-190),(130,-220),(230,-170),(240,-130),(150,-110),(80,-120)],'#8a5a34'); poly(c,[(90,-190),(70,-250),(130,-212)],'#7a4a2a',8); circ(c,150,-176,13,'#ffffff',6); c.drawCircle(154,-175,6,fill(INK)); poly(c,[(150,-128),(236,-134),(196,-96+10*math.sin(p*1.5))],'#5a1022',7); [poly(c,[(165+j*22,-130),(177+j*22,-131),(171+j*22,-114)],'#ffffff',0) for j in range(3)]
def s0(c,t,u,m):
    cx=t*420; cam(c,1.02+.04*prog(t,0,4)); road(c,t,cx); car(c,770,1330,.8,'#c23a3a',t); run(c,430,1700,1.5,t,0,m,look=(.6,-.1),mood=.8); dog(c,130 if t<w('dog')-.4 else 180,1730,.9,t); me(c,880,1690,.8,t,None,hatfn=bare,blink=False,look=(0,1),shirt='#2f8f5b',lean=0) if 0 else None; tag(c,'WORST',270,180,-1,t,'#ffffff','#e2392f'); tag(c,'MARATHON EVER',430,120,-1,t,'#FFE14D',rot=2)
def s1(c,t,u,m):
    f=w('Only')-.1; road(c,t,t*300); n=8
    for k in range(n):
        y=1330+(k%2)*130; x=90+k*135
        if t>f and k%8 in(0,2,3,5,7): with_=at(c,x,y+60,.85,88); with_.__enter__(); guy(c,0,60,1,t,None,hatfn=bare,shirt=CO[k%6],mood=1,smile=-.8,seed=k,blink=False); with_.__exit__()
        else: run(c,x,y,.85,t,k,smile=.4)
    me(c,540,1800,1.3,t,m,look=(0,-.5),lh=(-110,-60),rh=(110,-60),mood=.5); tag(c,'ST. LOUIS, 1904' if t<f else 'FINISHED: 14 OF 32',300,130 if t<f else 116,A[1] if t<f else f,t,'#FFE14D' if t<f else '#ffffff',None if t<f else '#e2392f')
def s2(c,t,u,m):
    j=w('Then')-.1; wi=w('wins')-.2
    if t<j: road(c,t,t*1500); b=abs(math.sin(t*20))*8; me(c,590,1500-b,.95,t,None,shirt='#3a6fb0',hatfn=bare,look=(.3,0),rh=(110,-120+wave_(t,9,20)),smile=1.2); car(c,600,1640-b,1.55,'#c23a3a',t); me(c,190,1740,1.1,t,m,look=(.8,-.4),rh=(110,-60),mood=.9,smile=-.3); tag(c,'FRED',290,200,A[2],t,'#ffffff'); tag(c,'10 MILES BY CAR',440,96,w('car')-.1,t,'#ffffff','#e2392f',rot=2)
    else: road(c,t,0); [box(c,q,820,30,740,'#8a5a34',4) for q in(450,980)]; box(c,450,780,560,130,'#fff6e6',6); text(c,'FINISH',730,882,'big',110,'#e2392f'); run(c,730,1660,1.4,t,0,smile=1.2) if t<wi else me(c,730,1660,1.4,t,None,shirt='#3a6fb0',hatfn=bare,lh=(-110,-130),rh=(110,-130),smile=1.2); me(c,230,1740,1.3,t,m,look=(.8,-.2),rh=(110,-60),mood=.9,smile=-.4); tag(c,'WINNER?!',300,170,wi,t,'#FFE14D')
def s3(c,t,u,m):
    k=w('threw')-.1; road(c,t); q=prog(t,k,k+.7); 
    with at(c,730+900*q,1660-900*q+900*q*q,1.4,420*q): guy(c,0,0,1,t,None,shirt='#3a6fb0',hatfn=bare,mood=1,smile=-.8,lh=(-100,40),rh=(100,40)); circ(c,0,-190,30,'#ffd23c',7) if t<w('confessed') else 0
    me(c,250,1720,1.45,t,m,look=(.8,-.2),rh=(130,-60),mood=-.4); tag(c,'DISQUALIFIED',300,140,k,t,'#ffffff','#e2392f') if t>k else tag(c,'AWKWARD',300,170,A[3]+.2,t,'#ffffff')
def s4(c,t,u,m):
    n=w('nap',-1)-.3; f=w('fourth')-.5; road(c,t,0 if t<f else t*500); cu=dict(shirt='#f0ede0',hatfn=cap,hatc='#4a5a6a')
    if t<n:
        with at(c,880,1420): box(c,-30,-420,60,420,'#7a4a2a',6); [circ(c,x,yy,130,'#4f9a4a') for x,yy in((-90,-430),(90,-430),(0,-540))]; [circ(c,x,yy,22,'#8a6a2a',6) for x,yy in((-110,-400),(60,-460),(-20,-560),(120,-380))]
        s_=t>w('sick')-.1; me(c,620,1690,1.35,t,None,look=(.2,.1),rh=(20,-84) if not s_ else (10,40),lh=(-60,40) if not s_ else (-10,40),mood=.2 if not s_ else 1,smile=.3 if not s_ else -1,**cu); s_ or circ(c,690,1390,30,'#8a6a2a',7); tag(c,'ROTTEN APPLES',300,130,w('rotten')-.1,t,'#ffffff')
    elif t<f:
        with at(c,480,1560,1.35,88): guy(c,0,60,1,t,None,mood=0,smile=.7,look=(0,1),blink=False,**cu)
        for q in range(3): k=(t*.7+q*.33)%1; text(c,'z',820+q*40+k*60,1330-k*300,'big',80+k*70,'#ffffff',1-k,7,INK)
        tag(c,'NAP TIME',300,170,n,t,'#FFE14D')
    else: run(c,680,1680,1.4,t,2,smile=1,**cu); tag(c,'4th PLACE',300,190,f,t,'#8dffb0')
    me(c,230,1760,1.3,t,m,look=(.8,-.2),rh=(110,-50),mood=.5)
def s5(c,t,u,m):
    land(c,t,y=1130,gr=('#a8b060','#6b7a3a'),cx=t*900); [curve(c,[((k*170-t*900)%1500-200,1500+(k*97)%300),((k*170-t*900)%1500-190,1420+(k*97)%300)],12,'#6b8a3a') for k in range(14)]; run(c,800,1520,1.15,t*1.3,4,mood=1,smile=-1,look=(-.8,0)); dog(c,420,1540,1.25,t); me(c,220,1720,1.1,t,m,look=(.7,-.6),rh=(110,-60),mood=.9,smile=-.2); tag(c,'WRONG WAY',300,160,A[5]+.3,t,'#ffffff') if t<w('ninth')-.4 else tag(c,'9th. SOMEHOW.',300,150,w('ninth')-.4,t,'#8dffb0')
def s6(c,t,u,m):
    road(c,t); [box(c,q,820,30,740,'#8a5a34',4) for q in(430,1000)]; box(c,430,780,600,130,'#fff6e6',6); text(c,'FINISH',730,882,'big',110,'#e2392f'); x=lerp(560,740,prog(t,A[6],X.dur))
    for q in(-1,1): me(c,x+q*130,1670,1.1,t,None,shirt='#ffffff',hatfn=tophat,lh=(-60,-40),rh=(60,-40),lf=(-38+20*math.sin(t*9),0),seed=q+3,look=(.4,0))
    with at(c,x,1610,1.2,10*math.sin(t*3)): guy(c,0,0,1,t,None,shirt='#d9a23c',hatfn=bare,lh=(-110,-20),rh=(110,-20),mood=1,smile=.9,look=(math.sin(t*7),-.8),lf=(-50,-20),rf=(20,-20))
    me(c,200,1770,1.25,t,m,look=(.8,-.2),mood=.6,rh=(100,-60)); tag(c,'THE WINNER',300,160,A[6]+.2,t,'#FFE14D')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6],{1:1660})
if __name__=='__main__': cli('worst_marathon',draw,X.dur)
