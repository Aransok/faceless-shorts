from stickman.kit import *
X=T('spaghetti_snap'); w=X.word; A=[l[0] for l in X.lines]
PASTA='#ffd24a'
def noodle(c,p,wd=40,co=PASTA,twist=None,sm=True):
    """a fat dry spaghetti along the points p. twist draws a red stripe winding round it"""
    q=path(p,sm=sm and len(p)>2); [c.drawPath(q,skia.Paint(Color=col(k),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=v,StrokeCap=skia.Paint.kButt_Cap if 0 else skia.Paint.kRound_Cap)) for k,v in((INK,wd+22),(co,wd))]
    c.save(); c.translate(0,-wd*.24); c.drawPath(q,line('#fff3b0',wd*.2)); c.restore()
    if twist is not None:   # four painted lines, twist 1 winds each of them once around
        (x0,y),(x1,_)=p[0],p[-1]; n=int((x1-x0)/8); A_=lambda k,j: j*math.pi/2+.5+twist*2*math.pi*k/n
        for j in range(4):
            for k in range(n): a,b=A_(k,j),A_(k+1,j); math.cos(a)>0 and c.drawLine(x0+k*8,y+wd*.46*math.sin(a),x0+k*8+8,y+wd*.46*math.sin(b),line('#e2392f',15))
def face(c,x,y,s,m='X',look=0,mood=1,r=0):
    with at(c,x,y,s,r): eyes(c,0,-8,1.25,look); [c.drawLine(e*54,-44,e*18,-44-mood*12,line(INK,9)) for e in(-1,1)]; mouth(c,0,42,58,np.array(MS[m]),-.4 if mood>0 else .9,8,INK)
def arc(x0,x1,y,h,a=0.,b=1.,n=14): return [(lerp(x0,x1,a+(b-a)*k/n),y-h*math.sin(math.pi*(a+(b-a)*k/n))) for k in range(n+1)]
def glove(c,x,y,s,q,r=0):
    """a big cartoon fist. q = -1 comes from the left, 1 from the right"""
    with at(c,x,y,s,r):
        c.scale(q,1); c.drawLine(60,40,420,210,line(INK,96)); c.drawLine(60,40,420,210,line('#3a6fb0',74)); blob(c,[(-50,-52),(40,-66),(92,-20),(90,50),(20,78),(-46,56)],'#fff6e6',11); [c.drawLine(-44,-20+k*30,4,-20+k*30,line(INK,8)) for k in range(3)]; blob(c,[(-20,-60),(30,-96),(56,-66),(10,-30)],'#fff6e6',9)
def bits(c,x,y,t,t0,n=12):
    v=t-t0
    if 0<v<.9: [box(c,x+math.cos(k*2.4)*(300+k*37%260)*v*1.6,y+math.sin(k*2.4)*380*v+900*v*v,30,14,PASTA,4,6) for k in range(n)]
def s0(c,t,u,m):
    v=t; burst(c,t,'#ff8a3c','#d8392f',540,760); k=out(v/.5); cam(c,1.0+.05*prog(t,0,1.6)+.05*(1-prog(t,0,.3)),540+boil(t*3,1,16*(1-prog(t,0,.5))),960)
    h=boil(t*3,4,5*(1-prog(t,.2,.7))); th=w('three')-.06
    noodle(c,[(196,1075),(150-20*k,905),(190-50*k,740-10*k)],54); noodle(c,[(884,1075),(930+20*k,905),(890+50*k,740-10*k)],54)
    me(c,540,1900,2.35,t,m if t>.1 else np.array(MS['D']),look=(0,-.7) if t<th else (0,0),lh=(-116,-98+h),rh=(116,-98-h),mood=1,smile=.2,blink=False)
    if t<.42: [flash(c,x,690,105*(1-prog(t,.2,.42))+6,int(t*16)) for x in(235,845)]
    my=618-100*math.sin(prog(t,0,1.7)*math.pi)
    with at(c,540,my,1.,18*math.sin(t*5)): noodle(c,[(-215,34),(0,-22),(215,34)],78); face(c,0,0,1.0,'D',0,1)
    [bits(c,x,690,t+.1,0) for x in(235,845)]
    if t<w('Two')-.05: tag(c,'SNAP!',380,270,-1,t,'#FFE14D')
    else: tag(c,'2 HANDS',310,170,w('Two')-.05,t,'#ffffff') if t<th else tag(c,'3 PIECES',310,200,th,t,'#FFE14D')
    if t>th: [(circ(c,x,y,46,'#ffffff',9),text(c,str(i+1),x,y+25,'big',70,INK)) for i,(x,y) in enumerate(((110,620),(540,my-130),(970,620))) if t>th+i*.14]
