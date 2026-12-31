from stickman.kit import *
X=T('banana_berry'); w=X.word; A=[l[0] for l in X.lines]
def arms(c,l,r,y=-190,x0=-100,x1=60,co=INK):
    for a,(hx,hy) in((x0,l),(x1,r)): curve(c,[(a,y),(a+hx*.5,y+hy*.3+20),(a+hx,y+hy)],14,co); circ(c,a+hx,y+hy,16,SKIN,7)
def banana(c,x,y,s=1.,t=0,face='X',rot=0,look=0,smile=.9,hatf=None,l=(-60,40),r=(80,40),mood=0):
    """x,y = bottom centre"""
    with at(c,x,y,s,rot):
        [curve(c,[(q,-30),(q+4,10)],13) for q in(-20,60)]; arms(c,l,r)
        blob(c,[(20,0),(-70,-50),(-125,-180),(-115,-310),(-55,-405),(4,-450),(12,-505),(62,-505),(62,-440),(66,-370),(66,-270),(76,-170),(120,-60),(100,-6)],'#ffd83a',13); curve(c,[(20,-420),(-30,-330),(-40,-200),(0,-80),(60,-30)],8,'#d99a1e'); blob(c,[(8,-470),(12,-505),(62,-505),(62,-470)],'#7a5a2a',8); circ(c,96,-24,17,'#5a4020',7)
        eyes(c,-22,-262,1.55,look); [c.drawLine(-22+e*64,-312-mood*12,-22+e*22,-318+mood*12,line(INK,10)) for e in(-1,1)]; mouth(c,-22,-190,74,np.array(MS[face]),smile,8,INK)
        if hatf: c.translate(30,-490); hatf(c,.8)
DOTS=[(-90,-210),(-30,-240),(40,-236),(100,-206),(-118,-150),(118,-146),(-84,-88),(84,-84),(-40,-50),(36,-46),(0,-16)]
def straw(c,x,y,s=1.,t=0,face='X',rot=0,look=0,smile=.7,mood=0,dots=True,legs=True,l=(-70,40),r=(70,40),red='#e8323c'):
    with at(c,x,y,s,rot):
        if legs: [curve(c,[(q*34,-40),(q*40,14)],13) for q in(-1,1)]; arms(c,l,r,-150,-120,120)
        blob(c,[(0,8),(-70,-30),(-140,-130),(-160,-230),(-100,-290),(0,-280),(100,-290),(160,-230),(140,-130),(70,-30)],red,13)
        if dots: [oval(c,a,b,9,14,'#ffe08a',5) for a,b in DOTS]
        for k in range(-2,3): poly(c,[(k*20-26,-270),(k*62,-226+abs(k)*-14),(k*20+26,-276)],'#4aa53a',8)
        curve(c,[(0,-276),(6,-330)],18); curve(c,[(0,-276),(6,-328)],8,'#4aa53a')
        eyes(c,0,-158,1.5,look); [c.drawLine(e*66,-204-mood*-12,e*22,-208-mood*12,line(INK,10)) for e in(-1,1)]; mouth(c,0,-92,70,np.array(MS[face]),smile,8,INK)
def tomato(c,x,y,s,t,face='D'):
    with at(c,x,y,s): blob(c,[(0,0),(-140,-10),(-190,-120),(-150,-230),(0,-240),(150,-230),(190,-120),(140,-10)],'#e2452f',13); [poly(c,[(k*20-20,-226),(k*56,-190),(k*20+20,-232)],'#4aa53a',8) for k in range(-2,3)]; eyes(c,0,-130,1.7); mouth(c,0,-60,80,np.array(MS[face]),.9,8,INK)
def melon(c,x,y,s,t,face='D'):
    with at(c,x,y,s):
        oval(c,0,-200,300,200,'#3f9a4a',14); c.save(); q=skia.Path(); q.addOval(skia.Rect.MakeXYWH(-296,-396,592,392)); c.clipPath(q,skia.ClipOp.kIntersect,True); [curve(c,[(k*110-20,-400),(k*125+22,-300),(k*125-22,-200),(k*125+22,-100),(k*110-10,0)],30,'#1f6a34') for k in range(-3,4)]; c.restore(); eyes(c,0,-230,2.1); mouth(c,0,-130,110,np.array(MS[face]),.9,9,INK)
def rasp(c,x,y,s,t,face='X'):
    with at(c,x,y,s): [circ(c,(k-(3-abs(r-1.5)*.7)/2)*62-10+(r%2)*10,-30-r*48,38,'#d8307a',8) for r in range(4) for k in range(4) if abs((k-(3-abs(r-1.5)*.7)/2)*62)<[70,110,130,110][r]]; eyes(c,0,-120,1.3); mouth(c,0,-66,54,np.array(MS[face]),-.7,7,INK)
