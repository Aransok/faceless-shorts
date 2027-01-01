from stickman.kit import *
import stickman.cast as _cast
X=T('vanilla_trick'); w=X.word; A=[l[0] for l in X.lines]
BROWN='#8a5636'; PET='#eef0b0'
def curls(c,s=1,co=None):
    with at(c,0,0,s): [circ(c,x,y,r,'#2a1c1a',7) for x,y,r in((-78,26,26),(78,26,26),(-66,-14,32),(66,-14,32),(-28,-36,36),(28,-38,36))]; [c.drawCircle(x,y,r,fill('#2a1c1a')) for x,y,r in((-40,-8,30),(40,-8,30),(0,-16,34))]
def kid(c,x,y,s,t,**k):
    """Edmond Albius, twelve"""
    sk,fl=_cast.SKIN,_cast.fill; _cast.SKIN=BROWN; _cast.fill=lambda h,a=1.,**q: fl('#6e4028' if h=='#f3d9b8' else h,a,**q)
    try: shadow(c,x,y+8,200*s); guy(c,x,y,s,t,None,shirt='#f4ead0',hatfn=curls,seed=7,**k)
    finally: _cast.SKIN,_cast.fill=sk,fl
def hand_at(x,y,s,hx,hy): return ((hx-x)/s-30,(hy-y)/s+248)
def stick(c,x,y,s=1.,rot=-50): 
    with at(c,x,y,s,rot): c.drawLine(-20,0,120,0,line(INK,20)); c.drawLine(-20,0,120,0,line('#d9a050',9))
def flower(c,x,y,s=1.,t=0,op=1.,face='X',look=0,rot=0,wilt=0.,smile=.8,eyes_=True):
    """vanilla orchid, x,y = centre"""
    co=mix(PET,'#a8874a',wilt)
    with at(c,x,y,s,rot):
        for k,a in enumerate((-90,-162,-18,128,52)):
            with at(c,0,0,1,a*1.+ (90-a)*.55*(1-op)+ (40*wilt if k<3 else 0)): L=250*lerp(.75,1,op); blob(c,[(10,-20),(90,-52*lerp(.5,1,op)),(L*.8,-40*lerp(.5,1,op)),(L,0),(L*.8,40*lerp(.5,1,op)),(90,52*lerp(.5,1,op)),(10,20)],co,11); c.drawLine(60,0,L*.78,0,line(mix('#b9c46a','#6b5a2a',wilt),6))
        circ(c,0,10,98*lerp(.6,1,op),mix('#fff7c4','#b8975a',wilt),11); [c.drawLine(70*math.cos(a),10+70*math.sin(a),90*math.cos(a),10+90*math.sin(a),line('#f0b429',9)) for a in[k*math.pi/9 for k in range(1,9)]] if op>.8 else 0
        if eyes_: eyes(c,0,-12,1.3,look); mouth(c,0,40,56,np.array(MS[face]),smile,7,INK)
def pod(c,x,y,L=260,rot=0,co='#6fae3c',s=1.):
    with at(c,x,y,s,rot): blob(c,[(-9,0),(-21,40),(-19,L*.7),(0,L),(15,L*.7),(20,40),(9,0)],co,9); curve(c,[(-6,40),(-4,L*.7)],5,mix(co,'#ffffff',.4))
def cone(c,x,y,s=1.,t=0,face=None,look=0,rot=0,crown_=False,flecks=True):
    """x,y = tip"""
    with at(c,x,y,s,rot):
        poly(c,[(0,0),(-118,-270),(118,-270)],'#e0a050',12); [(c.drawLine(-100+k*46,-262,-40+k*24-10,-120+k*8,line('#a86a24',7)),c.drawLine(100-k*46,-262,40-k*24+10,-120+k*8,line('#a86a24',7))) for k in range(4)]
        blob(c,[(-150,-270),(-166,-350),(-126,-460),(0,-512),(126,-460),(166,-350),(150,-270),(96,-240),(50,-272),(0,-226),(-50,-272),(-100,-240)],'#fff3cf',13); flecks and [c.drawCircle(a,b,5,fill('#3a2418')) for a,b in((-110,-300),(-90,-420),(100,-430),(120,-310),(30,-470),(-30,-466),(0,-280),(70,-300),(-60,-310))]; c.drawOval(skia.Rect.MakeXYWH(-116,-444,50,70),fill('#ffffff',.9))
        if face: eyes(c,0,-380,1.5,look); mouth(c,0,-322,70,np.array(MS[face]),.9,8,INK)
        if crown_: 
            with at(c,0,-494,1.,5+4*math.sin(t*6)): crown(c)