def shelf(c):
    """kitchen shelf with pasta jars"""
    for j,(x,h) in enumerate(((120,170),(300,130),(480,190),(660,140),(840,180),(1010,130))):
        box(c,x-58,700-h,116,h,'#dff4f2',18,9); [c.drawLine(x-36+q*18,690,x-36+q*18,700-h*.72,line('#f0b93a',12)) for q in range(5)]; box(c,x-48,676-h,96,34,('#e2392f','#3a6fb0','#8a5a34')[j%3],8,8)
    box(c,-400,700,1900,36,'#a8703f',4,9)
def s1(c,t,u,m):
    b=w('never')-.02; tw=w('just')-.1; room(c,t,('#2f8f9a','#9ad8d0'),('#e0c8a0','#a88860'),y=1440,deco='tile'); k=smooth(prog(t,A[1],b)); d=out(prog(t,b,b+.35)); sh=boil(t*4,2,7*k*(t<b))
    shelf(c); x0,x1=lerp(330,420,k),lerp(1010,930,k); y=1090; hh=lerp(60,290,k)
    if t<tw:
        if t<b: noodle(c,arc(x0,x1,y+sh,hh),76); xm=(x0+x1)/2; face(c,xm,y+sh-hh+4,1.15+.15*k,'X' if k<.35 else 'C',-.4,k*1.3)
        else:
            noodle(c,arc(x0,x1,y,hh*.9,0,.3),76); noodle(c,arc(x0,x1,y,hh*.9,.7,1),76)
            with at(c,675,y-hh-170*d,1,-30*d): noodle(c,[(-130,24),(0,-14),(130,24)],76); face(c,0,0,1.1,'D',0,1)
            [flash(c,x,880,90*(1-prog(t,b+.1,b+.35))+2,int(t*16)) for x in(520,830)] if t<b+.33 else 0; [bits(c,x,880,t,b) for x in(520,830)]
        glove(c,x0-14,y+10,1.,-1,18*k); glove(c,x1+14,y+10,1.,1,-18*k)
        me(c,205,1790,1.45,t,m,look=(.9,-.6),lh=(-60,60) if t<b else (-50,-130),rh=(90,-70) if t<b else (80,-130),mood=.2 if t<b else 1,smile=.6 if t<b else -.3)
    else:
        box(c,360,620,610,760,'#2c5a44',16,16); box(c,360,620,610,760,'#2c5a44',16,0); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(360,620,610,760),16,16),line('#8a5a34',30)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(343,603,644,794),22,22),line(INK,9)); c.drawLine(665,650,665,1350,line('#ffffff',8,.8)); c.drawLine(400,800,930,800,line('#ffffff',8,.8)); text(c,'2',515,765,'big',130,'#ffffff'); text(c,'3+',812,765,'big',130,'#FFE14D')
        for j in range(3):
            n=clamp((t-tw)*26-j*5,0,5)
            for q in range(int(n)): x=715+q*46; yy=850+j*165; c.drawLine(x,yy,x+6,yy+110,line('#ffffff',13)) if q<4 else c.drawLine(700,yy+96,892,yy+14,line('#ffffff',13))
        if t>w('two',1)-.1: z=pop(t,w('two',1)-.1,.2); c.drawArc(skia.Rect.MakeXYWH(515-62*z,1060-90*z,124*z,180*z),0,360,False,line('#ff7a6a',22))
        me(c,200,1760,1.35,t,m,look=(.9,-.5),lh=(-60,60),rh=(150,-110),mood=.7,smile=-.2)
    tag(c,'BEND IT...',320,190,A[1],t,'#ffffff') if t<b else tag(c,'3 AGAIN!',320,210,b,t,'#FFE14D') if t<tw else tag(c,'SCOREBOARD',320,170,tw,t,'#ffffff')
