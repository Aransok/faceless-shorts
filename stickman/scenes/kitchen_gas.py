from stickman.kit import *
X=T('kitchen_gas'); w=X.word; A=[l[0] for l in X.lines]
BULB=[(0,0),(-90,-6),(-170,-90),(-160,-200),(-70,-272),(-26,-330),(26,-330),(70,-272),(160,-200),(170,-90),(90,-6)]
def onion(c,x,y,s=1.,t=0,face='X',rot=0,angry=True,gloves=0,look=0):
    """x,y = bottom centre"""
    with at(c,x,y,s,rot):
        for q in(-26,0,26): curve(c,[(q*.5,-4),(q,14),(q*1.6,30)],8)
        for q in(-1,0,1): blob(c,[(q*14-12,-310),(q*34-8,-390-20*(q==0)),(q*50,-420+20*abs(q)),(q*14+14,-310)],'#7fb04a',8)
        blob(c,BULB,'#a8407e',13)
        for q in(-1,1): curve(c,[(q*14,-300),(q*66,-220),(q*88,-120),(q*40,-14)],8,'#d987b4')
        curve(c,[(-130,-180),(-112,-214),(-80,-236)],15,'#f3c6df')
        eyes(c,0,-150,1.7,look); angry and [c.drawLine(e*74,-204,e*20,-178,line(INK,13)) for e in(-1,1)]; mouth(c,0,-74,80,np.array(MS[face]),.7,8,INK)
        if gloves: [(curve(c,[(q*150,-120),(q*200,-90),(q*(215+30*math.sin(t*11+q)),-150)],15),circ(c,q*(222+30*math.sin(t*11+q)),-176,46,'#e2392f',10)) for q in(-1,1)]
def puff(c,x,y,s,t,k=0,co='#b9e05a',face=False,a=1):
    with at(c,x,y+10*math.sin(t*4+k),s):
        B=((-56,8,44),(56,8,46),(-4,-34,58),(4,28,48)); [circ(c,dx,dy,r+4*math.sin(t*6+k+dx),co,16) for dx,dy,r in B]; [c.drawCircle(dx,dy,r+4*math.sin(t*6+k+dx),fill(co)) for dx,dy,r in B]
        if face: eyes(c,0,-10,.95); [c.drawLine(e*48,-46,e*12,-32,line(INK,9)) for e in(-1,1)]; mouth(c,0,34,46,np.array(MS['X']),.9,6,INK)
def tears(c,x,y,s,t,n=1.,lx=0):
    """streams from the eyes of a me() at x,y,s"""
    ey=y-s*336
    for e in(-1,1):
        ex=x+s*(e*34+lx*13); d=s*300*n
        blob(c,[(ex-10,ey),(ex+10,ey),(ex+e*46+10,ey+d*.45),(ex+e*60+16+6*math.sin(t*20),ey+d),(ex+e*60-18,ey+d),(ex+e*30-14,ey+d*.45)],'#4fb4ee',7)
        for k in range(3): u=(t*1.8+k/3)%1; circ(c,ex+e*(50+90*u)*s,ey+d*(.3+.9*u*u),11*s,'#8fdcff',5)
def potato(c,x,y,s,t,face='X',k=0,look=0): 
    with at(c,x,y,s,4*math.sin(t*3+k)): blob(c,[(-90,-6),(-120,-90),(-80,-190),(10,-210),(96,-160),(116,-70),(70,0)],'#c99a5a',11); [c.drawCircle(a,b,6,fill('#8a5f2a')) for a,b in((-70,-60),(70,-40),(60,-150))]; eyes(c,0,-124,1.2,look); mouth(c,0,-70,54,np.array(MS[face]),.5 if face=='X' else -.4,7,INK)
def kitchen(c,t,a=('#2f7f8a','#9ad0c4')):
    room(c,t,a,('#c98a4e','#8a5528'),y=1440,deco='tile'); box(c,470,1000,560,50,'#a8703f',6); [box(c,500+k*130,890+20*(k%2),80,110-20*(k%2),['#e2704a','#f3d06a','#7fb04a','#d9dde6'][k],12,8) for k in range(4)] 
def counter(c): c.drawRect(skia.Rect.MakeLTRB(-400,1560,W+400,H+400),fill('#e0b070')); c.drawRect(skia.Rect.MakeLTRB(-400,1560,W+400,1604),fill('#f3cf96')); c.drawLine(-400,1560,W+400,1560,line(INK,11))
def knife(c,x,y,s,rot):
    with at(c,x,y,s,rot): blob(c,[(0,-30),(300,-34),(390,-10),(330,34),(0,34)],'#dfe6ee',10); box(c,-170,-34,176,68,'#3b2a24',16,10)