def stamp(c,s,x,y,t,t0,co,size=110,rot=-10):
    if t<t0: return
    k=lerp(1.9,1,back(prog(t,t0,t0+.18)))
    with at(c,x,y,k,rot): ww=font('big',size).measureText(s)+60; box(c,-ww/2,-size*.95,ww,size*1.25,co,16,11); text(c,s,0,size*.06,'big',size,'#ffffff')
def flower(c,x,y,s,t,swell=0.,petals=1.,red=0.):
    """the base of the flower swells into the strawberry"""
    with at(c,x,y,s):
        curve(c,[(0,0),(-20,-160),(0,-330)],30); curve(c,[(0,0),(-20,-160),(0,-330)],16,'#4aa53a')
        for k in range(5): an=math.pi*(1.0+k/4); f=1-petals; oval(c,190*math.cos(an)+(k-2)*90*f,-430+150*math.sin(an)*.9+900*f*f,82,70,'#ffffff',11) if petals>0 else 0
        k=lerp(.42,1.38,swell); co=mix('#f3d64a','#e8323c',red)
        for q in range(-2,3): poly(c,[(q*24-26,-322),(q*78*lerp(1,1.4,swell),-300-abs(q)*14+60*swell),(q*24+26,-330)],'#4aa53a',8)
        with at(c,0,-330,k): blob(c,[(0,-290),(-80,-250),(-146,-140),(-150,-50),(-80,4),(0,0),(80,4),(150,-50),(146,-140),(80,-250)],co,12/k); [oval(c,a,-(b+280),8,12,'#ffe08a',4) for a,b in DOTS]
def s0(c,t,u,m):
    n=w('not')-.1; cam(c,1.02+.05*prog(t,0,2.4)); burst(c,t*2,'#8a4ad0','#5a2a9a',620,1150)
    banana(c,560,1430+10*abs(math.sin(t*8)),1.3,t,'D',rot=4*math.sin(t*6),look=.4,l=(-60,-90),r=(70,-110)); straw(c,840,1450,1.15,t,'C' if t<n else 'G',look=-.8,smile=-.6,mood=1,rot=0 if t<n else 8*math.sin(t*14),r=(50,30),l=(-40,-60))
    me(c,215,1745,1.35,t,m,look=(.9,-.3),lh=(-60,50),rh=(110,-100+wave_(t)),mood=.7,smile=.3,blink=False)
    tag(c,'BERRY',300,190,-1,t,'#ffffff','#2f8f5b',x=350); tag(c,'NOT A BERRY',480,110,-1,t,'#ffffff','#e2392f',x=700,rot=3); poly(c,[(500,560),(560,560),(545,690),(590,690),(520,780),(450,690),(500,690)],'#2f8f5b',9); poly(c,[(835,560),(895,560),(890,850),(935,850),(862,940),(790,850),(840,850)],'#e2392f',9)
def s1(c,t,u,m):
    o=w('ovary')-.45; h=w('hides')-.1; room(c,t,('#2f6a8a','#8ac0c9'),('#7a94a0','#4a5f6a'),deco='tile'); box(c,410,540,600,840,'#fffaf0',16)
    if t<h:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(416,546,588,828)); z=lerp(1,1.5,smooth(prog(t,o,o+.4)))
        with at(c,710,1170,z*1.15):
            curve(c,[(0,600),(0,0)],30); curve(c,[(0,600),(0,0)],16,'#4aa53a')
            for k in range(6): an=math.pi*(1+k/5); oval(c,215*math.cos(an),-120+190*math.sin(an),88,76,['#ff9ac0','#ffb8d4'][k%2],11)
            p=1+.08*math.sin(t*9)*(t>o); 
            with at(c,0,0,p): blob(c,[(0,20),(-90,0),(-110,-90),(-40,-180),(-18,-260),(18,-260),(40,-180),(110,-90),(90,0)],'#8fce5a',12); eyes(c,0,-80,1.4); mouth(c,0,-26,50,np.array(MS['X']),.9,7,INK)
        c.restore();
    else:
        k=pop(t,h,.3)
        with at(c,710,960,k*1.18): circ(c,0,0,230,'#d8406a',14); circ(c,0,0,190,'#ffb8c8',7); [blob(c,[(95*math.cos(a)-0,95*math.sin(a)-46),(95*math.cos(a)-30,95*math.sin(a)+10),(95*math.cos(a),95*math.sin(a)+36),(95*math.cos(a)+30,95*math.sin(a)+10)],'#8a5a34',8) for a in[j*math.pi/3+t*.5 for j in range(6)]]
    me(c,215,1740,1.35,t,m,look=(.9,-.4),lh=(-60,60),rh=(100,-130+wave_(t,6)),mood=.1,smile=.6)
    tag(c,'BERRY RULES',300,150,A[1],t,'#ffffff') if t<o else tag(c,'1. ONE OVARY',300,150,o,t,'#FFE14D') if t<h else tag(c,'2. SEEDS INSIDE',300,150,h,t,'#FFE14D')