def s2(c,t,u,m):
    f=w('snap',1)-.05; g=w('wave')-.25; e=w('snaps')-.04; burst(c,t*.6,'#3aa0e0','#1c4f9a',540,1000); y=1330
    p=smooth(prog(t,g,e)); xw=lerp(800,330,p); amp=(215*smooth(prog(t,f,g+.15)))*(1-prog(t,e+.05,e+.3)); q=out(prog(t,f,f+.4)); q2=out(prog(t,e,e+.35))
    sh=boil(t*4,2,18*(1-prog(t,f,f+.3))*(t>f)+18*(1-prog(t,e,e+.3))*(t>e)); cam(c,1.02,540+sh,960)
    # mould the stick: a bump that runs left
    hy=lambda x: y-amp*math.exp(-((x-xw)/135)**2)+26*math.sin((x-xw)*.022)*math.exp(-((x-xw-240)/200)**2)*(t>g)
    def part(a,b,dx=0,dy=0,r=0): 
        with at(c,(a+b)/2+dx,y+dy,1,r): noodle(c,[(x-(a+b)/2,hy(x)-y) for x in range(int(a),int(b)+1,20)],74)
    if t<f: part(-200,1240); [c.drawLine(880+j*9,1290+j*22,880-j*8+12,1310+j*22,line(INK,9)) for j in range(3)]
    else:
        if t<e: part(-200,870)
        else: part(-200,300,-30*q2,0,0); part(390,870,60*q2,-60*q2+40*math.sin(t*6),8*q2)
        with at(c,1010+30*q,y-250*q,1,-38*q): noodle(c,[(-110,0),(150,0)],74); face(c,0,0,1,'D',0,1)
    if t>f: bits(c,890,y,t,f); t<f+.3 and flash(c,890,y-20,170*(1-prog(t,f,f+.3))+4,int(t*16))
    if t>e: bits(c,345,y,t,e,16); t<e+.32 and flash(c,345,y-20,230*(1-prog(t,e,e+.32))+4,int(t*16))
    if t<g: me(c,300,y-36,1.45,t,m,look=(.9,0),lh=(-70,50),rh=(100,-60) if t<f else (60,-130),mood=.1 if t<f else 1,smile=.5 if t<f else -.3)
    elif t<e: 
        k=smooth(prog(t,g,g+.25)); me(c,lerp(300,xw,k),lerp(y-36,y-amp-36,k)-130*math.sin(k*math.pi),1.35,t,m,look=(-.8,0),lh=(-130,-20+wave_(t,9,26)),rh=(130,-20-wave_(t,9,26)),lf=(-64,-4),rf=(56,0),hip=120,lean=-9+5*math.sin(t*9),mood=-.2,smile=1)
        [c.drawLine(xw+190+j*50,y-120-j*56,xw+330+j*60,y-120-j*56,line('#ffffff',13,.8)) for j in range(3)]
    else: v=t-e; me(c,360+40*v,y-250-330*v*(1-1.1*v),1.35,t,m,look=(0,.6),lh=(-110,-120),rh=(110,-120),lf=(-80,-30),rf=(84,-10),hip=120,lean=14*math.sin(v*7),mood=1,smile=-.5)
    tag(c,'SNAP 1',320,210,A[2],t,'#FFE14D') if t<g else tag(c,'PASTA WAVE',320,180,g,t,'#ffffff') if t<e else tag(c,'SNAP 2',320,240,e,t,'#FFE14D')
def nerd(c,x,y,s,t,**k):
    guy(c,x,y,s,t,None,shirt='#ffffff',hatfn=bare,**k); hy=y-355*s
    with at(c,x,hy,s): [circ(c,q*70,-42,30,'#8a8f9c',7) for q in(-1,1)]; [c.drawCircle(q*31+k.get('look',(0,0))[0]*13,-10,33,line(INK,8)) for q in(-1,1)]
def rig(c,t,ang,broken=0.,tw=1.,k=1.):
    """the machine: two clamps on a steel bed, the right one turns"""
    box(c,250,1290,760,90,'#6b7686',14,12); [circ(c,300+j*165,1335,15,'#c9ced8',7) for j in range(5)]
    if broken<=0: noodle(c,[(350,1010),(900,1010)],104,twist=tw); face(c,625,1000,1.3,'C' if tw<.5 else 'D',math.sin(ang),1)
    for x in(330,920): box(c,x-52,930,104,370,'#8c98aa',14,12)
    circ(c,330,1010,66,'#c9ced8',12); circ(c,330,1010,20,INK,0)
    circ(c,920,1010,112,'#e2392f',13); [c.drawLine(920,1010,920+96*math.cos(ang+j*math.pi/2),1010+96*math.sin(ang+j*math.pi/2),line(INK,15)) for j in range(4)]; circ(c,920,1010,30,'#ffd23c',9); circ(c,920+96*math.cos(ang),1010+96*math.sin(ang),24,'#ffffff',9)
