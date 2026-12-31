from stickman.kit import *
X=T('pineapple_bites'); w=X.word; A=[l[0] for l in X.lines]
def pine(c,x,y,s=1.,t=0,op=0.,look=0,mood=-1,rot=0,l=None,r=None,smile=.8,teeth=True):
    """pineapple with a big mouth. op = how far it is open"""
    with at(c,x,y,s,rot):
        for q,h in((-1,l),(1,r)):
            if h: curve(c,[(q*70,-90),(q*70+h[0]*.5,-70+h[1]*.4),(q*70+h[0],-90+h[1])],8); circ(c,q*70+h[0],-90+h[1],10,SKIN,5)
        [curve(c,[(q*30,-8),(q*34,22)],9) for q in(-1,1)]; pineapple(c,0,0)
        eyes(c,0,-150,1.15,look); [c.drawLine(e*48,-184-mood*-7,e*16,-184-mood*7,line(INK,7)) for e in(-1,1)]
        if op>.05:
            h=46*op; p=path([(-56,-96),(0,-104),(56,-96),(46,-96+h),(0,-88+h*1.25),(-46,-96+h)],True,True); c.drawPath(p,fill('#5a1022')); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); oval(c,0,-80+h,30,14,'#f0607a',0)
            if teeth: [poly(c,[(k*18-9,-108),(k*18,-82),(k*18+9,-108)],'#ffffff',3) for k in range(-3,4)]; [poly(c,[(k*18-9,-80+h*1.2),(k*18,-100+h),(k*18+9,-80+h*1.2)],'#ffffff',3) for k in range(-2,3)]
            c.restore(); c.drawPath(p,line(INK,6))
        else: mouth(c,0,-88,54,np.array(MS['X']),smile,6,INK)
def snip(c,x,y,s,t,rot=0,k=0,limp=False,co='#ff7a3a'):
    """a small pair of scissors with eyes, blades point right"""
    a=30 if limp else 6+22*abs(math.sin(t*9+k))
    with at(c,x,y,s,rot):
        for q in(-1,1):
            c.save(); c.rotate(q*a); poly(c,[(-10,-9),(110,-4),(120,4),(-10,9)],'#dfe6ee' if not limp else '#9aa0ac',7); curve(c,[(0,0),(-40,0)],16); c.drawCircle(-66,0,30,line(INK,24)); c.drawCircle(-66,0,30,line(co if not limp else '#8a7a74',11)); c.restore()
        circ(c,0,0,11,'#ffd23c',5)
        if limp: [(c.drawLine(e*22-9,-52,e*22+9,-34,line(INK,6)),c.drawLine(e*22+9,-52,e*22-9,-34,line(INK,6))) for e in(-1,1)]
        else: eyes(c,0,-42,.75,.6)
def ring(c,x,y,s,rot=0,grill=False,ky=1.):
    with at(c,x,y,s,rot,ky*s):
        blob(c,[((112+10*(k%2))*math.cos(k*math.pi/9),(112+10*(k%2))*math.sin(k*math.pi/9)) for k in range(18)],'#ffd23c' if not grill else '#f0a83a',11); [c.drawLine(52*math.cos(a),52*math.sin(a),92*math.cos(a),92*math.sin(a),line('#d99a1e',6)) for a in[j*math.pi/5 for j in range(10)]]; grill and [c.drawLine(k*44-24,-88+abs(k)*22,k*44-24,88-abs(k)*22,line('#6b3a1a',13)) for k in range(-1,3)]; circ(c,0,0,34,'#fff0b0',9)
def steak(c,x,y,s,t,soft=0.):
    with at(c,x,y,s,0,s*lerp(1,.72,soft)):
        d=60*soft; blob(c,[(-250,-10+d),(-290,-120+d),(-210,-240),(-40,-270),(150,-250),(270,-170),(280,-50+d),(170,0+d*.3),(-60,10)],'#fbe3d0',13); blob(c,[(-215,-34+d*.6),(-245,-120+d*.5),(-180,-206),(-36,-232),(140,-214),(232,-150),(236,-60+d*.6),(150,-32),(-50,-26)],'#c8383a',8); [curve(c,p,9,'#f0a090') for p in([(-190,-150),(-150,-185),(-110,-160)],[(120,-190),(160,-170),(190,-120)],[(-160,-60),(-110,-50),(-70,-64)])]
        eyes(c,10,-150,1.8,-.5); [c.drawLine(10+e*74,-206-(1-2*soft)*12,10+e*24,-206+(1-2*soft)*12,line(INK,12)) for e in(-1,1)]; mouth(c,10,-78,90,np.array(MS['B' if soft<.5 else 'D']),-.6 if soft<.5 else 1,9,INK)
