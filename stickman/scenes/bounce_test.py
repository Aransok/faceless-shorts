from stickman.kit import *
X=T('bounce_test'); w=X.word; A=[l[0] for l in X.lines]
RED='#d8203a'
def hop(t,f=1.6,ph=0.):
    """height 0..1 and squash of something that bounces"""
    v=(t*f+ph)%1; h=4*v*(1-v); return h,lerp(.74,1.06,clamp(h*3))
def berry(c,x,y,s=1.,t=0,face='D',look=0,q=1.,rot=0,mood=None,hatf=None,ring=False,shades=False,smile=1,co=RED):
    """x,y = bottom centre, q = squash"""
    with at(c,x,y,s/q**.5,0,s*q):
        c.translate(0,-120); c.rotate(rot); circ(c,0,0,122,co,13); c.drawCircle(-10,-12,100,fill(mix(co,'#ffffff',.12))); c.drawOval(skia.Rect.MakeXYWH(-84,-88,54,38),fill('#ffffff',.75)); poly(c,[(-26,-116),(-34,-140),(-10,-128),(0,-148),(10,-128),(34,-140),(26,-116)],'#7a1a2a',7)
        if shades: box(c,-76,-44,66,46,INK,14,6); box(c,10,-44,66,46,INK,14,6); c.drawLine(-12,-28,12,-28,line(INK,11))
        else: eyes(c,0,-18,1.5,look)
        mood is not None and [c.drawLine(e*66,-62+mood*9,e*20,-62-mood*9,line(INK,11)) for e in(-1,1)]; mouth(c,0,40,76,np.array(MS[face]),smile,8,INK)
        if ring: c.drawArc(skia.Rect.MakeXYWH(-150,10,300,110),-12,204,False,line(INK,54)); c.drawArc(skia.Rect.MakeXYWH(-150,10,300,110),-12,204,False,line('#ffd23c',34))
        if hatf: c.translate(0,-116); hatf(c)
def splat(c,x,y,s=1.,t=0,k=1.):
    """the bad one: a soft flat puddle with a face"""
    with at(c,x,y,s,0,s):
        blob(c,[((1.+.24*(j%2))*210*k*math.cos(j*math.pi/9),-30+(1.+.24*(j%2))*58*math.sin(j*math.pi/9)) for j in range(18)],'#8a2438',12); blob(c,[(-130,-30),(-100,-96),(0,-118),(100,-96),(130,-30),(0,0)],'#a8324a',11); eyes(c,0,-66,1.3); [c.drawLine(e*58,-98,e*20,-110,line(INK,10)) for e in(-1,1)]; mouth(c,0,-28,60,np.array(MS['X']),-.9,8,INK)
        [circ(c,q*(190+50*j)*k,-60-70*j*k,16-4*j,'#8a2438',6) for q in(-1,1) for j in(0,1)]
def grad_cap(c,s=1,co=None):
    with at(c,0,0,1): box(c,-62,-30,124,50,'#2a2f45',8,9); poly(c,[(-130,-36),(0,-84),(130,-36),(0,8)],'#2a2f45',10); curve(c,[(0,-38),(84,-20),(94,40)],8,'#ffd23c'); circ(c,94,48,12,'#ffd23c',5)
def wood(c,x,y,w_=620): box(c,x-w_/2,y,w_,56,'#c98a4e',8,13); c.drawLine(x-w_/2+30,y+28,x+w_/2-40,y+28,line('#8a5528',6)); [box(c,x+q*w_*.38-20,y+56,40,260,'#8a5528',4) for q in(-1,1)]
def dust(c,x,y,h,s=1): 
    if h<.25: [curve(c,[(x+q*150*s,y-10),(x+q*(190+60*h)*s,y-30),(x+q*(230+120*h)*s,y-16-90*h)],11,'#ffffff') for q in(-1,1)]
def shape(c,x,y,s,t,q=1.,rot=0,mark=False):
    """the fruit before we know it"""
    with hidden(c): berry(c,x,y,s,t,q=q,rot=rot)
    c.drawArc(skia.Rect.MakeXYWH(x-92*s,y-(120+92)*s*q,184*s,184*s*q),190,70,False,line('#6a5a80',12*s))
    if mark: text(c,'?',x,y-(120-52)*s*q,'big',150*s,'#FFE14D')
