from stickman.kit import *
X=T('popcorn_bomb'); w=X.word; A=[l[0] for l in X.lines]
def drop(c,x,y,s,t,face='X',k=0):
    with at(c,x,y+6*math.sin(t*5+k),s): blob(c,[(0,-100),(46,-20),(50,30),(0,62),(-50,30),(-46,-20)],'#4fb4ee'); eyes(c,0,0,.8); mouth(c,0,32,36,np.array(MS[face]),.7,5,INK)
def steam(c,x,y,s,t,k=0):
    with at(c,x+boil(t*3,k,9),y+boil(t*3,k+5,9),s): 
        for q,(dx,dy,r) in enumerate(((-52,10,44),(52,10,44),(0,-34,56),(0,24,50))): circ(c,dx,dy,r+4*math.sin(t*9+q+k),'#ffffff',9)
        for dx,dy,r in((-40,6,36),(40,6,36),(0,-26,46),(0,20,44)): c.drawCircle(dx,dy,r,fill('#ffffff'))
        eyes(c,0,-8,.9); [c.drawLine(e*46,-44,e*12,-30,line(INK,9)) for e in(-1,1)]; mouth(c,0,34,44,np.array(MS['B']),-.5,5,INK)
def kernel(c,x,y,s=1.,t=0,face=None,cut=False,shake=0,heat=0.,crack=0.,mood=0):
    """x,y = bottom centre, 300 wide, 400 high"""
    with at(c,x+boil(t*4,1,shake),y+boil(t*4,2,shake),s,boil(t*4,3,shake*.25)):
        P=[(0,0),(-70,-20),(-140,-150),(-150,-290),(-80,-390),(0,-400),(80,-390),(150,-290),(140,-150),(70,-20)]; blob(c,P,mix('#f7b81e','#f0562a',heat),14); blob(c,[(0,-14),(-46,-30),(-54,-96),(0,-124),(54,-96),(46,-30)],'#fff0c4',8)
        if cut: blob(c,[(px*.78,-205+(py+205)*.80) for px,py in P],'#8a4f12',9); blob(c,[(px*.70,-205+(py+205)*.73) for px,py in P],'#fff0c4',0)
        else: curve(c,[(-104,-300),(-96,-340),(-58,-362)],16,'#ffffff')
        if crack>0:
            for p in([(-10,-400),(20,-350),(-24,-310),(14,-268)],[(90,-380),(70,-330),(104,-300)],[(-120,-340),(-84,-310),(-112,-270)]): n=max(2,int(len(p)*min(1,crack)+.5)); c.drawPath(path(p[:n]),line(INK,15)); c.drawPath(path(p[:n]),line('#ffffff',5))
        if face: 
            eyes(c,0,-226,1.7); mouth(c,0,-150,84,np.array(MS[face]),-.6 if mood else .7,8,INK)
            if mood: [c.drawLine(e*76,-262+20*0,e*24,-286,line(INK,12)) for e in(-1,1)]
def flake(c,x,y,s=1.,t=0,face=None,g=1.,rot=0,smile=.8):
    """popped, x,y = centre, g 0..1 how far it has grown"""
    B=((-120,30,92),(118,40,96),(-84,-88,96),(80,-100,98),(0,-140,84),(0,88,100),(0,0,120))
    with at(c,x,y,s,rot):
        blob(c,[(-60,130),(-30,90),(50,96),(70,140),(20,196),(-36,190)],'#d98a1a',10)
        for dx,dy,r in B: circ(c,dx*g,dy*g,max(6,r*g),'#fffbe8',20)
        for dx,dy,r in B: c.drawCircle(dx*g,dy*g,max(6,r*g),fill('#fffbe8'))
        for dx,dy,r in((-110,40,60),(120,56,64),(8,110,66)): c.drawArc(skia.Rect.MakeXYWH(dx*g-r*g,dy*g-r*g,2*r*g,2*r*g),30,110,False,line('#e8cf8a',12))
        if face: eyes(c,0,-24,1.7); mouth(c,0,56,90,np.array(MS[face]),smile,8,INK)