def gel(c,x,y,s,t,melt=0.):
    """wobbly gelatin on a plate. melt 1 = puddle"""
    with at(c,x,y,s):
        oval(c,0,0,300,44,'#ffffff',12); j=lerp(16,3,melt)*math.sin(t*13); h=lerp(330,52,melt); b=lerp(190,275,melt); co='#e2486a'
        p=[(-b,0),(-b*.94+j*.4,-h*.5),(-b*.72+j,-h),(0+j,-h*1.05),(b*.72+j,-h),(b*.94+j*.4,-h*.5),(b,0),(0,18)]; blob(c,p,co,13)
        if melt<.5: [curve(c,[(k*62+j,-h*.92),(k*76,-h*.45),(k*84,-14)],7,'#f58aa2') for k in(-2,-1,1,2)]; c.drawOval(skia.Rect.MakeXYWH(-b*.6+j,-h*.95,60,30),fill('#ffffff',.6))
        eyes(c,j*.7,-h*.62-8*melt,1.5*lerp(1,.8,melt)); mouth(c,j*.5,-h*.30-2*melt,70*lerp(1,.7,melt),np.array(MS['X' if melt<.05 else 'D']),.9 if melt<.05 else -.8,8,INK)
def s0(c,t,u,m):
    e=w('eats')-.1; bt=t>e; ch=abs(math.sin(t*9)); burst(c,t*2,'#4ac07a' if not bt else '#e2482e','#1f7a52' if not bt else '#8a1a2a',660,1150); cam(c,1.02+.06*prog(t,0,1.9)+(boil(t*4,2,.008) if bt else 0),540,1000)
    pine(c,745,1560,2.95,t,.75+.5*ch if bt else .55+.25*ch,look=-.8,l=(-30,30),r=(30,-50),rot=-6 if bt else -2+2*math.sin(t*6))
    ax=745-2.95*(18 if bt else 90); ay=1560-2.95*82
    me(c,235,1745,1.45,t,m,look=(.9,0),lh=(-60,-110) if bt else (-40,60),rh=((ax-235)/1.45-30,(ay-1745)/1.45+248) if bt else (92,10),mood=1 if bt else .1,smile=-.6 if bt else .7,lean=0,blink=False)
    if not bt: ring(c,235+1.45*128,1745-1.45*262,.6,t*30)
    else: flash(c,ax+30,ay-10,46,int(t*12))
    tag(c,'IT EATS YOU BACK',300,140,-1,t,'#FFE14D'); tag(c,'PINEAPPLE',440,100,-1,t,INK,'#fff6e6',rot=2)
def chain(c,y,t,cutx,co=('#e2707a','#f3a0a8')):
    for k in range(12):
        x=430+k*74; d=0 if x>cutx else 1; yy=y+16*math.sin(k*.9+t*4)+(d*(k%3)*46+d*500*max(0,prog(cutx-x,0,900))**1.3); 
        if x+74<=1500 and not d: c.drawLine(x,yy,x+74,y+16*math.sin((k+1)*.9+t*4),line(INK,18))
        circ(c,x,yy,38,co[k%2],10)
def s1(c,t,u,m):
    sc=w('scissors')-.15; en=w('enzymes')-.15; cu=w('They')-.05
    if t<cu:
        full(c,('#ffd23c','#f0a020')); [[c.drawLine(k*130-600+q*0,-400,k*130+1000*q-600,2400,line('#d98a14',8,.5)) for k in range(18)] for q in(-1,1)]; z=1 if t>sc else 0
        if t<sc: ring(c,700,1080,2.5*pop(t,A[1]-.1,.3),t*20)
        else: [snip(c,[620,850,610,880,740][k],[760,900,1050,1180,1350][k],1.25*pop(t,sc+k*.07),t,[-20,14,8,-16,10][k],k) for k in range(5)]
        tag(c,'FULL OF...',300,170,A[1],t,'#ffffff') if t<sc else tag(c,'TINY SCISSORS',300,150,sc,t,'#ffffff','#e2392f') if t<en else tag(c,'= ENZYMES',300,180,en,t,'#ffffff','#2f8f5b')
    else:
        full(c,('#4a2a6a','#8a4a9a')); cx=lerp(480,1040,prog(t,cu,A[2])); 
        for q,y in enumerate((800,1080,1320)): chain(c,y,t+q,cx-q*70); snip(c,cx-q*70-70,y+6,1.3,t*1.6,0,q)
        tag(c,'PROTEIN: SNIPPED',300,142,cu,t,'#FFE14D')
    me(c,210,1745,1.3,t,m,look=(.9,-.4),lh=(-60,60),rh=(95,-100),mood=.5 if t<cu else 1,smile=.3)