def bee(c,x,y,s=1.,t=0,flip=1,hard_=False):
    with at(c,x,y+12*math.sin(t*9),s):
        c.scale(flip,1); [oval(c,q,-104,44,74*abs(math.cos(t*38))+12,'#dff4ff',8) for q in(-42,26)]; blob(c,[(-130,0),(-100,-62),(0,-80),(90,-60),(120,0),(90,60),(0,78),(-100,60)],'#ffc21a',12); c.save(); [c.drawLine(q,-66,q,66,line(INK,26)) for q in(-60,0)]; c.restore(); poly(c,[(-126,-12),(-168,0),(-126,12)],INK,4); eyes(c,66,-14,1.,.5); mouth(c,70,28,40,np.array(MS['D' if int(t*6)%2 else 'X']),.9,6,INK)
        if hard_: 
            with at(c,58,-56,.72,8): hard(c)
def vines(c,t,y=1450,a=('#2f7a5a','#8cc47a'),n=5):
    full(c,a)
    for k in range(-1,n+1):
        x=k*240+40; box(c,x-20,420,40,y-380,'#7a5230',6); curve(c,[(x+(44 if j%2 else -44),y-j*110) for j in range(10)],16,'#2f6d2f')
        for j in range(8): 
            with at(c,x+(54 if j%2 else -54),y-60-j*118,.9,(36 if j%2 else -36)+4*math.sin(t*2+j+k)): blob(c,[(0,0),(-36,-46),(0,-120),(36,-46)],'#4a9a40',8)
    ground(c,y,('#8a6a3c','#4f3a22'))
def s0(c,t,u,m):
    burst(c,t*2.5,'#ff8fb0','#a83a6a',650,1250); cam(c,1.02+.06*prog(t,0,2.8),600,1120); k=w('twelve')-.2; h=prog(t,w('trick')-.15,w('trick')+.2)
    cone(c,655,1690,1.72,t,'D' if int(t*5)%2 else 'E',look=-.6,rot=3*math.sin(t*5)); kid(c,915,1750,1.0,t,look=(-.5,-.2),rh=(62,-185+10*math.sin(t*10)),lh=(-70,50),smile=1); stick(c,915+92,1750-248-185+10*math.sin(t*10),1.2,-100)
    me(c,240,1785,1.4,t,m,look=(.9,-.3),lh=(-50,-110+wave_(t,9)),rh=(110,-60),mood=.9,smile=.5,blink=False); tag(c,'THANK A 12 YEAR OLD',300,124,-1,t,'#FFE14D'); tag(c,'VANILLA',440,110,-1,t,INK,'#fff6e6',rot=2)