def s2(c,t,u,m):
    b,to,b2,ml=w('Berry',3)-.1,w('Tomato')-.1,w('Berry',4)-.1,w('Even')-.02; b3=w('berry',5)-.15
    if t<to: burst(c,t*2,'#4ac0b0','#1f7a80',640,1150); banana(c,680,1450,1.6,t,'D',look=-.4,rot=3*math.sin(t*8),l=(-60,-60),r=(80,-90)); stamp(c,'BERRY',690,560,t,b,'#2f8f5b',190)
    elif t<ml: burst(c,t*2,'#ffb84a','#d97a1e',640,1150); tomato(c,680,1450,1.62*pop(t,to,.2),t); stamp(c,'BERRY',650,640,t,b2,'#2f8f5b',190,8)
    else:
        q=prog(t,ml+.1,w('watermelon')); sh=(1-prog(t,w('watermelon'),w('watermelon')+.4))*(q>=1); cam(c,1,540+boil(t*4,1,26*sh),960+boil(t*4,2,26*sh)); land(c,t,y=1300); melon(c,690,lerp(300,1470,q*q),1.05,t,'D'); stamp(c,'STILL A BERRY',560,620,t,b3,'#2f8f5b',130)
        [circ(c,690+e*(250+300*prog(t,w('watermelon'),w('watermelon')+.4)),1450-60*prog(t,w('watermelon'),w('watermelon')+.4),50*sh,'#ffffff',0) for e in(-1,1)] if sh>0 else 0
    j=0 if t<ml else 70*math.sin(prog(t,w('watermelon'),w('watermelon')+.35)*math.pi)
    me(c,215,1740-j,1.35,t,m,look=(.9,-.5),lh=(-60,50) if t<ml else (-70,-90),rh=(100,-110),mood=.3 if t<ml else 1,smile=.7 if t<ml else -.4); t<b and tag(c,'BANANA?',300,170,A[2],t,'#ffffff'); to<t<b2 and tag(c,'TOMATO?',300,170,to,t,'#ffffff')
def s3(c,t,u,m):
    o=w('outside')-.3; n=w('not',-1)-.15; burst(c,t,'#5aa0e8','#2a5aa8',690,1100) if t<n else burst(c,t*3,'#ffb84a','#c2392f',690,1100); cam(c,1+.07*smooth(prog(t,A[3],o)),600,1000)
    straw(c,730,1470,1.95,t,'X' if t<o else 'F' if t<n else 'D',look=-.7,smile=.3 if t<o else -.7,mood=0 if t<o else 1,legs=False,rot=0 if t<n else 4*math.sin(t*20))
    if o<t<n: [c.drawCircle(730+a*1.95,1470+b*1.95,34+8*math.sin(t*12),line('#ffffff',10)) for a,b in DOTS]
    me(c,250,1745,1.3,t,m,look=(.9,-.4),lh=(-60,60),rh=(120,-150),mood=.2 if t<n else 1,smile=.2 if t<n else -.5,blink=False)
    hx,hy=250+1.3*150,1745-1.3*398
    c.drawLine(hx,hy,hx+30,hy-60,line(INK,30)); c.drawLine(hx,hy,hx+30,hy-60,line('#8a5a34',14)); c.drawCircle(hx+66,hy-130,76,fill('#d8f4ff',.45)); c.drawCircle(hx+66,hy-130,76,line(INK,22)); c.drawCircle(hx+66,hy-130,76,line('#c9ced8',9))
    tag(c,'THE SUSPECT',300,150,A[3],t,'#ffffff') if t<o else tag(c,'SEEDS: OUTSIDE',300,150,o,t,'#FFE14D') if t<n else tag(c,'NOT EVEN SEEDS!',300,146,n,t,'#ffffff','#e2392f')