def fire(c,x,y,s,t,n=5,wd=110):
    for k in range(n):
        h=230+50*math.sin(t*13+k*2.1); X_=x+(k-(n-1)/2)*wd*s
        blob(c,[(X_-70*s,y),(X_-50*s,y-h*.5*s),(X_+14*math.sin(t*9+k)*s,y-h*s),(X_+56*s,y-h*.45*s),(X_+70*s,y)],'#ff7a1f',9); blob(c,[(X_-34*s,y),(X_,y-h*.55*s),(X_+34*s,y)],'#ffe14d',0)
def kitchen(c,t,a=('#2f6f7a','#79b8b0')): room(c,t,a,('#a8703f','#6b4426'),y=1420,deco='tile')
def s0(c,t,u,m):
    b=1-prog(u,.1,.9); cam(c,1.03+.04*prog(t,0,1.8),540+boil(t*4,1,22*b),960+boil(t*4,2,22*b)); kitchen(c,t); boom(c,690,1080,lerp(430,540,out(prog(t,0,.4)))+14*math.sin(t*16),t)
    for k in range(14): an=k*.449+.2; d=430+((t*620+k*97)%520); circ(c,690+d*math.cos(an),1080+d*math.sin(an),22,['#f7b81e','#fffbe8'][k%2],6)
    flake(c,700,1080,1.18+.05*math.sin(t*11),t,'D' if t<.75 else 'C',rot=8*math.sin(t*9),smile=-.3)
    me(c,265,1740,1.4,t,m,look=(.9,-.4),lh=(-40,-140),rh=(70,-140),lean=-6,mood=1,smile=-.4,blink=False); tag(c,'BOOM!',310,240,-1,t,'#FFE14D'); tag(c,'YOUR SNACK EXPLODED',450,92,-1,t,INK,'#fff6e6',rot=2)
def s1(c,t,u,m):
    h=w('Heat')-.12; e=w('wants')-.1; kitchen(c,t,('#2f4a7a','#7a9ac9') if t<h else ('#7a2f2a','#d9764a'))
    if t<h:
        k=pop(t,A[1]-.08,.3); kernel(c,690,1740,2.3*lerp(.7,1,k),t,cut=True); [drop(c,690+dx,1740+dy*1.12,1.35*pop(t,w('water')-.1+i*.08),t,'X',i) for i,(dx,dy) in enumerate(((-105,-560),(105,-540),(0,-350)))]
        tag(c,'WATER INSIDE',300,150,w('water')-.1,t,'#8fdcff')
    else:
        fire(c,690,1790,1.5,t,5); kernel(c,690,1680,2.25,t,cut=True,shake=5 if t<e else 13,heat=.35)
        for i,(dx,dy) in enumerate(((-100,-530),(105,-510),(0,-320))): q=1+.16*abs(math.sin(t*10+i)) if t>e else 1; steam(c,690+dx,1680+dy*1.15,1.35*pop(t,w('steam')-.25+i*.06)*q,t,i) if t>w('steam')-.25 else drop(c,690+dx,1680+dy*1.15,1.35,t,'C',i)
        tag(c,'NOW IT IS STEAM',300,136,w('steam')-.1,t,'#ffffff') if t<e else tag(c,'LET US OUT!',300,180,e,t,'#ffffff','#e2392f')
    me(c,220,1740,1.35,t,m,look=(.9,-.3),lh=(-60,60),rh=(90,-70) if t<e else (60,-130),mood=.2 if t<h else .9,smile=.5 if t<h else -.4)
def s2(c,t,u,m):
    g=w('gives')-.12; z=lerp(1,1.12,smooth(prog(t,g,g+.4))); cam(c,z,560,1150); room(c,t,('#7a1f1a','#e8703a'),('#5a2a1a','#3a1a10'),deco='stripe'); fire(c,690,1800,1.4,t,5); kernel(c,655,1690,2.0,t,'B' if t<g else 'D',shake=8 if t<g else 20,heat=lerp(.3,.8,prog(u,0,1.2)),crack=prog(t,g,g+.3),mood=1)
    box(c,972,820,52,640,'#ffffff',26); v=prog(t,A[2],w('degrees')); c.drawRect(skia.Rect.MakeXYWH(986,lerp(1400,850,v),24,1440-lerp(1400,850,v)),fill('#e2392f')); circ(c,998,1470,52,'#e2392f')
    me(c,220,1740,1.35,t,m,look=(.9,-.4),lh=(-60,60),rh=(60,-120),mood=1,smile=-.5); tag(c,f'{int(lerp(20,180,v))}°C',310,230,A[2],t,'#FFE14D') if t<g else tag(c,'CRACK!',310,230,g,t,'#ffffff','#e2392f')
