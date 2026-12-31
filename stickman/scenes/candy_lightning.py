from stickman.kit import *
X=T('candy_lightning'); w=X.word; A=[l[0] for l in X.lines]
def bolt(c,x0,y0,x1,y1,t,w_=16,co='#6fd0ff',j=60,seed=0,n=6):
    dx,dy=x1-x0,y1-y0; L=max(1,math.hypot(dx,dy)); p=[]
    for k in range(n+1): o=0 if k in(0,n) else boil(t*1.6,seed*7+k,j/2)+(j*.35 if k%2 else -j*.35); p.append((x0+dx*k/n-dy/L*o,y0+dy*k/n+dx/L*o))
    q=path(p); c.drawPath(q,line(INK,w_*2.1)); c.drawPath(q,line(co,w_*1.25)); c.drawPath(q,line('#ffffff',w_*.45))
def glow(c,x,y,r,a=.8,co='#4ab8ff'): c.drawCircle(x,y,r,skia.Paint(Shader=rad(x,y,r,[col(co,a),col(co,a*.4),col(co,0)],[0,.4,1])))
RIM=[(0,-190),(28,-120),(-24,-84)]; RIM2=[(26,86),(-22,130),(0,190)]
def candy(c,x,y,s=1.,t=0,gap=0.,face='X',lit=0.,look=0,mood=0):
    """a round candy with a hole. gap > 0 pulls the two halves apart"""
    with at(c,x,y,s):
        for q in((-1,1) if gap>0 else (0,)):
            c.save(); c.translate(q*gap,0); c.rotate(q*gap*.06)
            if q: c.clipPath(path([(0,-300)]+RIM+RIM2+[(0,300),(q*300,300),(q*300,-300)],True),skia.ClipOp.kIntersect,True)
            co=mix('#f4fbf6','#7fd4ff',lit); circ(c,0,0,196,co,14); c.drawArc(skia.Rect.MakeXYWH(-160,-160,320,320),190,60,False,line('#ffffff',18)); c.drawCircle(0,0,140,line(mix('#bfe0cc','#3a9ae0',lit),8)); circ(c,0,0,62,'#173a4a' if lit<.5 else '#0a1440',12); c.restore()
            if q: c.save(); c.translate(q*gap,0); c.rotate(q*gap*.06); [c.drawPath(path(r),line(INK,13)) for r in(RIM,RIM2)]; c.restore()
            if q: circ(c,q*(gap+112),-30,26,'#ffffff',8); c.drawCircle(q*(gap+102),-30,12,fill(INK)); mouth(c,q*(gap+116),50,44,np.array(MS['D']),-.3,7,INK)
        if not gap: eyes(c,0,-108,1.5,look); [c.drawLine(e*66,-160,e*22,-160-mood*14,line(INK,9)) for e in(-1,1)]; mouth(c,0,104,76,np.array(MS[face]),.9,8,INK)
def crumbs(c,x,y,t,t0,n=16):
    v=t-t0
    if 0<v<1.1:
        for k in range(n): an=k*2.4; r=(300+k*23%200)*v*1.5; box(c,x+math.cos(an)*r-12,y+math.sin(an)*r+700*v*v-12,24,22,'#f4fbf6',4,6)
def dark(c,t): full(c,('#0b1030','#1c2458','#0b1030')); [c.drawLine(-400,k*110-200,W+400,k*110-200,line('#ffffff',4,.05)) for k in range(24)]
def s0(c,t,u,m):
    l=w('Lightning')-.12; hit=t>l; dark(c,t); fl=.35*(int(t*6)%3==0)*hit; c.drawRect(skia.Rect.MakeLTRB(-400,-400,W+400,H+400),fill('#8fd8ff',fl)); cam(c,1.03+.06*prog(t,0,1.6)+boil(t*3,2,.012),540+boil(t*3,1,12),960)
    mx,my=540,2330-2.7*306; glow(c,mx,my,900,.95 if hit else .6)
    for k,(x,y) in enumerate(((60,830),(1030,800),(330,700),(760,690))[:4 if hit else 2]): bolt(c,mx+(x-mx)*.1,my-200,x,y,t,20,seed=k,j=90)
    me(c,540,2330,2.7,t,np.array([.95,.85,.1,.8,.2]),look=(0,.5) if not hit else (0,.1),lh=(-140,-20),rh=(140,-20),mood=1,smile=.2,blink=False)
    glow(c,mx,my+10,250,.9); 
    with at(c,mx,my+6,.2,12): candy(c,0,0,1,t,40,lit=1)
    for k,(x,y) in enumerate(((10,1420),(1070,1400),(60,1800),(1030,1790))): bolt(c,mx+(x-mx)*.24,my+(y-my)*.24,x,y,t,17,seed=k,j=90)
    crumbs(c,mx,my,t,.02); tag(c,'CRUNCH!',290,210,-1,t,'#FFE14D') if not hit else tag(c,'MOUTH LIGHTNING',300,140,l,t,'#ffffff','#2a6fe0')