def flat(c,x,y,s,t,k=1.):
    with hidden(c): splat(c,x,y,s,t,k)
    [(c.drawLine(x+e*34*s-13*s,y-82*s,x+e*34*s+13*s,y-56*s,line('#FFE14D',9*s)),c.drawLine(x+e*34*s+13*s,y-82*s,x+e*34*s-13*s,y-56*s,line('#FFE14D',9*s))) for e in(-1,1)]
def grape(c,x,y,s,t,look=0):
    with at(c,x,y,s,4*math.sin(t*6)):
        curve(c,[(0,-330),(10,-390),(50,-420)],18); blob(c,[(0,-340),(70,-400),(150,-370),(110,-320)],'#5fae45',9)
        for a,b in((-100,-280),(0,-300),(100,-280),(-120,-200),(120,-200),(-60,-130),(60,-130),(0,-60),(0,-200)): circ(c,a,b,64,'#8a4ad0',10)
        eyes(c,0,-214,1.5,look); mouth(c,0,-156,60,np.array(MS['D' if int(t*7)%2 else 'B']),.8,7,INK)
def cherry(c,x,y,s,t,look=0):
    with at(c,x,y,s,4*math.sin(t*6+1)):
        [curve(c,[(q*100,-180),(q*70,-330),(20,-430)],14,'#3f7d3c') for q in(-1,1)]; blob(c,[(20,-430),(90,-480),(170,-440),(110,-400)],'#5fae45',9)
        for q in(-1,1): circ(c,q*104,-100,104,'#e2392f',12); c.drawOval(skia.Rect.MakeXYWH(q*104-70,-178,44,28),fill('#ffffff',.7)); eyes(c,q*104,-116,1.1,look); mouth(c,q*104,-64,50,np.array(MS['D' if int(t*7+q)%2 else 'B']),.8,7,INK)
def nope(c,x,y,t,t0,r=210):
    if t>t0:
        k=pop(t,t0,.2); [(c.drawLine(x-r*k,y-q*r*k,x+r*k,y+q*r*k,line(INK,52)),c.drawLine(x-r*k,y-q*r*k,x+r*k,y+q*r*k,line('#e2392f',32))) for q in(-1,1)]
def jar(c,x,y,s,t,face='D',k=1.):
    """jelly jar, k = how full"""
    with at(c,x,y,s,3*math.sin(t*5)):
        box(c,-150,-330,300,330,'#e8f4ff',46,13); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-138,-318,276,306),38,38),skia.ClipOp.kIntersect,True); blob(c,[(-170,40),(-170,-290*k),(-80,-290*k+12*math.sin(t*9)),(0,-290*k-10*math.sin(t*9)),(80,-290*k+12*math.sin(t*9)),(170,-290*k),(170,40)],'#c21f3a',8); c.restore(); box(c,-168,-396,336,76,'#ffd23c',16,12)
        eyes(c,0,-226,1.6,-.4); mouth(c,0,-160,84,np.array(MS[face]),1,9,INK); box(c,-100,-84,200,58,'#fff6e6',8,8); text(c,'JELLY',0,-38,'big',52,INK)
def s0(c,t,u,m):
    burst(c,t*4,'#ffc93c','#e8743a',690,1200); h,q=hop(t,1.45,.33); wood(c,690,1560); shape(c,690,1560-430*h,1.7,t,q,10*math.sin(t*5),True); dust(c,690,1560,h)
    me(c,225,1780,1.4,t,m,look=(.9,.5-h),lh=(-60,60),rh=(110,-90),mood=.5,smile=.7,blink=False); tag(c,'WHICH FRUIT IS IT?',300,136,-1,t,'#ffffff'); tag(c,'BOUNCE TEST',440,106,-1,t,'#ffffff','#2f8f5b',rot=2)