def s3(c,t,u,m):
    b=w('bursts')-.15; h=w('hardens')-.1
    if t<h:
        burst(c,t*3,'#ff8a3a','#b8321e',670,1120); g=out(prog(t,b,b+.55))
        if t<b: kernel(c,670,1530,2.0,t,'D',shake=16,heat=.8,crack=1)
        else: boom(c,670,1120,lerp(200,620,g),t); flake(c,670,1130,1.75,t,'D' if g>.6 else None,g=lerp(.25,1,g)); [poly(c,[(670+q*lerp(60,470,g)-60,1120+dy*lerp(.3,1,g)),(670+q*lerp(60,470,g)+40,1080+dy*lerp(.3,1,g)),(670+q*lerp(60,470,g)+20,1190+dy*lerp(.3,1,g))],'#f7a01e') for q,dy in((-1,-330),(1,-360),(1,300))]
        tag(c,'SOFT INSIDE' if t<b else 'INSIDE OUT',300,160,A[3] if t<b else b,t,'#ffffff'); me(c,200,1750,1.35,t,m,look=(.9,-.4),lh=(-50,-130),rh=(70,-120),mood=1,smile=-.2)
    else:
        k=pop(t,h,.3); room(c,t,('#4a3a7a','#9a86c9'),('#7a5a8a','#4a3560')); c.drawPath(path([(690,300),(330,1500),(1050,1500)],True),fill('#fff3b0',.25)); box(c,500,1480,380,330,'#f2ead8',8); box(c,460,1440,460,60,'#ffffff',8)
        text(c,'EXPLOSION',690,1730,'big',74,INK); flake(c,690,1190,1.4*lerp(1.2,1,k),t,'X',smile=1); [circ(c,690+430*math.cos(a+t*.5),1150+350*math.sin(a+t*.5),12+7*math.sin(t*8+a*5),'#FFE14D',5) for a in(3.6,4.4,5.3,6.1)]
        me(c,215,1750,1.35,t,m,look=(.9,-.4),lh=(-80,50),rh=(100,-90+wave_(t)),mood=.3,smile=.8); tag(c,'INSTANT STATUE',300,136,h,t,'#FFE14D')
def s4(c,t,u,m):
    b=w('butter')-.35; cam(c,1.02+.05*prog(t,b,b+.4)); cinema(c,t,seats=False); bucket(c,700,1760,2.7,t); kernels(c,700,1230,t,7,120); flake(c,700,1190,.62,t,'X',rot=5*math.sin(t*6))
    if t>b:
        k=out(prog(t,b,b+.35)); blob(c,[(620,860),(790,860),(770,760+330*k),(740,760+(380+16*math.sin(t*9))*k),(680,760+350*k),(640,760+300*k)],'#ffd21f',10); blob(c,[(490,1230),(570,1130),(700,1060),(840,1130),(910,1230),(850,1290),(790,1230),(730,1320),(660,1230),(590,1300)],'#ffd21f',10) if k>.8 else 0
        with at(c,706,850,1.2,0): box(c,-120,-90,240,110,'#ffe98a',14); text(c,'BUTTER',0,-10,'big',62,INK)
    me(c,220,1750,1.45,t,m,look=(.8,-.2) if t<b else (.6,-.7),lh=(-80,50),rh=(150,-20) if t<b else (45,-62),mood=.2,smile=1); flake(c,430 if t<b else 335,1400 if t<b else 1296,.24,t)
    tag(c,'DELICIOUS DANGER',290,122,A[4],t,'#FFE14D') if t<b else tag(c,'WORTH IT',290,190,b,t,'#ffffff')
draw=play(X,[s0,s1,s2,s3,s4])
if __name__=='__main__': cli('popcorn_bomb',draw,X.dur)