def s1(c,t,u,m):
    k_=w('cracks')-.08; e=w('electricity')-.05; g=w('gap')-.2; lx,ly=670,1090
    if t<k_: 
        room(c,t,('#2f9a86','#a8e0c4'),('#e0c8a0','#a88860'),y=1440,deco='stripe'); z=smooth(prog(t,w('But'),k_)); candy(c,lx+boil(t*4,1,12*z),ly,1.45*pop(t,A[1]-.05,.3),t,face='X' if z<.1 else 'C',look=-.6,mood=-1 if z>.1 else .4); [curve(c,[(lx-440,1450),(lx-200,1400+0*q),(lx+240,1450)],0) for q in(0,)]
        for q in(-1,1): blob(c,[(lx+q*60,1420),(lx+q*170,1330),(lx+q*290,1340),(lx+q*200,1430)],'#3fa05a',10); curve(c,[(lx+q*70,1416),(lx+q*250,1356)],7,'#1f6a3a')
        me(c,215,1740,1.35,t,m,look=(.9,-.3),lh=(-60,60),rh=(110,-80),mood=.2 if z<.1 else 1,smile=.6 if z<.1 else -.3); tag(c,'JUST A CANDY',300,160,A[1],t,'#ffffff') if t<w('sugar')-.1 else tag(c,'UH OH...',300,190,w('sugar')-.1,t,'#FFE14D')
    else:
        if t<e: burst(c,t*4,'#ff9a3c','#c2392f',lx,ly)
        else: dark(c,t); glow(c,lx,ly,760,.8)
        gp=lerp(20,92,out(prog(t,k_,k_+.2)))+(30*smooth(prog(t,g,g+.25)) if t>g else 0); sh=1-prog(t,k_,k_+.4); candy(c,lx-10+boil(t*4,1,20*sh),ly,1.22,t,gp,lit=.0 if t<e else .55)
        if t>e: 
            for k in range(3): bolt(c,lx-10-gp*1.2+8,ly-190+k*180,lx-10+gp*1.2-8,ly-200+k*190,t,13,seed=k,j=44,n=4)
            for k in range(4): v=(t*1.7+k/4)%1; x=lerp(lx-gp*1.4,lx+gp*1.4,v); y=ly-300-120*math.sin(v*math.pi)-(k%2)*50; circ(c,x,y,30,'#FFE14D',8); text(c,'-',x,y+17,'big',56,INK)
        crumbs(c,lx,ly,t,k_); me(c,200,1745,1.3,t,m,look=(.9,-.4),lh=(-60,-110),rh=(70,-120),mood=1,smile=-.5,lean=-5); tag(c,'CRACK!',300,230,k_,t,'#ffffff','#e2392f') if t<e else tag(c,'ZAP! OVER THE GAP',300,130,e,t,'#8fe0ff')