def s1(c,t,u,m):
    sp=w('splat')-.12
    if t<sp-.25:
        burst(c,t*4,'#5ac07a','#1f6a4a',690,1200); h,q=hop(t,1.9); wood(c,690,1560); shape(c,690,1560-380*h,1.6,t,q); dust(c,690,1560,h); tag(c,'BOUNCE = GOOD',300,150,A[1],t,'#ffffff','#2f8f5b')
    else:
        burst(c,t*4,'#8a9ab8','#3a4468',690,1200); k=prog(t,sp-.25,sp+.05); cam(c,1.08-.06*prog(t,sp,sp+.25),540+boil(t*4,3,10*prog(t,sp,sp+.05)*(1-prog(t,sp+.1,sp+.5))),960); wood(c,690,1560)
        if k<1: shape(c,690,lerp(600,1560,k**2),1.5,t)
        else: flat(c,690,1556,1.45,t,back(prog(t,sp+.05,sp+.3)))
        tag(c,'SPLAT = OUT',300,180,sp,t,'#ffffff','#e2392f')
    me(c,215,1780,1.35,t,m,look=(.9,-.2) if t<sp else (.9,.4),lh=(-60,60) if t<sp else (-60,-110),rh=(100,-90) if t<sp else (70,-120),mood=.1 if t<sp else 1,smile=.9 if t<sp else -.6)
def s2(c,t,u,m):
    g=w('grape'); ch=w('cherry'); k=w('And')-.05
    if t<k:
        full(c,('#5a3a8a','#c08ad0') if t<w('It',1 if 0 else 0)+9 and t<ch-.55 else ('#b8453a','#f0a060')); ground(c,1560,('#8d6a4c','#5a3d2a'))
        if t<ch-.55: grape(c,690,1640,1.75,t,-.5); nope(c,690,1260,t,g+.02,230); tag(c,'A GRAPE?',300,190,A[2],t,'#ffffff')
        else: cherry(c,690,1640,1.6,t,-.5); nope(c,690,1380,t,ch+.02,230); tag(c,'A CHERRY?',300,190,ch-.55,t,'#ffffff')
    else:
        room(c,t,('#4a5a8a','#9ab0d0'),('#6b6478','#3a3448'),y=1560,deco='tile'); box(c,420,640,330,210,'#8a90a8',16,13); poly(c,[(450,850),(720,850),(640,960),(530,960)],'#6b7288',12); text(c,'SORTER',585,770,'big',84,'#ffffff')
        with at(c,560,1400,1,-8): box(c,-180,-20,330,44,'#c98a4e',8,12)
        box(c,770,1230,36,330,'#8a90a8',6,11); box(c,830,1420,330,150,'#b98a4e',6,12); text(c,'GOOD',965,1525,'big',80,INK); box(c,395,1480,300,110,'#7a5a5a',6,12)
        for j in range(5):
            v=(t*.95+j/5)%1
            if j==2:  # the soft one never clears the wall
                y=lerp(960,1385,clamp(v*2.6)**2); v<.42 and shape(c,600,y,.42,t); v>=.42 and flat(c,600,1400,.5,t)
            elif v<.38: shape(c,590,lerp(960,1385,(v/.38)**2),.42,t)
            else: z=(v-.38)/.62; shape(c,lerp(590,985,z),1385-760*z*(1-z)*1.15+30*z,.42,t,rot=z*300)
        box(c,830,1450,330,120,'#b98a4e',6,12); text(c,'GOOD',965,1540,'big',80,INK)
        tag(c,'STILL USED',300,200,k,t,'#ffffff','#2f8f5b')
    me(c,205,1790,1.35,t,m,look=(.9,-.3),lh=(-50,60),rh=(100,-80+wave_(t,12)),mood=.3,smile=.4)
def s3(c,t,u,m):
    r_=w('cranberry')-.12; b=w('But')-.06; burst(c,t*3,'#ff9ab0' if t<b else '#8a6af0','#a81f3a' if t<b else '#33205e',690,1200); h,q=hop(t-r_,1.15 if t<b else 1.9); cam(c,1+.06*prog(t,r_,r_+.2)*(1-prog(t,r_+.2,r_+.7)),540,960)
    if t<r_: shape(c,690,1580,1.9,t,1+.05*math.sin(t*30),0,True)
    else: berry(c,690,1580-(90 if t<b else 260)*h,1.9*lerp(1.25,1,pop(t,r_,.3)),t,'D',look=-.4,q=q); dust(c,690,1580,h,1.2)
    me(c,210,1780,1.35,t,m,look=(.9,-.3),lh=(-60,-110) if t>r_ else (-60,60),rh=(80,-120),mood=.9,smile=.7 if t<b else -.1); tag(c,'IT IS...',300,190,A[3],t,'#ffffff') if t<r_ else tag(c,'THE CRANBERRY!',300,150,r_,t,'#ffffff','#e2392f') if t<b else tag(c,'BUT HOW?',300,210,b,t,'#FFE14D')