def s2(c,t,u,m):
    p=w('pineapple',2)-.25; sf=smooth(prog(t,w('soften')-.1,w('soften')+.45)); room(c,t,('#b8453a','#f0a060'),('#8d6a4c','#5a3d2a'),y=1440,deco='tile'); box(c,390,1410,900,120,'#c98a4e',14); steak(c,730,1420,1.12*pop(t,A[2]-.05,.25),t,sf)
    if t>p: y=lerp(300,1420-lerp(300,225,sf),smooth(prog(t,p,p+.3))); ring(c,600,y,.78,t*0,ky=.45); ring(c,850,y+14,.78,30,ky=.45); [snip(c,560+k*170,y-90-20*abs(math.sin(t*8+k)),.62,t,60,k) for k in range(3)] if t>p+.3 else 0
    me(c,205,1745,1.35,t,m,look=(.9,-.2),lh=(-60,60),rh=(110,-90) if t<p else (110,-130),mood=.1,smile=.7); tag(c,'TOUGH STEAK',300,150,A[2],t,'#ffffff') if t<p else tag(c,'PINEAPPLE SPA',300,140,p,t,'#FFE14D') if sf<.5 else tag(c,'SOFT STEAK',300,170,w('soften')+.15,t,'#ffffff','#2f8f5b')
def s3(c,t,u,m):
    g=w('That')-.05; ts=w('tasting')-.1
    if t<g:
        full(c,('#f07a9a','#a82a5a')); cam(c,1.02+.06*prog(u,0,1.6)); M=np.array([1.05,.9+.25*m[1],.1,.75,1.]); me(c,540,2330,2.75,t,M,look=(0,.7),lh=(-120,20),rh=(120,20),mood=.8,smile=.3,blink=False)
        for k,(x,y,r) in enumerate(((150,1290,10),(930,1290,170),(300,760,60))): snip(c,x,y+14*math.sin(t*5+k),1.1*pop(t,A[3]+.15+.1*k),t,r,k)
        tag(c,'ALSO PROTEIN',300,170,w('mouth')-.1,t,'#ffffff','#e2392f')
    else:
        room(c,t,('#3a2a5e','#7a5a9a'),('#6b4a6a','#3a2440'),y=1440,deco='stripe'); pine(c,730,1530,2.7,t,.55+.35*abs(math.sin(t*8)) if t>ts else 0,look=-.9,mood=-.8,l=(-34,-10),r=(44,-40),teeth=False)
        with at(c,730,1530,2.7): poly(c,[(-40,-46),(40,-46),(0,14)],'#ffffff',6); c.drawLine(114,-40,114,-160,line(INK,13)); c.drawLine(114,-40,114,-160,line('#dfe6ee',6)); [c.drawLine(114+q*13,-160,114+q*13,-196,line(INK,9)) for q in(-1,0,1)]; c.drawLine(101,-160,127,-160,line(INK,9))
        j=boil(t*3,3,7); me(c,225+j,1745,1.4,t,m,look=(.9,-.3),lh=(-20,-96),rh=(20,-96),mood=1,smile=-.6,lean=-5); [flash(c,235+x,1235+y,26,int(t*10)+k) for k,(x,y) in enumerate(((-150,60),(150,90),(150,-40)))]
        tag(c,'THAT TINGLE?',300,160,g,t,'#ffffff') if t<ts else tag(c,'MMM. HUMAN.',300,170,ts,t,'#FFE14D')
def s4(c,t,u,m):
    d=w('pineapple',4)-.2; nv=w('never')-.15; k=smooth(prog(t,nv,nv+.9)); cu=w('cuts')-.15; room(c,t,('#3a8ab0','#a8dce0'),('#e8d8b8','#b89a6a'),y=1400,deco='tile'); box(c,370,1400,900,90,'#ffffff',10); z=1+.06*k; gel(c,720,1390,1.12,t,k)
    y=lerp(500,1390-1.12*lerp(350,60,k),smooth(prog(t,d,d+.3))); 
    if t>d: ring(c,720+185*k,y-20-10*k,.8,10,ky=.5)
    for q in (-1,1) if t>nv else ():
        with at(c,720+q*lerp(320,270,k),1390-lerp(230,150,k)-10*abs(math.sin(t*9+q)),.8): c.scale(-q,1); snip(c,0,0,1,t,0,q)
    me(c,215,1745,1.35,t,m,look=(.9,-.3),lh=(-60,60) if t<nv else (-60,-110),rh=(105,-90),mood=.2 if t<nv else 1,smile=.5 if t<nv else -.5); tag(c,'WOBBLY GELATIN',300,140,A[4],t,'#ffffff') if t<nv else tag(c,'NEVER SETS',300,190,nv,t,'#ffffff','#e2392f') if t<cu else tag(c,'PINEAPPLE SOUP',300,140,cu,t,'#FFE14D')