def thing(c,x,y,s,t,rot=0,sq=0.):
    """the unknown attacker: a dark lump, so nobody can guess it"""
    with at(c,x,y,s,rot): blob(c,[(0,8),(-120,0),(-172,-70),(-176,-190),(-130,-290),(-40,-330+8*math.sin(t*4)),(60,-326-8*math.sin(t*4)),(140,-280),(178,-180),(170,-70),(120,0)],'#1b1420'); c.drawArc(skia.Rect.MakeXYWH(-150,-300,300,280),195,60,False,line('#5a4a6a',12))
def s0(c,t,u,m):
    cam(c,1.02+.05*prog(t,0,2.3)); room(c,t,('#3a2a5e','#7a5a9a'),('#6b4a6a','#3a2440'),y=1440,deco='tile'); f=w('fires')-.1
    thing(c,770,1680,1.35,t,4*math.sin(t*5)); text(c,'?',770,1575,'big',330,'#FFE14D')
    for k in range(4): v=(t*1.1+.25+k/4)%1; puff(c,lerp(660,380,v),lerp(1260,1130,v)-90*math.sin(v*3.1),lerp(.35,.8 if t<f else 1.05,v),t,k)
    me(c,255,1730,1.45,t,m,look=(.8,.1),lh=(-60,-130),rh=(60,-100+wave_(t)),mood=1,smile=-.7,blink=False,lean=-4); tears(c,255,1730,1.45,t,.55,.8)
    tag(c,'WHO IS DOING THIS?',300,124,-1,t,'#FFE14D'); tag(c,'KITCHEN ATTACK',440,96,-1,t,'#ffffff','#e2392f',rot=2)
def s1(c,t,u,m):
    H_,B_,M_=w('hands')-.1,w('brain')-.1,w('mercy')-.45; full(c,('#d9d2c0','#b8ad94')); [(c.drawLine(-400,y,W+400,y,line(INK,5,.35)),text(c,f'{(1500-y)//130*10}',960,y-12,'big',52,INK,.5)) for y in range(590,1500,130)]; ground(c,1500,('#6b6478','#3a3448'))
    thing(c,690,1660,1.8,t,2*math.sin(t*2))
    [oval(c,690+e*70,1340,34,lerp(4,20,pop(t,M_)) if t>M_ else 14,'#FFE14D',0) for e in(-1,1)]
    me(c,215,1740,1.35,t,m,look=(.9,-.3),lh=(-60,60),rh=(110,-60),mood=.3 if t<M_ else 1,smile=.1,blink=False); box(c,315,1330,110,140,'#8a5a34',8); box(c,328,1350,84,108,'#ffffff',4,5); [c.drawLine(342,1376+k*24,398,1376+k*24,line(INK,6)) for k in range(3)]
    tag(c,'THE SUSPECT',300,150,A[1],t,'#ffffff') if t<H_ else tag(c,'NO HANDS',300,180,H_,t,'#ffffff') if t<B_ else tag(c,'NO BRAIN',300,180,B_,t,'#FFE14D') if t<M_ else tag(c,'NO MERCY',300,210,M_,t,'#ffffff','#e2392f')
def s2(c,t,u,m):
    p=w('potatoes')-.35; k=w('Until')-.05; q=w('cut')-.05; z=1.18+.1*smooth(prog(t,k,q)); cam(c,z,510,1330); kitchen(c,t); me(c,230,1880,1.45,t,m,look=(.9,-.1 if t<k else .1),lh=(-60,60),rh=(110,-20) if t<k else (lerp(110,150,smooth(prog(t,q,q+.2))),lerp(-160,-90,smooth(prog(t,q,q+.2)))),mood=0 if t<k else -.4,smile=.3); counter(c)
    [potato(c,x,1640,s*(pop(t,p+j*.08) if t<k else 1),t,'X' if t<k else 'C',j,look=.6 if x<700 else -.6) for j,(x,s) in enumerate(((915,.9),(500,.8))) if t>p]
    thing(c,730,1650,1.0,t)
    [oval(c,730+e*40,1470,15,5 if t<k else 17,'#FFE14D',0) for e in(-1,1)]
    if t>k-.1: v=smooth(prog(t,q,q+.2)); knife(c,lerp(500,560,v),lerp(1250,1350,v),.8,lerp(-48,4,v))
    tag(c,'SHHH...' if t<p else 'NOTHING TO SEE HERE',300,170 if t<p else 112,A[2] if t<p else p,t,'#ffffff') if t<k else tag(c,'UH OH',300,240,q,t,'#ffffff','#e2392f')
