from stickman.engine import *
from stickman.cast import *
X=T('syrup'); L=X.lines; w=X.word; PLAID='#d6303a'
R3=np.random.default_rng(4); FL=[(R3.uniform(-100,W+100),R3.uniform(0,H),R3.uniform(3,9),R3.uniform(60,170)) for _ in range(70)]
def host(c,x,y,s,t,m,look=(0,0),**k): guy(c,x,y-m[1]*7,s,t,m,look,shirt=PLAID,hatfn=toque,hatc=PLAID,**k)
def thief(c,x,y,s,t,m=None,look=(0,0),**k): k.setdefault('smile',.6); guy(c,x,y,s,t,m,look,shirt='#3a3346',hatfn=beanie,mask=True,hatc='#2a2433',**k)
def warehouse(c,t,camx=0,rows=5,fy=1330,gone=None,s=.98):
    c.drawRect(skia.Rect.MakeLTRB(-300,-1400,W+300,fy+5),skia.Paint(Shader=grad(0,fy,['#233a52','#3f6680','#6d93a3'])))
    for k in range(-2,8): x=k*260-(camx*.3)%260; c.drawLine(x,-300,x,fy,line('#1b2d40',18,.6))
    for k in range(3): x=180+k*360; c.drawPath(path([(x-34,-20),(x+34,-20),(x+230,fy),(x-230,fy)],True),fill('#ffe9b0',.10)); c.drawOval(skia.Rect.MakeXYWH(x-46,-34,92,40),fill('#fff3cf'))
    c.drawRect(skia.Rect.MakeLTRB(-300,fy,W+300,H+300),skia.Paint(Shader=grad(fy,H,['#7d8792','#4a525e'])))
    for r in range(rows):
        for k in range(-1,8):
            x=k*168-(camx)%168+(84 if r%2 else 0); 
            if gone and gone(r,k): continue
            barrel(c,x,fy+44-r*192*s,s)
def snow(c,t,wind=60):
    for x,y,r,v in FL: c.drawCircle((x-t*wind*(r/5))%(W+200)-100,(y+t*v)%H,r,fill('#ffffff',.8))