def s1(c,t,u,m):
    o=w('orchid')-.25; op=w('opens')-.2; dd=w('day')-.15
    if t<o: 
        full(c,('#3f8a7a','#a8dcc0')); pod(c,620,760,640,-14+4*math.sin(t*5),'#4a2c1e',1.5); pod(c,800,740,640,10+4*math.sin(t*5+1),'#5a3826',1.5); tag(c,'VANILLA PODS',300,160,A[1],t,'#ffffff')
    else:
        v=prog(t,op,dd+.1); nt=smooth(prog(t,dd-.1,dd+.15)); land(c,t,(mix('#5cb8e8','#1a2450',nt),mix('#bfe6ef','#54699b',nt),mix('#fff3d0','#c97a6a',nt)),(mix('#7cb85a','#2a4a4a',nt),mix('#3f7d3c','#1a2f3a',nt)),y=1440,sun=(lerp(120,960,v),lerp(1000,1100,v)-420*math.sin(v*math.pi),95),clouds=2)
        curve(c,[(700,2000),(640,1700),(700,1300)],30); curve(c,[(700,2000),(640,1700),(700,1300)],16,'#3f8a3c'); flower(c,700,1210,1.35,t,lerp(.1,1,out(prog(t,op,op+.45))) if t<dd else lerp(1,.25,nt),'X' if t<op else 'D' if t<dd else 'X',look=-.5,rot=4*math.sin(t*3)+14*nt,wilt=nt,smile=.9 if t<dd else -.7)
        tag(c,'AN ORCHID',300,190,o,t,'#FFE14D') if t<op else tag(c,'OPEN: 1 DAY',300,170,op,t,INK,'#a4e05a') if t<dd else tag(c,'CLOSED',300,220,dd,t,'#ffffff','#e2392f')
    me(c,220,1770,1.35,t,m,look=(.9,-.5),lh=(-60,60) if t<dd else (-60,-110),rh=(110,-90),mood=.2 if t<dd else 1,smile=.6 if t<dd else -.5)
def s2(c,t,u,m):
    e=w('Everywhere')-.08; n=w('no',-1)-.15 if 0 else w('made')-.0
    if t<e:
        land(c,t,('#f2a04a','#ffd68a','#fff0cf'),('#7cb85a','#3f7d3c'),y=1440,sun=(200,650,90),clouds=2); curve(c,[(760,2000),(730,1700),(760,1360)],28); curve(c,[(760,2000),(730,1700),(760,1360)],14,'#3f8a3c'); flower(c,760,1280,1.25,t,1,'E',rot=6*math.sin(t*8)); j=prog(t,w('bees')-.25,w('bees')+.25); bee(c,lerp(1250,600,back(j)),1010,1.25,t,-1 if j<1 else 1,True); j>=1 and bee(c,950,850,.8,t+1,-1,True)
        tag(c,'MEXICO',300,210,A[2],t,'#ffffff') if t<w('bees')-.1 else tag(c,'BEE ON DUTY',300,170,w('bees')-.1,t,INK,'#ffc21a'); me(c,215,1770,1.35,t,m,look=(.9,-.5),lh=(-60,60),rh=(110,-100),mood=.1,smile=.9)
    else:
        full(c,('#6a7a9a','#c8ccd8')); [c.drawLine(k*90,-300,k*90-200,2200,line('#ffffff',5,.12)) for k in range(0,20)]; ground(c,1500,('#9aa07a','#5f6a4a'))
        for k,x in enumerate((480,900,690)): yy=(1260,1260,1330)[k]; s=(.72,.72,1.05)[k]; curve(c,[(x,2000),(x-20,1700),(x,yy)],24); curve(c,[(x,2000),(x-20,1700),(x,yy)],11,'#3f8a3c'); flower(c,x,yy,s,t+k,1,'X',look=(math.sin(t*3+k)),rot=5*math.sin(t*2+k),smile=-.9)
        q=(t-e)/2.2; 
        with at(c,1200-1300*q,1780-50*abs(math.sin(t*6)),1,-t*300): [curve(c,[(95*math.cos(a+k),95*math.sin(a+k)) for a in(0,1.6,3.3,4.6)],8,'#8a6a3c') for k in range(7)]
        me(c,205,1770,1.3,t,m,look=(.9,-.4),lh=(-95,-60),rh=(95,-60),mood=1,smile=-.5); tag(c,'EVERYWHERE ELSE',300,140,e,t,'#ffffff') if t<n else tag(c,'0 BEANS',300,220,n,t,'#ffffff','#e2392f')