def s3(c,t,u,m):
    r=w('onion')-.12; v=w('vegetable')-.1; a=w('attack',-1)-.1; burst(c,t*2,'#f3b23c' if t<a else '#e2704a','#d9762a' if t<a else '#8a2030',690,1250); cam(c,1+.05*prog(t,r,r+.2),600,1000)
    if t<r: thing(c,700,1530,1.7,t,5*math.sin(t*14))
    else: onion(c,700+(boil(t*3,2,8) if t>a else 0),1500,1.55*lerp(1.2,1,pop(t,r,.3)),t,'X' if t<a else 'B',gloves=t>a,rot=3*math.sin(t*4),look=-.5)
    me(c,225,1740,1.3,t,m,look=(.9,-.4),lh=(-60,60) if t<v else (-60,-110),rh=(90,-80) if t<a else (50,-120),mood=.3 if t<r else 1,smile=-.3,lean=0 if t<a else -5)
    tag(c,'AND IT IS...',300,150,A[3],t,'#ffffff') if t<r else tag(c,'AN ONION!',300,200,r,t,'#ffffff') if t<v else tag(c,'BUT WHY?',300,210,v,t,'#FFE14D')
def s4(c,t,u,m):
    x_=w('mixes')-.1; g=w('gas',-1)-.25; f=w('floats')-.15
    if t<g:
        full(c,('#8a2f66','#c9699f')); [c.drawArc(skia.Rect.MakeXYWH(620-r,1200-r,2*r,2*r),0,360,False,line('#f0b8d6',26,.55)) for r in(300,430,560,690,820,950)]
        k=smooth(prog(t,x_,x_+.35)); hit=t>x_+.3
        for q,co,n in((-1,'#4a9af0','A'),(1,'#ff8a3a','B')): 
            with at(c,680+q*lerp(215,125,k),1180+14*math.sin(t*7+q),1.35,q*-8*k): circ(c,0,0,112,co,13); eyes(c,0,-20,1.6,-q); mouth(c,0,46,70,np.array(MS['D' if hit else 'X']),.8,8,INK)
        if hit: flash(c,680,960,110*pop(t,x_+.3),int(t*14)); [puff(c,680+dx,1420-60*prog(t,x_+.3,g),.7,t,i) for i,dx in enumerate((-160,20,190))]
        knife(c,lerp(-100,60,prog(u,0,.3)),700,1.5,12) if t<x_ else None
        tag(c,'SLICE' if t<x_ else 'CHEMICAL HIGH FIVE',300,190 if t<x_ else 114,A[4] if t<x_ else x_,t,'#ffffff')
        me(c,200,1750,1.25,t,m,look=(.9,-.4),lh=(-60,60),rh=(80,-90),mood=.6)
    else:
        cam(c,1.18,510,1330); kitchen(c,t); k=smooth(prog(t,f,w('eyes',1)+.1)); me(c,270,1880,1.7,t,m,look=(.8,lerp(.5,-.1,k)),lh=(-60,60),rh=(80,40),mood=lerp(0,1,k),smile=-.3); counter(c)
        for q in(-1,1):
            with at(c,725+q*95,1660,.95,q*12): c.save(); c.clipRect(skia.Rect.MakeXYWH(-400 if q<0 else 0,-460,400,520)); onion(c,0,0,1,t,angry=False); blob(c,[(0,-4),(-14,-150),(0,-300),(14,-150)],'#fff0f8',9); c.restore()
        puff(c,lerp(800,520,k),lerp(1300,1190,k)-140*math.sin(k*3.1),1.35*pop(t,g,.3),t,0,face=True); [puff(c,lerp(820,600,k*.8)+j*110,lerp(1330,1130,k*.8)-90*j,.55*pop(t,g+.1*j,.3),t,j) for j in(1,2)]
        tag(c,'FRESH GAS' if t<f else 'TARGET: EYES',300,170,g if t<f else f,t,'#c8f06a' if t<f else '#ffffff',None if t<f else '#e2392f')