def s4(c,t,u,m):
    f=w('whole')-.1; sd=w('own')-.05; z=lerp(.75,1,out(prog(u,0,.5))); full(c,('#f04a50','#b81c2c')); cam(c,z,600,1050)
    for k in range(30):
        x,y=(k%6)*300-300+(150 if (k//6)%2 else 0),(k//6)*380+80
        if abs(x-650)+abs(y-1050)<520: continue
        c.drawOval(skia.Rect.MakeXYWH(x-70,y-90,140,190),fill('#8a1020',.5)); oval(c,x,y,44,66,'#ffd86a',10)
    c.drawOval(skia.Rect.MakeXYWH(370,680,620,790),fill('#8a1020',.55)); k=pop(t,f,.3)
    oval(c,680,1070,235,330,'#ffd86a',15); curve(c,[(560,860),(530,960),(530,1080)],20,'#fff3c4')
    if t<sd: eyes(c,680,1010,2.6*max(.8,k),-.6); mouth(c,680,1180,130,np.array(MS['X' if t<f else 'D']),.9,11,INK); 
    else:
        q=pop(t,sd,.25); oval(c,680,1070,190*q,280*q,'#fff0b8',11); blob(c,[(680,1070-190*q),(680-120*q,1070+30*q),(680,1070+180*q),(680+120*q,1070+30*q)],'#a86a34',12); eyes(c,680,1050,1.6*q); mouth(c,680,1130,60*q,np.array(MS['D']),.8,8,INK)
    if t>f and t<sd: [c.drawLine(680+math.cos(a)*300,1070+math.sin(a)*400,680+math.cos(a)*360,1070+math.sin(a)*470,line('#ffffff',14)) for a in[j*math.pi/6+t for j in range(12)]]
    me(c,215,1740,1.3,t,m,look=(.9,-.4),lh=(-60,60) if t<f else (-60,-120),rh=(110,-90),mood=.6,smile=.4); tag(c,'ONE TINY DOT',300,150,A[4],t,'#ffffff') if t<f else tag(c,'A WHOLE FRUIT',300,150,f,t,'#FFE14D') if t<sd else tag(c,'SEED IS IN HERE',300,140,sd,t,'#ffffff','#2f8f5b')
def s5(c,t,u,m):
    r=w('swollen')-.35; k=smooth(prog(t,r,r+.75)); land(c,t,y=1330); 
    if t<w('just')-.1: straw(c,690,1450,1.7,t,'F',look=-.7,smile=-.4,mood=1); tag(c,'THE RED PART',300,150,A[5],t,'#ffffff')
    else: flower(c,690,1520,1.14,t,k,1-prog(t,r,r+.9),k); tag(c,'A FLOWER...',300,160,w('just')-.1,t,'#ffffff') if t<r+.3 else tag(c,'WITH A BIG BOTTOM',300,126,r+.3,t,'#FFE14D')
    me(c,215,1740,1.35,t,m,look=(.9,-.4),lh=(-60,60),rh=(110,-70) if t<r else (40,-100),mood=.4 if t<r else 1,smile=.3 if t<r else -.3)
def s6(c,t,u,m):
    b=w('banana',-1)-.15; sm=w('smoothie')-.1; room(c,t,('#e88a5a','#f8c88a'),('#e0c8a0','#a88860'),y=1480,deco='tile') if t<b else burst(c,t*3,'#ffb0d0','#d9508a',680,1000)
    v=boil(t*3,4,5) if sm<t<b else 0
    with at(c,700+v,1480):
        if t<b:
            box(c,-170,-150,340,170,'#4a5568',20,13); circ(c,0,-66,42,'#e2392f',9); poly(c,[(-250,-760),(250,-760),(180,-160),(-180,-160)],'#dff4fb',13); straw(c,-100,-190,.8,t,'C',smile=-.6,mood=1,legs=False,rot=-14); rasp(c,110,-190,.85,t); banana(c,40,-330,.85,t,'X',look=-.3,rot=10,l=(-60,-20),r=(60,-40)); c.drawPath(path([(-250,-760),(250,-760),(180,-160),(-180,-160)],True),line('#ffffff',7,.6)); poly(c,[(-250,-560),(-370,-540),(-350,-300),(-215,-330),(-222,-380),(-300,-360),(-310,-490),(-240,-500)],'#4a5568',10)
        else: banana(c,0,-20,1.75*pop(t,b,.3),t,'D',look=-.3,hatf=crown,rot=5*math.sin(t*7),l=(-50,-110),r=(90,-130)); 
    if t>b:
        for k in range(26): box(c,(k*173)%1080,(k*211+t*600)%1900-60,22,34,['#FFE14D','#4ac0b0','#ffffff','#8a4ad0'][k%4],4,5)
    me(c,215,1745,1.35,t,m,look=(.9,-.5),lh=(-60,60) if t<b else (-70,-130),rh=(100,-90) if t<b else (60,-140),mood=.3,smile=1); tag(c,'FIND THE BERRY',300,146,A[6],t,'#ffffff') if t<b else tag(c,'TRUE BERRY',300,190,b,t,'#ffffff','#2f8f5b')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6])
if __name__=='__main__': cli('banana_berry',draw,X.dur)
