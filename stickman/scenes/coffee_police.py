from stickman.kit import *
X=T('coffee_police'); w=X.word; A=[l[0] for l in X.lines]
def king(c,x,y,s,t,m=None,**k): k.setdefault('smile',-.4); me(c,x,y,s,t,m,shirt='#7a2a8a',hatfn=crown,**k)
def cop(c,x,y,s,t,m=None,**k): me(c,x,y,s,t,m,shirt='#2f4a8a',hatfn=tophat,**k)
def smell(c,x0,y0,x1,y1,t,n=3):
    for j in range(n): curve(c,[(lerp(x0,x1,q/12),lerp(y0,y1,q/12)+26*math.sin(q*.9+t*5+j)+j*34-34) for q in range(13)],10,'#c99a6a')
def s0(c,t,u,m):
    f=w('four')-.1; cam(c,1.02+.04*prog(t,0,3)); street(c,t); 
    if t>f:
        for k in range(8): cop(c,120+k*125,1470+40*(k%2),.62*pop(t,f+k*.05),t+k,None,look=(.8,-.4),lh=(-40,60),rh=(60,-40),lean=8,seed=k)
    king(c,300,1700,1.5,t,m,look=(.6,-.1),rh=(130,-70+wave_(t)),lh=(-90,50),mood=-.7); smell(c,760,1500,560,1230,t); cup(c,810,1660,1.25,t)
    tag(c,'COFFEE POLICE',290,145,-1,t,'#FFE14D'); tag(c,'400 MEN',430,100,-1,t,INK,'#fff6e6',rot=2)
def s1(c,t,u,m):
    h=w('king')-.1; room(c,t,('#6b4a2a','#b8834a'),deco='stripe')
    for k in range(3): me(c,200+k*340,1500,.95,t+k,None,look=(0,-.3),hatfn=wig if k%2 else bare,shirt=['#c25a5a','#4a8a7a','#5a6ab8'][k],lh=(-60,40),rh=(40,-30),smile=1,seed=k); cup(c,265+k*340,1270,.5,t)
    if t>h: king(c,540,lerp(2500,1800,pop(t,h,.3)),1.6,t,m,look=(0,-.2),lh=(-120,-40),rh=(120,-40),mood=-1)
    else: me(c,540,1880,1.3,t,m,smile=.7,shirt='#8a5a34')
    tag(c,'PRUSSIA, 1781',290,140,A[1],t,'#ffffff'); t>h and tag(c,'KING: NOT A FAN',430,92,h,t,'#ffffff','#e2392f',rot=2)
def s2(c,t,u,m):
    b=w('Drink')-.1; room(c,t,('#4a2a5e','#8a5a9a'),('#8a2f3f','#5e1c2a')); king(c,330,1690,1.5,t,m,look=(.7,0),rh=(140,-60),lh=(-100,40),mood=-.6 if t<b else -.1,smile=-.5 if t<b else .7)
    if t<b:
        cup(c,790,1500,1.5,t); [circ(c,lerp(790,1150,(t*.8+k*.2)%1),lerp(1240,760,(t*.8+k*.2)%1),30,'#ffd23c',7) for k in range(5)]; tag(c,'BYE BYE MONEY',290,140,A[2],t,'#FFE14D')
    else:
        with at(c,800,1560,1.5*pop(t,b)): c.drawArc(skia.Rect.MakeXYWH(50,-170,100,110),-90,180,False,line(INK,34)); c.drawArc(skia.Rect.MakeXYWH(50,-170,100,110),-90,180,False,line('#e8eef5',14)); box(c,-80,-210,160,210,'#f0a81e',16); [circ(c,-60+q*40,-212,34,'#ffffff',8) for q in range(4)]
        tag(c,'DRINK BEER',290,170,b,t,'#FFE14D'); tag(c,'ROYAL ADVICE',430,92,b+.1,t,INK,'#fff6e6',rot=2)