def s2(c,t,u,m):
    b=w('And',1)-.05; gl=w('glow')-.12; lb=w('lightning',1)-.05
    if t<b:
        land(c,t,('#3a4270','#6a78a8','#a8b4d0'),('#5a7a5a','#2f4a3c'),1300,sun=None,clouds=0); cx,cy=700,800+12*math.sin(t*3)
        for dx,dy,r in((-150,10,90),(-50,-60,120),(80,-50,110),(170,20,84),(10,30,110)): circ(c,cx+dx,cy+dy,r,'#c3cbdc',18)
        for dx,dy,r in((-150,10,90),(-50,-60,120),(80,-50,110),(170,20,84),(10,30,110)): c.drawCircle(cx+dx,cy+dy,r-4,fill('#c3cbdc'))
        eyes(c,cx,cy-20,1.8,-.4,.6); mouth(c,cx,cy+50,60,np.array(MS['X' if t<lb else 'D']),.8,8,INK)
        with at(c,700,1335,.62): candy(c,0,0,1,t,46,lit=.6)
        if t>lb: glow(c,700,1320,360,.9); bolt(c,cx,cy+140,700,1300,t,22,'#FFE14D',90,1)
        me(c,215,1740,1.35,t,m,look=(.9,-.5),lh=(-60,60),rh=(110,-150),mood=.8,smile=.5); tag(c,'LIKE A STORM',300,136,A[2],t,'#ffffff') if t<lb else tag(c,'ONLY TINY',300,190,lb,t,'#FFE14D')
    else:
        k=smooth(prog(t,gl,gl+.3)); dark(c,t); glow(c,680,1080,lerp(300,1050,k),lerp(.35,1,k)); 
        if k<.5:
            with at(c,680,820,1.0,lerp(0,128,smooth(prog(t,b,b+.35)))): box(c,-60,-40,120,190,'#3fa05a',18,11); box(c,-34,-96,68,60,'#ffffff',10,10); blob(c,[(0,10),(42,60),(0,112),(-42,60)],'#bff0c8',7)
            [oval(c,770+14*math.sin(j*4),900+((t*700+j*70)%190),13,19,'#8ff0a8',6) for j in range(4)] if t>b+.25 else 0
        candy(c,680,1130,1.12*(1+.05*math.sin(t*16)*k),t,70,lit=k); [bolt(c,680-60,1130-150+j*150,680+60,1130-160+j*160,t,13,'#3aa0ff',36,j,4) for j in range(3)]
        if k>.5: [c.drawLine(680+math.cos(a)*350,1110+math.sin(a)*350,680+math.cos(a)*440,1110+math.sin(a)*440,line('#8fe0ff',16)) for a in[j*math.pi/7+t for j in range(14)]]
        me(c,205,1745,1.3,t,m,look=(.9,-.4),lh=(-60,60) if k<.5 else (-60,-120),rh=(100,-90),mood=.4 if k<.5 else 1,smile=.8); tag(c,'+ WINTERGREEN',300,150,b,t,'#8dffb0') if k<.5 else tag(c,'BLUE GLOW',300,210,gl+.1,t,'#8fe0ff')
def s3(c,t,u,m):
    off=w('off')-.02; ch=w('chew')-.08; dk=t>off; n=t>ch; st=n and int(t*9)%4!=3
    room(c,t,('#5ab0c8','#c3e6ea') if not dk else ('#0b1030','#1c2458'),('#d9dde6','#9aa6b8') if not dk else ('#141a44','#0a0e28'),y=1440,deco='tile')
    if n: glow(c,320,1290,700,.9 if st else .45); glow(c,760,1100,600,.8 if st else .4)
    fr=skia.Rect.MakeXYWH(520,710,480,690); box(c,490,680,540,750,'#c99a4e' if not dk else '#4a3f5a',40,13); c.drawRRect(skia.RRect.MakeRectXY(fr,24,24),fill('#dff4fb' if not dk else '#1a2660')); M=np.array([.95,.35+.55*abs(math.sin(t*13)),.1,.8,.2])
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(fr,24,24),skia.ClipOp.kIntersect,True)
    if n: glow(c,760,1110,420,1 if st else .5)
    guy(c,760,1560,1.4,t,m if not n else M,look=(.7,0),flip=-1,lh=(-60,60),rh=(80,-60),mood=.5,smile=.7,blink=False)
    if n: [bolt(c,745+math.cos(a)*75,1128+math.sin(a)*75,745+math.cos(a)*300,1128+math.sin(a)*300,t,11,seed=j,j=50) for j,a in enumerate((-3.0,-.15,.6,2.5))] if st else 0
    c.restore(); [c.drawLine(560+k*50,850,660+k*50,740,line('#ffffff',12,.35)) for k in range(2)]; c.drawRRect(skia.RRect.MakeRectXY(fr,24,24),line(INK,11))
    if not n: 
        box(c,60,900,100,150,'#ffffff' if not dk else '#7a84b0',14,10); box(c,92,935 if not dk else 975,36,42,'#8a94a3',6,7)
    me(c,280,1750,1.4,t,m if not n else np.maximum(m,M),look=(.8,-.2),lh=(-60,60) if t<w('turn')-.05 or n else (-90,-250+20*dk),rh=(70,-40) if not n else (80,-120),mood=.4,smile=.7,blink=False)
    if n and st: [bolt(c,297+math.cos(a)*80,1318+math.sin(a)*80,297+math.cos(a)*r,1318+math.sin(a)*r,t,14,seed=j+9,j=60) for j,(a,r) in enumerate(((3.3,300),(-.1,250),(.6,420),(2.5,330)))]
    if dk and not n: c.drawRect(skia.Rect.MakeLTRB(-400,-400,W+400,H+400),fill('#050820',.45))
    tag(c,'GET A MIRROR',300,150,A[3],t,'#ffffff') if t<off else tag(c,'LIGHTS OFF',300,180,off,t,'#8fe0ff') if not n else tag(c,'STORM MODE',300,190,ch,t,'#FFE14D')
draw=play(X,[s0,s1,s2,s3],{0:1720})
if __name__=='__main__': cli('candy_lightning',draw,X.dur)