def s3(c,t,u,m):
    b=w('boy')-.7; ed=w('Edmond')-.15; st=w('picked')-.1; vines(c,t); z=prog(t,b,b+.5); kx=lerp(1300,700,smooth(z)); ky=1690; 
    hx,hy=(kx+60,lerp(1740,1000,smooth(prog(t,st+.1,st+.55)))) if t>st else (kx+130,1400)
    flower(c,890,830,.7,t,1,'X',look=-.6,rot=5*math.sin(t*3)); flower(c,420,900,.5,t+1,1,'X',look=.6,rot=5*math.sin(t*3+1))
    bend=8*math.sin(prog(t,st-.1,st+.5)*math.pi); kid(c,kx,ky,1.55,t,look=(-.5,0) if t<st else (.3,-.8),lh=(-70,70+8*math.sin(t*10)*(z<1)),rh=hand_at(kx,ky,1.55,hx,hy),lean=bend,smile=.8,lf=(-38-20*math.sin(t*14)*(z<1),0),rf=(38+20*math.sin(t*14)*(z<1),0))
    if t>st: stick(c,hx,hy,1.5,-70); u_=t-st; t>st+.5 and [c.drawLine(hx+70+math.cos(a)*50,hy-130+math.sin(a)*50,hx+70+math.cos(a)*(80+10*math.sin(t*12)),hy-130+math.sin(a)*(80+10*math.sin(t*12)),line('#FFE14D',11)) for a in[k*math.pi/4 for k in range(8)]]
    me(c,205,1790,1.35,t,m,look=(.9,-.2),lh=(-60,60),rh=(105,-80),mood=.3,smile=.5); tag(c,'1841',300,230,A[3],t,'#FFE14D') if t<ed else tag(c,'EDMOND ALBIUS, 12',300,140,ed,t,INK,'#fff6e6') if t<st else tag(c,'ONE TINY STICK',300,160,st,t,'#FFE14D')
def s4(c,t,u,m):
    f=w('lifted')-.1; p=w('pressed')-.1; g=w('beans',-1)-.15
    if t<g:
        full(c,('#2f8a6a','#1f4f4a')); cam(c,1.0+.08*prog(t,A[4],g),640,1060); lf=smooth(prog(t,f,f+.35)); pr=prog(t,p,p+.25)
        # cut through the flower: tube, flap in the middle, pollen above, sticky part below
        for a in(-60,-120,0,180): 
            with at(c,660,1010,1,a): blob(c,[(0,-60),(280,-150),(560,-70),(640,0),(560,70),(280,150),(0,60)],PET,13); c.drawLine(200,0,540,0,line('#b9c46a',9))
        circ(c,660,1040,300,'#fff7c4',14); blob(c,[(590,760),(730,760),(770,900),(740,1010),(580,1010),(550,900)],'#f4e7a0',12); sq=34*math.sin(pr*math.pi)
        circ(c,640,962+pr*120,34,'#ffc21a',9); circ(c,690,966+pr*120,34,'#ffc21a',9); blob(c,[(560,1150),(770,1150),(740,1240),(590,1240)],'#a4d070',12)
        with at(c,560,1040,1,-62*lf): blob(c,[(0,-22),(200,-26),(226,4),(190,30),(0,22)],'#e88aa8',11)
        sx,sy=lerp(1100,720,lf),lerp(1300,1052-120*lf,lf); 
        if t<p+.05: stick(c,sx+40,sy+90,2.2,-130); 
        else:
            
            with at(c,690,lerp(860,990,smooth(pr)),1,52): blob(c,[(-72,-900),(72,-900),(76,-120),(52,-20),(0,0),(-52,-20),(-76,-120)],BROWN,13); blob(c,[(-38,-90),(38,-90),(34,-26),(0,-12),(-34,-26)],'#c99a78',7)
        pr>=1 and [c.drawLine(665+math.cos(a)*190,1100+math.sin(a)*190,665+math.cos(a)*250,1100+math.sin(a)*250,line('#FFE14D',14)) for a in[k*math.pi/5+t for k in range(10)]]
        tag(c,'1. LIFT THE FLAP',300,150,A[4],t,'#ffffff') if t<p else tag(c,'2. PRESS',300,200,p,t,'#FFE14D')
        c.resetMatrix()
    else:
        vines(c,t,1500,('#f2b04a','#ffe29a')); k=prog(t,g,g+.5); [pod(c,x,690+30*(j%2),lerp(20,430,back(clamp(k*1.3-j*.08))),5*math.sin(t*4+j),s=1.25) for j,x in enumerate((420,530,640,750,860,970))]; c.drawLine(330,690,1200,690,line(INK,30)); c.drawLine(330,690,1200,690,line('#3f8a3c',16))
        kid(c,700,1750,1.15,t,look=(-.2,-.7),lh=(-60,-120+12*math.sin(t*12)),rh=(60,-120-12*math.sin(t*12)),smile=1); tag(c,'BEANS!',300,230,g,t,'#ffffff','#2f8f5b')
    me(c,190,1800,1.25,t,m,look=(.9,-.6),lh=(-50,60),rh=(90,-90) if t<g else (70,-130),mood=.4,smile=.7)