def night(c,t,hor=1150,cx=0):
    c.drawRect(skia.Rect.MakeLTRB(-300,-300,W+300,hor+5),skia.Paint(Shader=grad(0,hor,['#0d1433','#24386b','#5b7bab']))); c.drawCircle(820,560,95,fill('#fff8df')); c.drawCircle(785,540,88,fill('#1d2d5c',.9))
    for lay,(sp,co,hh) in enumerate(((.12,'#1f3a55',230),(.35,'#15293f',330))):
        for k in range(-1,14):
            x=k*110-(cx*sp)%110+lay*40; h=hh*(.75+.25*math.sin(k*2.3+int(cx*sp//110)*2.3+lay)); y=hor+10
            for q in range(3): c.drawPath(path([(x,y-h+q*h*.22),(x-34-q*16,y-h*.55+q*h*.26),(x+34+q*16,y-h*.55+q*h*.26)],True),fill(co))
    c.drawRect(skia.Rect.MakeLTRB(-300,hor,W+300,H+300),skia.Paint(Shader=grad(hor,H,['#dfeaf7','#9fb6d6'])))
def truck(c,x,y,t,load=3,cx=0,juice=None):
    b=abs(math.sin(t*20))*10; c.save(); c.translate(x,y-b); c.drawOval(skia.Rect.MakeXYWH(-430,50+b,880,50),fill('#24386b',.35))
    for q in range(load): barrel(c,-290+q*160,-90,.92,level=None if juice is None else .8,juice=juice or '#c8761a')
    r=skia.Rect.MakeXYWH(-400,-100,560,60); c.drawRect(r,fill('#8a5a34')); c.drawRect(r,line(INK,11))
    p=path([(160,-40),(160,-330),(320,-330),(370,-190),(440,-170),(450,-40)],True); c.drawPath(p,fill('#c23a3a')); c.drawPath(p,line(INK,12)); q=path([(190,-295),(300,-295),(335,-195),(190,-195)],True); c.drawPath(q,fill('#bfe6f2')); 
    c.save(); c.clipPath(q,skia.ClipOp.kIntersect,True); thief(c,255,-20,.62,t,None,(.6,0)); c.restore(); c.drawPath(q,line(INK,9))
    c.drawPath(path([(445,-120),(980,-220),(980,60)],True),fill('#fff3b0',.32)); c.drawCircle(440,-110,20,fill('#fff3b0')); c.drawCircle(440,-110,20,line(INK,7))
    for wx in(-270,40,320):
        c.drawCircle(wx,-10,72,fill(INK)); c.drawCircle(wx,-10,34,fill('#b9c2cc'))
        for k in range(5): an=t*18+k*1.257; c.drawLine(wx,-10,wx+32*math.cos(an),-10+32*math.sin(an),line(INK,6))
    c.restore()
def draw(c,t,i):
    s=shot_at(L,t); a,b=L[s]; u=t-a; m=X.m(t); c.save()
    if s==0:
        rb=w('robbed')-.12; k=back(prog(t,rb,rb+.25)); cam(c,1.02+.05*smooth(u/4)+.07*out(prog(t,rb,rb+.2)),560,950); warehouse(c,t,0)
        shadow(c,330,1640,320); sneak=smooth(prog(t,rb-.2,b+.1))
        x=lerp(1350,820,back(prog(t,rb-.35,rb+.05),.6)); thief(c,x,1640,1.35,t,None,(-.8,0),lh=(-85,-165),rh=(85,-165),lf=(-38+20*math.sin(t*16),0),rf=(38-20*math.sin(t*16),0)); barrel(c,x,1135+8*math.sin(t*16),.95)
        if t<rb-.3: barrel(c,820,1650,1.35)
        host(c,320,1640,1.5,t,m,(.9 if t>rb else 0,-.1),lh=(-90,60),rh=((120,-70+10*math.sin(t*8)) if t<rb else (100,-120)),mood=-.1 if t<rb else 1,smile=.4 if t<rb else -.3)
        tag(c,'MAPLE SYRUP',290,170,-1,t,'#FFE14D'); tag(c,'EMERGENCY STASH' if t<rb else 'ROBBED',440,92,-1 if t<rb else rb,t,INK if t<rb else '#ffffff','#fff6e6' if t<rb else '#e2392f',rot=2)
    elif s==1:
        o=w('One')-.12
        if t<o:
            y=lerp(0,-520,smooth(prog(t,w('Blue')-.2,o))); c.save(); c.translate(0,-y); warehouse(c,t,0,rows=10); c.restore(); shadow(c,540,1690,320); host(c,540,1690,1.5,t,m,(0,-.9*smooth(prog(t,5.6,6.4))),lh=(-110,-60),rh=(110,-60),mood=.3); tag(c,'100% REAL',300,170,a,t,'#FFE14D')
        else:
            cam(c,1+.05*smooth((t-o)/2.4)); c.drawRect(skia.Rect.MakeLTRB(-300,-300,W+300,H+300),skia.Paint(Shader=grad(0,H,['#f3b23c','#d9762a']))); 
            for k in range(16): an=k*math.pi/8+t*.25; c.drawPath(path([(540,1000),(540+1600*math.cos(an),1000+1600*math.sin(an)),(540+1600*math.cos(an+.2),1000+1600*math.sin(an+.2))],True),fill('#ffe08a',.35))
            th=w('thirteen')-.1; tip=lerp(0,9,back(prog(t,th,th+.4))); c.drawPath(path([(540,760),(460,1330),(620,1330)],True),fill('#5a3d2a')); c.drawPath(path([(540,760),(460,1330),(620,1330)],True),line(INK,11))
            c.save(); c.translate(540,770); c.rotate(-tip); c.drawLine(-330,0,330,0,line(INK,30)); c.drawLine(-330,0,330,0,line('#c9a227',14)); c.restore(); dx,dy=330*math.cos(math.radians(tip)),330*math.sin(math.radians(tip))
            for sx,yy in((-1,770+dy),(1,770-dy)): xx=540+sx*dx; c.drawLine(xx,yy,xx-110,yy+300,line(INK,7)); c.drawLine(xx,yy,xx+110,yy+300,line(INK,7)); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(xx-130,yy+295,260,30),14,14); c.drawRRect(r,fill('#c9a227')); c.drawRRect(r,line(INK,9))
            barrel(c,540-dx,770+dy+298,1.15); n=int(clamp((t-o-.3)/.9)*13+.01)
            for q in range(n): barrel(c,540+dx-88+(q%4)*58,770-dy+298-(q//4)*62,.31,co='#2b2b33',leaf=False)
            host(c,540,1690,1.15,t,m,(0,-.7),lh=(-120,-60),rh=(120,-60),mood=.6); tag(c,'13x',290,230,th,t,'#ffffff'); tag(c,'THE PRICE OF OIL',430,88,th+.12,t,INK,'#fff6e6',rot=2)
    elif s==2:
        d=w('drained')-.12; br=w('brought')-.12
        if t<d: cam(c,1,540,960+5*math.sin(t*30)); night(c,t,1150,t*900); snow(c,t,420); truck(c,470,1470,t,3); tag(c,'STEP 1: DRIVE',300,120,a,t,'#ffffff',None)
        elif t<br:
            cam(c,1.04); c.drawRect(skia.Rect.MakeLTRB(-300,-300,W+300,1330),skia.Paint(Shader=grad(0,1330,['#4a2f22','#7a4b2e']))); 
            for k in range(-1,8): c.drawLine(k*170,-300,k*170,1330,line('#38221a',9))
            floor(c,1330); lv=lerp(.95,.05,prog(t,d,br)); c.save(); c.translate(0,0); barrel(c,360,1010,1.5,level=lv); c.restore(); r=skia.Rect.MakeXYWH(215,1010,290,40); c.drawRect(r,fill('#8a5a34')); c.drawRect(r,line(INK,9)); [c.drawLine(q,1050,q,1400,line(INK,20)) for q in(245,475)]
            p=path([(480,960),(600,960),(620,1100),(620,1300)],sm=True); c.drawPath(p,line(INK,34)); c.drawPath(p,line('#e09428',22)); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(520,1290,210,190),20,20); c.drawRRect(r,fill('#c8761a')); c.drawRRect(r,line(INK,11)); thief(c,860,1640,1.4,t,m,(-.8,-.2),lh=(-130,-10+10*math.sin(t*14)),rh=(90,60)); tag(c,'STEP 2: DRAIN',300,120,d,t,'#ffffff')
        else:
            cam(c,1.0); warehouse(c,t,0,rows=5); 
            thief(c,540,1500,1.35,t,m,(0,.5),lh=(-130,-30),rh=(130,-30))
            for q in range(3): x=250+q*290; barrel(c,x,1660-lerp(500,0,back(prog(t,br+q*.12,br+.25+q*.12))),1.35,level=.9,juice='#58b8ee')
            tag(c,'STEP 3: WATER',300,120,br,t,'#8fdcff')
    elif s==3:
        cam(c,1+.05*smooth(u/2)); g=int(prog(t,a,b)*18); order=[(r,k) for r in(4,3,2) for k in(2,4,0,5,1,3)]; warehouse(c,t,0,gone=lambda r,k:(r,k) in order[:g]); nb=w('Nobody')-.1
        x=lerp(-200,1250,prog(t,a,nb+.2)); thief(c,x,1450,.95,t,None,(.5,0),lf=(-38+34*math.sin(t*14),0),rf=(38-34*math.sin(t*14),0),lh=(-60,-80),rh=(60,-80)); barrel(c,x,1215,.72)
        shadow(c,560,1690,330); host(c,560,1690,1.5,t,m,(0,0) if t<nb else (math.sin(t*7),0),lh=(-90,70),rh=(90,70),mood=.2,smile=0)
        mo=['AUGUST','OCTOBER','DECEMBER','FEBRUARY','APRIL','JUNE'][min(5,int(prog(t,a,b)*6))]; tag(c,mo,300,170,-1,t,'#FFE14D'); t>nb and tag(c,'ALARMS: 0',440,92,nb,t,'#ffffff','#e2392f',rot=2)
    elif s==4:
        f=w('almost')-.05; e=w('empty')-.1; cam(c,1.0+.12*smooth(prog(t,e-.3,e+.1)),540,900); wob=(22*math.sin((t-f)*9)*math.exp(-(t-f)*1.3)) if t>f else 0
        c.save(); c.translate(0,120); warehouse(c,t,0,rows=3,fy=1330); c.restore()
        cl=smooth(prog(t,w('climbed')-.2,f)); py=lerp(1750,1075,cl); 
        barrel(c,540,1280,1.2,rot=wob*.8,level=.0 if t>e-.1 else None)
        guy(c,540+wob*3,py-m[1]*5,1.35,t,m,(0,.8 if t>f else -.6),lh=(-130,-60-wob*3),rh=(130,-60+wob*3) if t>w('climbed') else (110,-20),lf=(-34,0 if cl>=1 else -30*max(0,math.sin(t*14))),rf=(34,0 if cl>=1 else -30*max(0,-math.sin(t*14))),lean=wob,mood=1 if t>f else 0,smile=-.4 if t>f else .1,shirt='#f0d23c',hatfn=lambda c,s,h:(c.drawPath(path([(-92,6),(-80,-60),(0,-92),(80,-60),(92,6)],True,True),fill('#ffffff')),c.drawPath(path([(-92,6),(-80,-60),(0,-92),(80,-60),(92,6)],True,True),line(INK,8)),c.drawLine(-108,2,112,2,line(INK,14))))
        t<=e and tag(c,'INSPECTION DAY',300,130,a,t,'#FFE14D'); t>e and tag(c,'EMPTY',300,170,e,t,'#ffffff','#e2392f',rot=-3)
    elif s==5:
        p=w('pancake')-.35; cam(c,1+.04*smooth(u/4)); c.drawRect(skia.Rect.MakeLTRB(-300,-300,W+300,H+300),skia.Paint(Shader=grad(0,H,['#7b2d3a','#c2543a'])))
        for k in range(12): c.drawCircle((k*211)%W,(k*337)%H,70,fill('#ffffff',.05))
        c.drawOval(skia.Rect.MakeXYWH(120,1490,840,170),fill('#f7f3ea')); c.drawOval(skia.Rect.MakeXYWH(120,1490,840,170),line(INK,11))
        for q in range(5):
            yy=1500-q*52; dr=back(prog(t,a+q*.09,a+.2+q*.09)); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(250,yy-lerp(700,0,dr),580,64),32,32); c.drawRRect(r,skia.Paint(Shader=grad(yy,yy+64,['#f0b45c','#b8702a']),AntiAlias=True)); c.drawRRect(r,line(INK,9))
        k=prog(t,p-.2,p+.8)
        if k>0:
            sy=path([(300,1290),(400,1262),(680,1262),(780,1290),(790,1300+190*k),(740,1300+230*k),(715,1310),(600,1310),(585,1300+300*k),(530,1300+300*k),(515,1310),(380,1310),(365,1300+170*k),(310,1300+140*k)],True,True); c.drawPath(sy,fill('#a8560f',.95)); c.drawPath(sy,line(INK,7))
        host(c,540,1288,1.25,t,m,(0,.1),lh=(-120,40),rh=(120,40),mood=.8 if t<p else -.5,smile=-.2 if t<p else -.1)
        n=int(3000*out(prog(t,a+.5,a+1.4))); d=w('Eighteen')-.1
        if t<d: tag(c,f'{n:,}',310,230,a+.2,t,'#FFE14D'); tag(c,'TONNES, ALMOST',450,84,a+.35,t,INK,'#fff6e6',rot=2)
        else: tag(c,'$18,000,000',310,180,d,t,'#8dffb0'); t>p and tag(c,'OF PANCAKE SAUCE',450,84,p,t,INK,'#fff6e6',rot=2)
    else:
        cam(c,1+.05*u,540,980); warehouse(c,t,0); shadow(c,320,1640,300); shadow(c,790,1640,300)
        host(c,320,1640,1.5,t,m,(.2,-.1),lh=(-90,60),rh=(120,-70+10*math.sin(t*8)),mood=-.1,smile=.4); thief(c,800,1640,1.3,t,None,(-.6,.4),lh=(60,60),rh=(-60,60),mood=1,smile=-.7)
        for q in range(5): x=640+q*80; c.drawLine(x,lerp(200,1130,out(prog(t,a,a+.25))),x,lerp(700,1700,out(prog(t,a,a+.25))),line(INK,26)); c.drawLine(x,lerp(200,1130,out(prog(t,a,a+.25))),x,lerp(700,1700,out(prog(t,a,a+.25))),line('#9aa5b4',12))
        tag(c,'CAUGHT',300,200,a+.25,t,'#ffffff')
    c.restore(); X.caption(c,t,1740 if s==5 or (s==2 and t>w('brought')-.12) else 1510)
if __name__=='__main__': cli('syrup',draw,X.dur)