def s5(c,t,u,m):
    p=w('panic')-.45; r=w('cry')-.12
    if t<p: burst(c,t*3,'#c8e05a','#5f8a2a',540,1100); tag(c,'OUCH',300,240,A[5],t,'#ffffff','#e2392f')
    elif t<r: room(c,t,('#8a1a1a','#d9402f') if int(t*7)%2 else ('#5e1020','#a82a2a'),('#5a2a2a','#2a1010')); tag(c,'PANIC!',300,240,p,t,'#FFE14D')
    else: full(c,('#3a7ac0','#9ad4f0')); waves(c,t,lerp(1960,1640,smooth(prog(t,r,A[6]))),amp=14); tag(c,'EMERGENCY SHOWER',300,120,r,t,'#ffffff')
    x=540+(boil(t*4,3,16) if p<t<r else 0); me(c,x,2230,2.5,t,m,look=(0,0) if t<p else (math.sin(t*22)*.8,0) if t<r else (0,-.2),lh=(-120,-60) if t<r else (-130,20),rh=(120,-60) if t<r else (130,20),mood=1,smile=-.6,blink=False)
    if t<p: [puff(c,540+q*(330-40*prog(u,0,.4)),1330,1.1,t,q,face=True) for q in(-1,1)]
    if t>r: tears(c,x,2230,2.5,t,lerp(.1,1,out(prog(t,r,r+.35)))); waves(c,t,lerp(2050,1720,smooth(prog(t,r,A[6]))),amp=14)
def burger(c,x,y,s,t):
    with at(c,x,y,s): 
        blob(c,[(-230,-90),(230,-90),(220,-10),(150,0),(-150,0),(-220,-10)],'#e0963c',13); box(c,-240,-150,480,70,'#6b3a22',30,13); blob(c,[(-250,-150),(250,-150),(200,-110),(120,-150),(40,-100),(-60,-150),(-150,-104)],'#ffd23c',9)
        for k in range(4): oval(c,-165+k*110,-190,78,28,'#d987b4',12); oval(c,-165+k*110,-190,46,13,'#fbe6f1',7)
        blob(c,[(-256,-170),(-250,-180),(-150,-216),(0,-196),(150,-216),(256,-174),(120,-190),(-120,-190)],'#7fb04a',9) if 0 else None
        blob(c,[(-240,-220),(-230,-330),(-110,-410),(110,-410),(230,-330),(240,-220)],'#e8a548',13); [oval(c,a,b,13,8,'#fff3d0',4) for a,b in((-120,-340),(-40,-374),(50,-350),(130,-330),(0,-310))]
def s6(c,t,u,m):
    h=w('hungry')-.35; b=w('We',-1)-.1
    if t<b:
        land(c,t,y=1180,clouds=2); d=t>h; bear(c,770 if not d else 790+boil(t*4,2,6),1640,1.4,t,None,look=-.8,lh=(-110,10) if not d else (-10,-150),rh=(60,40) if not d else (10,-150),smile=.9 if not d else -.7)
        if d: [curve(c,[(790+e*40,980),(790+e*70,1060),(790+e*92,1150+10*math.sin(t*18))],20,'#4fb4ee') for e in(-1,1)]
        onion(c,470,1770,.85,t,'X' if not d else 'B',look=.6); [puff(c,lerp(540,760,v),lerp(1480,1080,v),lerp(.3,.75,v),t,k) for k in range(3) for v in[(t*1.2+k/3)%1]] if t>w('weapon')-.2 else 0
        me(c,190,1740,1.25,t,m,look=(.8,-.4),lh=(-60,60),rh=(80,-90),mood=.4,smile=.3); tag(c,'VEGGIE WEAPON?',300,140,w('weapon')-.2,t,'#FFE14D') if not d else tag(c,'GO AWAY, BEAR',300,150,h,t,'#ffffff','#e2392f')
    else:
        room(c,t,('#c23a3a','#f0a04a'),('#e8d8b8','#b89a6a'),y=1500,deco='tile'); box(c,440,1640,800,400,'#8a5a34',10); burger(c,725,1645,1.4*pop(t,b,.3),t); onion(c,725,1062,.55*pop(t,b+.12),t,'E',look=-.4); me(c,240,1750,1.45,t,m,look=(.8,-.1),lh=(-70,50),rh=(110,-20+wave_(t,12,16)),mood=.7,smile=1); tears(c,240,1750,1.45,t,.45,.8); tag(c,'EXTRA ONIONS, PLEASE',300,116,b,t,'#ffffff')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6],{5:1660})
if __name__=='__main__': cli('kitchen_gas',draw,X.dur)