def s3(c,t,u,m):
    a=w('machine')-.35; z=w('twist')-.05; room(c,t,('#3d3f78','#8d86c4'),('#c3c7da','#7c83a3'),y=1400,deco='tile'); k=smooth(prog(t,z,w('first.',0)+.3)); ang=k*2*math.pi
    if t<a:
        box(c,330,520,690,520,'#ffffff',18,15); text(c,'WHY?!',675,680,'big',150,'#e2392f'); noodle(c,[(420,960),(450,860),(510,800)],46); noodle(c,[(590,790),(675,770),(760,790)],46); noodle(c,[(840,800),(900,860),(930,960)],46)
        nerd(c,520,1720,1.5,t,look=(.5,0),rh=(70,-130),seed=3,mood=-.5); nerd(c,850,1740,1.5,t,look=(-.5,0),lh=(-100,-90),rh=(60,-130),seed=5,mood=-.5)
        me(c,190,1780,1.5,t,m,look=(.9,-.1),lh=(-60,60),rh=(60,60),mood=.4,smile=.4); tag(c,'CALL THE NERDS',310,150,A[3],t,'#ffffff')
    else:
        d=lerp(-1100,0,out(prog(t,a,a+.28))); c.save(); c.translate(boil(t*4,3,9*(1-prog(t,a+.25,a+.6))+4*(0<k<1)),d); rig(c,t,ang,tw=k); c.restore()
        nerd(c,700,1830,1.3,t,look=(.3,-.8),lh=(-90,-60),rh=(110,-130+wave_(t,12,10)),seed=5,mood=-.6,smile=.9)
        me(c,200,1760,1.35,t,m,look=(.9,-.5),lh=(-60,60),rh=(110,-100) if t<z else (60,-150),mood=.3 if t<z else 1,smile=.5)
        tag(c,'THE MACHINE',310,170,a,t,'#8fe0ff') if t<z else tag(c,'TWIST: ALMOST 360°',310,126,z,t,'#FFE14D')
def s4(c,t,u,m):
    n=w('noodle')-.1; z=w('two',-1)-.08; q=out(prog(t,A[4]-.08,A[4]+.25)); burst(c,t,'#3fbf7a','#1f7a5a',540,1000)
    for k in range(34): x=(k*173)%1180-50+20*math.sin(t*4+k); y=(k*271+(t-A[4])*520)%2000-60; c.save(); c.translate(x,y); c.rotate(t*200+k*40); c.drawRect(skia.Rect.MakeXYWH(-16,-8,32,16),fill(['#FFE14D','#ff6a5a','#ffffff','#8fe0ff'][k%4])); c.restore()
    nerd(c,140,1560,1.05,t,look=(.6,-.3),lh=(-60,-150+wave_(t,14,14)),rh=(80,-140-wave_(t,14,14)),seed=3,smile=1); nerd(c,950,1560,1.05,t,look=(-.6,-.3),lh=(-80,-150-wave_(t,14,14)),rh=(60,-140+wave_(t,14,14)),seed=5,smile=1)
    L=84*q; r=8*math.sin(t*5); hop=-34*abs(math.sin(t*7)); gy=900+hop
    me(c,540,1900+hop,1.95,t,m,look=(0,-.3) if t<z else (0,0),lh=(-112,-106),rh=(112,-106),mood=.2,smile=1,blink=False)
    for s,x in((-1,255),(1,825)):
        with at(c,x+s*(q-1)*-60,gy+250,1,s*(4+r)): noodle(c,[(0,110),(0,-330)],66); eyes(c,0,-190,1.1,-s*.8); mouth(c,0,-130,46,np.array(MS['D' if t>z else 'X']),1,7,INK)
    if u<.3: flash(c,540,800,260*(1-u/.3)+5,int(t*16))
    tag(c,'FINALLY!',330,230,A[4]-.05,t,'#FFE14D') if t<z else tag(c,'2 PIECES',330,230,z,t,'#ffffff')
draw=play(X,[s0,s1,s2,s3,s4],{3:1600})
if __name__=='__main__': cli('spaghetti_snap',draw,X.dur)