def s3(c,t,u,m):
    d=w('Do')-.1; full(c,('#2a1a2e','#4a2f3e')) if t>d else room(c,t,('#5a2f7a','#9a6ab8')); ground(c,1450,('#5a4034','#382620'))
    if t<d: box(c,560,1180,400,300,'#8a94a3'); circ(c,760,1160,120,'#c9a227'); text(c,'ROYAL',760,1360,'big',90); kernels(c,760,1060,t,8,90); king(c,280,1690,1.4,t,m,look=(.6,0),rh=(110,-60),smile=.6,mood=-.2); tag(c,'ROYAL ROASTERS ONLY',290,108,A[3],t,'#FFE14D')
    else:
        c.drawPath(path([(540,500),(100,1700),(980,1700)],True),fill('#fff3b0',.22)); me(c,400,1690,1.5,t,m,look=(math.sin(t*9)*.9,0),lh=(-70,10),rh=(140,0),mood=1,smile=-.4,hatfn=bare); poly(c,[(640,1390),(860,1390),(830,1470),(670,1470)],'#3b4250'); c.drawLine(560,1410,650,1410,line(INK,20)); [circ(c,690+q*38,1385-14*abs(math.sin(t*12+q)),17,'#5a3018',5) for q in range(4)]; smell(c,750,1330,820,900,t,2); tag(c,'CRIMINAL',300,190,w('criminal')-.1,t,'#ffffff','#e2392f')
def s4(c,t,u,m):
    cx=t*260; street(c,t,True,cx=cx); smell(c,1180,1080,700,1200,t); ph=t*9
    for k,x in enumerate((180,450,760)): cop(c,x,1690,1.15+.12*k,t,m if k==2 else None,look=(.9,-.5),lean=13,lf=(-38+36*math.sin(ph+k),0),rf=(38-36*math.sin(ph+k),-26*max(0,math.cos(ph+k))),lh=(-60,70),rh=(95,-10),mood=-.4,seed=k)
    tag(c,'SNIFF. SNIFF.',300,150,w('follow')-.1,t,'#FFE14D')
def s5(c,t,u,m):
    f=w('fine')-.3; q=w('quarter')-.4; room(c,t,('#5a4a3a','#9a7a58'),deco='stripe'); op=smooth(prog(t,w('Knock')+.35,f)); box(c,560,860,420,640,'#1a2450',6); 
    if op>.1: cop(c,770,1560,1.2,t,m,look=(-.8,.1),lh=(-120,-40),rh=(70,40),mood=-.8,smile=.3)
    with at(c,560,0,lerp(1,.15,op),0,1): box(c,0,860,420,640,'#8a5a34',6); circ(c,370,1190,20,'#ffd23c')
    me(c,250,1700,1.35,t,None if t>f else m,look=(.9,-.1),lh=(-60,-80) if t<f else (-90,40),rh=(60,-80) if t<f else (120,-20),hatfn=bare,shirt='#5a8ab8',mood=1,smile=-.7); cup(c,130,1700,.8,t)
    t<f and tag(c,'KNOCK KNOCK',300,150,w('Knock'),t,'#ffffff'); 
    if t>f: tag(c,'BIG FINE',300,190,f,t,'#ffffff','#e2392f'); [circ(c,420+k*56,1330-40*math.sin(t*6+k),30,'#ffd23c',7) for k in range(4 if t<q else 3)]; t>q and (circ(c,850,1000-60*abs(math.sin(t*6)),34,'#ffd23c',8),tag(c,"SNIFFER'S CUT: 1/4",445,86,q,t,INK,'#fff6e6',rot=2))
def s6(c,t,u,m):
    street(c,t); 
    for k in range(4): me(c,140+k*270,1480,.8,t+k,None,hatfn=[wig,bare,hat,bare][k],shirt=['#c25a5a','#4a8a7a','#5a6ab8','#d9a23c'][k],lh=(-50,40),rh=(40,-34),smile=1,seed=k); cup(c,195+k*270,1290,.42,t)
    king(c,540,1740,1.5,t,m,look=(0,-.6),lh=(-60,-85),rh=(60,-85),mood=1,smile=-.9); tag(c,'1781 TO 1787',300,150,A[6],t,'#FFE14D'); tag(c,'COFFEE WON',440,100,w('still')-.1,t,'#ffffff','#2f8f5b',rot=2)
draw=play(X,[s0,s1,s2,s3,s4,s5,s6])
if __name__=='__main__': cli('coffee_police',draw,X.dur)