def s4(c,t,u,m):
    b=w('pockets')-.05; f=w('four')-.1
    if t<b:
        full(c,('#ffe0b0','#f0a070')); cam(c,1.03-.03*prog(u,0,.4),540,960); circ(c,665,1040,360,RED,18); circ(c,665,1040,318,'#ffe3e0',10)
        for k,(a,d) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1))):
            g=pop(t,f+k*.17,.2) if t>f+k*.17 else .0; x,y=665+a*125,1040+d*125; circ(c,x,y,104,'#fff6f2' if g==0 else '#8fdcff',10); g and (c.drawOval(skia.Rect.MakeXYWH(x-60,y-70,44,30),fill('#ffffff',.9)),text(c,str(k+1),x,y+46,'big',130*g,'#ffffff',1,10,INK)); [oval(c,x+e*16-a*92,y-d*82,9,15,'#c98a4e',4) for e in(-1,)]
        tag(c,'INSIDE',300,210,A[4],t,'#ffffff') if t<f else tag(c,'4 AIR POCKETS',300,160,f,t,'#FFE14D'); me(c,190,1810,1.25,t,m,look=(.9,-.7),lh=(-50,60),rh=(100,-110),mood=.5,smile=.5)
    else:
        v=(t-b)*1.9+.12; h,q=hop(v,1,0); land(c,t*6,y=1480,clouds=4); [c.drawLine(x-((t*1300+x*3)%1500)+900,y,x-((t*1300+x*3)%1500)+1040,y,line('#ffffff',10,.6)) for x,y in((0,900),(300,1120),(700,1350),(500,760))]
        y=1640-330*h; shadow(c,560,1650,420*(1-.5*h)); guy(c,540,y-330*q,1.35,t,m,look=(.5,-.2),lh=(-110,-110-50*h),rh=(110,-110-50*h),lf=(-95,60),rf=(95,60),hip=100,mood=.6,smile=1,blink=False); berry(c,540,y,1.65,t,'D',q=q,look=.5); dust(c,540,1640,h,1.1); tag(c,'BOING!',300,240,b,t,'#FFE14D')