def s5(c,t,u,m):
    h=w('heat')-.15; st=w('stop')-.15; hot=t>h; land(c,t,('#e8784a','#f7b070','#ffe0a8'),('#7cb85a','#3f7d3c'),1300,sun=(200,760,80),clouds=1)
    [curve(c,[(700+q*170,1400),(700+q*220,1700)],20) for q in(-1,1)]; blob(c,[(420,1290),(980,1290),(930,1420),(700,1470),(470,1420)],'#3b4250',14)
    if hot: [blob(c,[(480+k*78-34,1290),(480+k*78+34,1290),(480+k*78+12,1200-40*abs(math.sin(t*9+k))),(480+k*78,1140-50*abs(math.sin(t*9+k)))],['#ff8a1f','#ffd21f'][k%2],7) for k in range(7)]
    c.drawLine(400,1276,1000,1276,line(INK,18)); [ring(c,540+k*300,1225,.95,0,hot and t>w('Grill')+.2,ky=.45) for k in range(2)]
    for k in range(3): x=485+k*215; lim=t>st+k*.08; q=prog(t,st+k*.08,st+k*.08+.35); snip(c,x,lerp(1010-16*abs(math.sin(t*9+k)),1075,q),.85,t,lerp(0,24,q),k,lim)
    if hot and not t>st: [c.drawCircle(500+k*200+30,935+((t*200+k*50)%60),9,fill('#4fb4ee')) for k in range(3)]
    me(c,215,1745,1.35,t,m,look=(.9,-.4),lh=(-60,60),rh=(110,-90),mood=-.2 if hot else .3,smile=.7); tag(c,'WEAK SPOT?',300,170,A[5],t,'#ffffff') if not hot else tag(c,'HEAT!',300,220,h,t,'#ffffff','#e2392f') if t<st else tag(c,'SCISSORS: OFF',300,150,st,t,'#FFE14D')
def s6(c,t,u,m):
    s=w('So',-1)-.05; 
    if t<s:
        full(c,('#4ab0a0','#1f6a70')); M=np.array([1.0,.75+.35*m[1],.1,.75,1.]); me(c,540,2330,2.75,t,M,look=(math.sin(t*5)*.4,.7),lh=(-120,20),rh=(120,20),mood=.1,smile=.9,blink=False)
        for q in(-1,1): guy(c,540+q*330,1560,.72,t+q,None,look=(-q*.8,0),shirt='#e8743a',hatfn=hard,flip=1,lh=(-60,40) if q>0 else (-50,50),rh=(60,-20+50*math.sin(t*14)) if q<0 else (50,50),smile=.8,seed=q+2); 
        guy(c,300,1010,.62,t,None,look=(.6,.5),shirt='#e8743a',hatfn=hard,lh=(-50,50),rh=(60,-60+50*math.sin(t*14)),seed=5); tag(c,'REPAIR CREW',300,170,A[6],t,'#ffffff')
    else:
        burst(c,t*3,'#ffd23c','#f08a2a',540,1050); pine(c,815,1530,2.2,t,0,look=-.7,mood=1,smile=-.8,l=(-20,40),r=(30,-90+14*math.sin(t*8)))
        with at(c,815+2.2*90,1530-2.2*180+30*math.sin(t*8),2.2): c.drawLine(0,30,0,-90,line(INK,9)); blob(c,[(0,-90),(-40,-96),(-84,-84),(-80,-36),(-40,-44),(0,-36)],'#ffffff',7)
        me(c,245,1745,1.6,t,m,look=(.4,-.2),lh=(-60,-120),rh=(118,-50),mood=-.1,smile=1); ring(c,245+1.6*148,1745-1.6*300,.7,t*40,True)
        [box(c,(k*173)%1080,(k*211+t*600)%1900-60,22,34,['#e2392f','#4ac0b0','#ffffff','#8a4ad0'][k%4],4,5) for k in range(22)]; tag(c,'HUMAN 1, FRUIT 0',300,140,s,t,'#ffffff','#2f8f5b')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6],{3:lambda t:1720 if t<w('That')-.05 else 1510,6:lambda t:1720 if t<w('So',-1)-.05 else 1510})
if __name__=='__main__': cli('pineapple_bites',draw,X.dur)