def s5(c,t,u,m):
    h=w('hand')-.3; hw=w('his',-1)-.15
    if t<hw:
        vines(c,t,1500,('#3a8ab0','#b8e4dc')); k=0
        for r,(y,s) in enumerate(((1290,.62),(1560,.8))):
            for j in range(4): x=330+j*240+(60 if r else 0)-((t*40)%60); flower(c,x+70*s/.7,y-330*s,.34*s/.7,t+j,1,'X',rot=6*math.sin(t*6+j)); guy(c,x,y,s,t+j*.7,None,look=(.6,-.5),shirt=['#e2392f','#3a6fb0','#f3b23c','#8a4ad0'][(j+r)%4],hatfn=cap if j%2 else bare,hatc='#2f8f5b',lh=(-60,50),rh=(70,-70+34*math.sin(t*11+j*1.3)),smile=.8,seed=j+r*4); stick(c,x+(100)*s,y-248*s+(-70+34*math.sin(t*11+j*1.3))*s,s*.9,-50)
        tag(c,'STILL DONE',300,180,A[5],t,'#ffffff') if t<h else tag(c,'BY HAND',300,230,h,t,'#FFE14D')
    else:
        room(c,t,('#5a2f6a','#a86a9a'),('#8d6a4c','#4a2d3a'),y=1500,deco='panel'); k=pop(t,hw,.25)
        with at(c,690,1480,k,1.5*math.sin(t*5)):
            box(c,-290,-860,580,800,'#f3c04a',20,15); box(c,-235,-805,470,690,'#8cc4b0',10,11); c.save(); c.clipRect(skia.Rect.MakeXYWH(-230,-800,460,680)); kid(c,-10,60,1.55,t,look=(0,0),rh=(70,-60),smile=1); stick(c,-10+155,60-1.55*308,1.3,-75); c.restore(); box(c,-190,-120,380,90,'#fff6e6',8,10); text(c,'EDMOND ALBIUS',0,-54,'big',56,INK)
        tag(c,'HIS WAY',300,230,hw,t,'#FFE14D')
    me(c,190,1800,1.25,t,m,look=(.9,-.5),lh=(-50,60),rh=(90,-90),mood=.2,smile=.9)
def s6(c,t,u,m):
    p=w('plain')-.15; burst(c,t*3,'#ffd23c','#e8703a',640,1100); [box(c,(k*173)%1080,(k*211+t*600)%1900-60,22,34,['#e2392f','#4ac0b0','#ffffff','#8a4ad0'][k%4],4,5) for k in range(22)]; cone(c,640,1660,1.6*(1+.03*math.sin(t*9)),t,'D' if t>p else 'X',look=-.3,crown_=True); kid(c,915,1740,1.05,t,look=(-.5,-.3),lh=(-60,50),rh=(55,-185+12*math.sin(t*11)),smile=1)
    me(c,235,1780,1.4,t,m,look=(.9,-.4) if t<p else (0,0),lh=(-60,-120) if t>p else (-60,60),rh=(110,-70),mood=.1,smile=1)
    tag(c,'PLAIN? NO.',300,210,p,t,'#ffffff','#e2392f') if t>p else tag(c,'VANILLA',300,210,A[6],t,'#ffffff')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6],{0:1740,1:1720,2:1720,3:1745,4:1720,5:1720,6:1740})
if __name__=='__main__': cli('vanilla_trick',draw,X.dur)