def s5(c,t,u,m):
    fl=w('float')-.35; fd=w('farmers')-.1; sc=w('scoop')-.2
    full(c,('#5cb8e8','#bfe6ef','#fff3d0')); c.drawCircle(860,640,95,fill('#fff8df')); [poly(c,[(x-120,1080),(x,820-40*(j%2)),(x+120,1080)],'#3f7d4c',10) for j,x in enumerate(range(-60,1200,150))]
    if t<fd:
        waves(c,t,1130,('#3fa4d8','#15608f')); dv=prog(t,A[5],fl); 
        for j,(x,y,s) in enumerate(((680,1420,1.15),(930,1290,.72),(480,1260,.6))): yy=y+18*math.sin(t*4+j)-(1-out(prog(t,A[5]-.1+j*.1,fl+.1)))*-300; berry(c,x,yy,s,t,'X',shades=True,ring=True,rot=6*math.sin(t*3+j))
        waves(c,t+1,1430,('#2f8fc0','#15507f')); tag(c,'AIR INSIDE...',300,170,A[5],t,'#ffffff') if t<fl else tag(c,'POOL PARTY',300,200,fl,t,'#FFE14D'); me(c,200,1800,1.3,t,m,look=(.9,-.3),lh=(-60,-100),rh=(100,-90),hatfn=hat,mood=.1,smile=1)
    else:
        r=out(prog(t,fd,fd+.6)); ground(c,1080,('#7cb85a','#3f7d3c')); [curve(c,[(k*120-20,1900),(k*120,1500),(k*104+30,1130)],14,'#2f6d3c') for k in range(10)]; y=lerp(1950,1130,r)
        waves(c,t,y,('#3fa4d8','#15608f'))
        for k in range(64):
            rw=k//9; x=(k%9)*135-20+67*(rw%2)+10*math.sin(t*2+k); yy=y+70+rw*92+10*math.sin(t*4+k); s_=.34+.05*rw; yy<2100 and (circ(c,x,yy,s_*122,[RED,'#b8182e','#e8485a'][k%3],8),c.drawCircle(x-s_*40,yy-s_*40,s_*20,fill('#ffffff',.8)))
        px,py=360,1790; sw=prog(t,sc,sc+.35); hx,hy=lerp(620,560,sw),lerp(1560,1240,back(sw)); me(c,px-120,py,1.4,t,m,look=(.9,-.2 if t<sc else -.5),lh=((hx-240)/1.4*.45+10,(hy-py)/1.4+240),rh=((hx-240)/1.4*.62-30,(hy-py)/1.4+262),mood=.3,smile=1)
        c.drawLine(hx-210,hy+70,hx+190,hy-30,line(INK,28)); c.drawLine(hx-210,hy+70,hx+190,hy-30,line('#d9a050',13)); nx,ny=hx+290,hy-40
        if t>sc: [circ(c,nx-80+(j%4)*54,ny-10-(j//4)*44,36,[RED,'#e8485a'][j%2],7) for j in range(11)]
        blob(c,[(nx-130,ny),(nx+130,ny),(nx+80,ny+140),(nx-80,ny+140)],'#e8f4ff',11); [c.drawLine(nx-90+j*45,ny+10,nx-60+j*30,ny+130,line(INK,5)) for j in range(5)]; c.drawOval(skia.Rect.MakeXYWH(nx-136,ny-24,272,48),line(INK,13))
        t>sc and [c.drawLine(nx-80+j*50,ny+150+((t*500+j*40)%170),nx-80+j*50,ny+180+((t*500+j*40)%170),line('#8fdcff',10)) for j in range(4)]
        tag(c,'FLOOD THE FIELD',300,150,fd,t,'#ffffff') if t<sc else tag(c,'SCOOP!',300,230,sc,t,'#FFE14D')
def s6(c,t,u,m):
    sm=w('Some')-.1; je=w('jelly')-.55
    if t<sm:
        burst(c,t*2,'#8a9ab8','#3a4468',690,1300); wood(c,690,1560); splat(c,690,1556,1.45,t,1); tag(c,'AND THE SPLATS?',300,140,A[6],t,'#ffffff')
        [curve(c,[(600+q*180+10*math.sin(t*9),1380-((t*260+q*90)%260)),(600+q*180+30,1350-((t*260+q*90)%260))],10,'#8fdcff') for q in(0,1)] if 0 else None
    else:
        burst(c,t*3,'#ffd23c','#e8703a',690,1200); k=smooth(prog(t,sm,je+.2)); box(c,380,1560,900,70,'#c98a4e',10,13); c.drawRect(skia.Rect.MakeLTRB(420,1630,1400,2300),fill('#8a5528')); jar(c,720,1562,1.7,t,'D' if t>je else 'X',lerp(.15,1,k))
        if k<1: [splat(c,720+60*math.sin(j*2),lerp(560,900,(t*2.6+j/2)%1),.42,t) for j in range(2)]
        if t>je: [box(c,(j*173)%1080,(j*211+t*700)%1900-60,22,34,['#e2392f','#4ac0b0','#ffffff','#8a4ad0'][j%4],4,5) for j in range(26) if not 430<(j*173)%1080<1010]
        tag(c,'NEW JOB...',300,180,sm,t,'#ffffff') if t<je else tag(c,'JELLY!',300,240,je,t,'#ffffff','#e2392f')
    me(c,205,1790,1.35,t,m,look=(.9,-.3) if t<w('jelly')+.5 else (0,0),lh=(-60,60) if t<je else (-60,-120),rh=(95,-80) if t<je else (70,-130),mood=.9 if t<sm else .2,smile=-.4 if t<sm else 1)
draw=play(X,[s0,s1,s2,s3,s4,s5,s6],{0:1740,1:1740,2:1740,3:1740,4:1750,5:1760,6:1745})
if __name__=='__main__': cli('bounce_test',draw,X.dur)
