"""Reusable cast and sets: the stickman, props, the emu, the outback. Scenes import from here."""
from stickman.engine import *
INK='#1b1420'; SKIN='#fff6e6'
def boil(t,s,k=2.2):  # hand-drawn wobble, changes 8x a second
    q=int(t*8); v=math.sin(q*12.9898+s*78.233)*43758.5453; return (v-math.floor(v)-.5)*2*k
def limb(c,ax,ay,bx,by,l,bend,w,color=INK):
    """rubber hose arm/leg from a to b"""
    dx,dy=bx-ax,by-ay; d=max(1,math.hypot(dx,dy)); h=math.sqrt(max(0,(l*l-d*d)))*.75*bend; mx,my=(ax+bx)/2-dy/d*h,(ay+by)/2+dx/d*h
    p=skia.Path(); p.moveTo(ax,ay); p.quadTo(mx,my,bx,by); c.drawPath(p,line(color,w))
def hat(c,s=1,col1='#8a6a3c'):
    c.save(); c.scale(s,s)
    c.drawPath(path([(-112,0),(-60,-14),(0,-18),(60,-14),(112,-34),(120,-8),(70,16),(0,22),(-80,18)],True,True),fill(col1)); c.drawPath(path([(-112,0),(-60,-14),(0,-18),(60,-14),(112,-34),(120,-8),(70,16),(0,22),(-80,18)],True,True),line(INK,8))
    b=path([(-62,2),(-66,-70),(-30,-96),(0,-80),(32,-98),(66,-68),(60,2)],True,True); c.drawPath(b,fill(col1)); c.drawPath(b,line(INK,8))
    c.drawLine(-56,-14,56,-14,line('#3d2a16',15)); c.restore()
HOST_SHIRT,HOST_HAT='#c8b273','#8a6a3c'; HOST_EXTRA={}   # kit.py adds crown, helmet and goggles versions
def guy(c,x,y,s=1.,t=0,m=None,look=(0,0),lh=(-95,60),rh=(95,60),lf=(-38,0),rf=(38,0),hip=150,lean=0,mood=0,blink=True,hatc='#8a6a3c',hats=1,seed=0,shirt='#c8b273',tilt=0,sq=1,smile=.25,flip=1,gun=None,hatfn=None,mask=False):
    """x,y = ground between the feet. hands relative to shoulders. mood -1 angry .. +1 worried"""
    talks=m is not None
    if talks:  # the narrator always looks the same. Roles only add something on top of his own hat.
        shirt,hatc,mask=HOST_SHIRT,HOST_HAT,False; hatfn=HOST_EXTRA.get(getattr(hatfn,'__name__',''),hat)
    elif getattr(hatfn,'__name__','')=='tophat' and hatc==HOST_HAT: hatc='#2a2433'
    c.save(); c.translate(x,y); c.scale(s*flip,s); c.rotate(lean)
    b=lambda k:boil(t,seed+k,1.8); hy=-hip; sh=hy-120*sq
    limb(c,0,hy,lf[0]+b(1),lf[1],hip*1.04,-.6,15); limb(c,0,hy,rf[0]+b(2),rf[1],hip*1.04,-.6,15)
    for f in(lf,rf): c.drawPath(path([(f[0]-20,f[1]-20),(f[0]+18,f[1]-22),(f[0]+44,f[1]-6),(f[0]+42,f[1]+8),(f[0]-22,f[1]+8)],True,True),fill(INK))
    bd=path([(-34,sh+8),(34,sh+8),(40+b(3),hy+10),(-40+b(4),hy+10)],True,False)
    c.drawPath(bd,fill(shirt)); c.drawPath(bd,line(INK,9)); c.drawLine(-38,hy-10,38,hy-10,line('#4a3420',11)); c.drawLine(0,sh+18,0,hy-22,line(INK,5))
    if talks: sc=path([(-40,sh+2),(40,sh+2),(26,sh+30),(0,sh+62),(-26,sh+30)],True); c.drawPath(sc,fill('#e2392f')); c.drawPath(sc,line(INK,8))
    limb(c,-30,sh+22,-30+lh[0],sh+22+lh[1],150,.8,14)
    if gun: gun(c,rh[0]+30,sh+22+rh[1])
    limb(c,30,sh+22,30+rh[0],sh+22+rh[1],150,-.8,14)
    for hx,hd in((-30+lh[0],lh[1]),(30+rh[0],rh[1])): c.drawCircle(hx,sh+22+hd,17,fill(SKIN)); c.drawCircle(hx,sh+22+hd,17,line(INK,7))
    # head
    c.translate(0,sh+6); c.rotate(tilt); R=92; c.translate(0,-R*.92); c.save(); c.scale(1/sq**.4,sq)
    hd=path([(R*math.cos(k*math.pi/6)*(1.02+b(k)*.006),R*math.sin(k*math.pi/6)*(1+b(k+20)*.006)) for k in range(12)],True,True); c.scale(1.03,1.03)
    c.drawPath(hd,fill(SKIN)); c.save(); c.clipPath(hd,skia.ClipOp.kIntersect,True); c.drawCircle(30,45,100,fill('#f3d9b8',.55)); c.drawCircle(-14,-18,92,fill(SKIN)); c.restore(); c.drawPath(hd,line(INK,10))
    if mask: c.save(); c.clipPath(hd,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeXYWH(-110,-52,220,76),fill('#221c2c')); c.restore(); c.drawPath(hd,line(INK,10))
    lx,ly=look; bl=blink and (t+.9+seed*.37)%2.9<.11
    for e in(-1,1):
        ex=e*31+lx*13; ey=-14+ly*8
        if bl: c.drawLine(ex-17,ey,ex+17,ey,line(INK,8))
        else:
            c.drawOval(skia.Rect.MakeXYWH(ex-21,ey-28,42,56),fill('#ffffff')); c.drawOval(skia.Rect.MakeXYWH(ex-21,ey-28,42,56),line(INK,6)); c.drawCircle(ex+lx*10,ey+ly*13,11,fill(INK)); c.drawCircle(ex+lx*10-4,ey+ly*13-5,4,fill('#ffffff'))
        by=ey-42-(8 if m is not None and m[1]>.5 else 0); c.drawLine(ex-20,by-e*mood*11,ex+20,by+e*mood*11,line(INK,10))
    if m is None: m=np.array(MS['X'])
    mouth(c,lx*12,40,74,m,smile,7,INK); c.restore()
    if hats: c.translate(0,-R*.72*sq); c.rotate(-4); (hatfn or hat)(c,hats*.98,hatc)
    c.restore()
def emu(c,x,y,s=1.,ph=0.,run=1.,flip=1,neck=0.,look=0.,hats=0,t=0,lid=.35,beak=0.,dark=0,bob=1,seed=0,det=True):
    """x,y ground under body. faces right"""
    B=mix('#6b4a33','#2a1a2c',dark); B2=mix('#8c6545','#3a2436',dark); LG=mix('#c9a26a','#3a2436',dark); NK=mix('#7fb0c4','#3b3550',dark); lw=8 if det else 10
    c.save(); c.translate(x,y); c.scale(s*flip,s); by=-250-abs(math.sin(ph))*26*run*bob
    for k,off in((0,math.pi),(1,0)):
        a=ph+off; fx=math.cos(a)*105*run+(-20+40*k)*(1-run); fy=-max(0,math.sin(a))*80*run
        kx=fx*.35-34; ky=(by+fy)*.45-8
        p=skia.Path(); p.moveTo(-10+k*16,by+50); p.lineTo(kx+30,ky); p.lineTo(fx,fy-6)
        c.drawPath(p,line(INK,26)); c.drawPath(p,line(LG,13)); c.drawPath(path([(fx-16,fy-10),(fx+46,fy-2),(fx+44,fy+6),(fx-18,fy+6)],True),fill(INK))
    # neck
    hx=118+look*20; hy=by-250+neck*150; p=skia.Path(); p.moveTo(70,by-20); p.cubicTo(135,by-70,70+neck*60,by-170+neck*80,hx-12,hy+16)
    c.drawPath(p,line(INK,56)); c.drawPath(p,line(NK,40))
    # shaggy body
    pts=[]; n=34
    for k in range(n):
        an=2*math.pi*k/n; r=1+(.09 if k%2 else -.03)+.015*boil(t,seed+k,1); pts.append((-20+150*r*math.cos(an)-(28 if math.cos(an)<-.4 else 0),by+88*r*math.sin(an)+(20 if math.cos(an)<-.5 else 0)))
    P=path(pts,True); c.drawPath(P,fill(B)); c.save(); c.clipPath(P,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeXYWH(-150,by-100,230,110),fill(B2,.8))
    if det:
        for k in range(12): u=-140+k*20; c.drawPath(path([(u,by-30+12*(k%3)),(u-16,by+6+12*(k%3)),(u-34,by+30+10*(k%3))],sm=True),line(mix(B,'#1b1420',.45),5))
    c.restore(); c.drawPath(P,line(INK,lw+2))
    # head
    c.translate(hx,hy); c.rotate(-4+neck*22)
    for k in range(4): c.drawLine(-20-k*4,-22+k*5,-44-k*3,-48+k*15,line(INK,6))
    up=path([(14,-24),(78,-10),(98,8),(40,8+beak*-4)],True); 
    if beak>.05:
        lo=path([(18,8),(80,14+beak*30),(30,24+beak*20)],True); c.drawPath(lo,fill('#5a1022')); c.drawPath(lo,line(INK,7))
    c.drawPath(up,fill('#3c3740')); c.drawPath(up,line(INK,7)); c.drawOval(skia.Rect.MakeXYWH(-44,-44,84,74),fill(mix('#4a4450','#2a1a2c',dark))); c.drawOval(skia.Rect.MakeXYWH(-44,-44,84,74),line(INK,8))
    if det or dark<.5:
        c.drawCircle(4,-14,23,fill('#ff9d1e')); c.drawCircle(4,-14,23,line(INK,6)); c.drawCircle(9,-13,9,fill(INK)); c.drawCircle(6,-17,3.5,fill('#ffffff'))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(-24,-42,58,52*lid+4)); c.drawCircle(4,-14,24,fill('#4a4450')); c.restore(); c.drawLine(-22,-42+52*lid-2,30,-42+52*lid+7,line(INK,8))
    if hats: c.translate(-4,-34); c.rotate(-8); hat(c,.72*hats)
    c.restore()
# ---- sets
R=np.random.default_rng(5); SHR=[(R.uniform(-300,1700),R.uniform(0,1),R.uniform(.6,1.4)) for _ in range(30)]; PEB=[(R.uniform(-300,1500),R.uniform(0,1)**1.4,R.uniform(4,14)) for _ in range(70)]
def outback(c,t,hor=1010,cam=0,sky=('#ff8a3d','#ffc065','#ffe9b0'),land=('#e2703a','#b8472a'),sun=(800,700,150)):
    c.drawRect(skia.Rect.MakeLTRB(-300,-300,W+300,hor+5),skia.Paint(Shader=grad(0,hor,list(sky))))
    if sun: 
        c.drawCircle(sun[0],sun[1],sun[2]*2.6,skia.Paint(Shader=rad(sun[0],sun[1],sun[2]*2.6,[col('#fff6cf',.7),col('#fff6cf',0)]))); c.drawCircle(*sun,fill('#fff8df'))
    for i,(y,h,cc,sp) in enumerate(((hor,90,mix(sky[1],land[0],.45),.08),(hor,46,mix(sky[1],land[0],.75),.18))):
        pts=[(-360,y+4)]+[(k*90-360-(cam*sp)%90,y-h*(.55+.45*math.sin((k+int(cam*sp//90))*1.7+i*2)*math.cos((k+int(cam*sp//90))*.6))) for k in range(21)]+[(W+360,y+4)]
        c.drawPath(path(pts,True),fill(cc))
    c.drawRect(skia.Rect.MakeLTRB(-300,hor,W+300,H+300),skia.Paint(Shader=grad(hor,H,list(land))))
    for x,d,s in SHR:
        z=lerp(.25,1.25,d); y=hor+20+(H-hor)*d*.9; xx=(x-cam*z)%2000-300
        for k in range(5): c.drawLine(xx,y,xx+(k-2)*18*s*z,y-(34-abs(k-2)*7)*s*z,line('#7d8a3a' if s>1 else '#8a5a2c',7*z))
    for x,d,s in PEB: z=lerp(.3,1.2,d); xx=(x-cam*z)%1800-300; c.drawOval(skia.Rect.MakeXYWH(xx,hor+16+(H-hor)*d,s*3*z,s*z),fill('#8f3421',.6))
def shadow(c,x,y,w): c.drawOval(skia.Rect.MakeXYWH(x-w/2,y-w*.07,w,w*.16),fill('#5a1c1c',.38))
def tag(c,s,y,size,t0,t,color='#ffffff',bg=None,x=540,rot=-3):
    k=prog(t,t0,t0+.2)
    if k<=0: return
    q=lerp(1.5,1,back(k)); c.save(); c.resetMatrix(); c.translate(x,y); c.rotate(rot); c.scale(q,q)
    if bg: w=font('big',size).measureText(s)+70; r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-size*.98,w,size*1.24),18,18); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2+9,-size*.98+12,w,size*1.24),18,18),fill(INK,.9*k)); c.drawRRect(r,fill(bg,k)); c.drawRRect(r,line(INK,9,k))
    text(c,s,0,0,'big',size,color,k,0 if bg else 12,INK); c.restore()
def lewis(c,x,y):
    c.drawLine(x-40,y,x+190,y,line(INK,34)); c.drawLine(x-30,y,x+180,y,line('#6b7280',18)); c.drawCircle(x+40,y-24,34,fill('#4b5563')); c.drawCircle(x+40,y-24,34,line(INK,8)); c.drawLine(x+120,y,x+90,y+95,line(INK,10)); c.drawLine(x+120,y,x+160,y+95,line(INK,10))
def flash(c,x,y,s,k):
    c.save(); c.translate(x,y); c.rotate(k*37); p=path([((s if j%2==0 else s*.42)*math.cos(j*math.pi/7),(s if j%2==0 else s*.42)*math.sin(j*math.pi/7)) for j in range(14)],True); c.drawPath(p,fill('#ffd21f')); c.drawPath(p,line(INK,7)); c.drawCircle(0,0,s*.36,fill('#ffffff')); c.restore()

# ---- food story props
def toque(c,s=1,co='#d6303a'):
    c.save(); c.scale(s,s); p=path([(-84,14),(-78,-46),(-34,-84),(34,-84),(78,-46),(84,14)],True,True); c.drawPath(p,fill(co)); c.drawPath(p,line(INK,8)); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-88,-14,176,38),18,18); c.drawRRect(r,fill('#fff6e6')); c.drawRRect(r,line(INK,8)); c.drawCircle(0,-88,24,fill('#fff6e6')); c.drawCircle(0,-88,24,line(INK,8)); c.restore()
def beanie(c,s=1,co='#2a2433'): toque(c,s,co)
def chefhat(c,s=1,co='#ffffff'):
    c.save(); c.scale(s,s)
    for x,y,r in((-44,-66,40),(44,-66,40),(0,-86,48)): c.drawCircle(x,y,r,fill('#ffffff')); c.drawCircle(x,y,r,line(INK,8))
    c.drawRect(skia.Rect.MakeXYWH(-56,-66,112,72),fill('#ffffff')); c.drawPath(path([(-62,-46),(-58,12),(58,12),(62,-46)],sm=False),line(INK,8)); c.restore()
def tophat(c,s=1,co='#2a2433'):
    c.save(); c.scale(s,s); r=skia.Rect.MakeXYWH(-58,-118,116,122); c.drawRect(r,fill(co)); c.drawRect(r,line(INK,8)); c.drawRect(skia.Rect.MakeXYWH(-56,-30,112,22),fill('#c9a227')); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-98,-8,196,24),10,10); c.drawRRect(r,fill(co)); c.drawRRect(r,line(INK,8)); c.restore()
def barrel(c,x,y,s=1.,leaf=True,co='#6fb7e6',level=None,juice='#c8761a',rot=0):
    """x,y = bottom centre. level 0..1 shows the inside"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); B=path([(-70,0),(-80,-60),(-80,-140),(-70,-200),(70,-200),(80,-140),(80,-60),(70,0)],True); c.drawPath(B,skia.Paint(Shader=grad(0,0,[mix(co,'#ffffff',.35),co,mix(co,'#10203a',.35)],[0,.45,1],-80,80),AntiAlias=True))
    if level is not None:
        r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-52,-182,104,164),14,14); c.drawRRect(r,fill('#0f1a2a')); c.save(); c.clipRRect(r,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeXYWH(-60,-18-164*level,120,200),fill(juice)); c.drawRect(skia.Rect.MakeXYWH(-60,-18-164*level,120,9),fill('#ffffff',.45)); c.restore(); c.drawRRect(r,line(INK,7))
    for yy in(-66,-134):
        c.drawLine(-82,yy,82,yy,line(INK,6,.55))
    c.drawPath(B,line(INK,9))
    if leaf and level is None:
        c.save(); c.translate(0,-100); q=[(0,-34),(8,-18),(20,-24),(17,-4),(32,-8),(28,4),(34,10),(14,22),(4,20),(4,34),(-4,34),(-4,20),(-14,22),(-34,10),(-28,4),(-32,-8),(-17,-4),(-20,-24),(-8,-18)]; c.drawPath(path(q,True),fill('#e2392f')); c.restore()
    c.restore()
def cheese(c,x,y,s=1.,age=.3,face=None,t=0,edge=True):
    """a wheel seen from the side, x,y = bottom centre. age darkens the rind"""
    co=mix('#ffe08a','#c98a2e',age); c.save(); c.translate(x,y); c.scale(s,s); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-120,-110,240,110),26,26); c.drawRRect(r,skia.Paint(Shader=grad(-110,0,[mix(co,'#ffffff',.25),mix(co,'#7a4a12',.25)]),AntiAlias=True))
    if edge:
        for k in range(9): c.drawLine(-100+k*25,-30,-94+k*25,-18,line('#8a5a1c',4,.5))
    c.drawRRect(r,line(INK,9))
    if edge: o=skia.Rect.MakeXYWH(-119,-142,238,66); c.drawOval(o,fill(mix(co,'#ffffff',.45))); c.drawOval(o,line(INK,9)); c.translate(0,14); c.scale(.92,.92)
    if face is not None:
        for e in(-1,1): c.drawCircle(e*34,-66,15,fill('#ffffff')); c.drawCircle(e*34,-66,15,line(INK,5)); c.drawCircle(e*34+3,-64,7,fill(INK))
        mouth(c,0,-36,44,np.array(MS[face]),.9,5,INK)
    c.restore()
def shelfwall(c,t,cam=0,rows=11,cols=9,age=.4,w=230,h=128,y0=60):
    """endless cheese shelves"""
    c.drawRect(skia.Rect.MakeLTRB(-300,-300,W+300,H+300),fill('#3a2417'))
    for r in range(rows):
        y=y0+r*h
        for k in range(-2,cols): x=(k*w-(cam*(1+.0*r))%w)+(w/2); cheese(c,x,y+h-18,.80,age=age+.25*math.sin(k*3.1+r*1.7),edge=False)
        c.drawRect(skia.Rect.MakeXYWH(-300,y+h-20,W+600,16),fill('#8a5a34')); c.drawRect(skia.Rect.MakeXYWH(-300,y+h-20,W+600,16),line(INK,5))
def floor(c,y,a='#8d6a4c',b='#5a3d2a'): c.drawRect(skia.Rect.MakeLTRB(-300,y,W+300,H+300),skia.Paint(Shader=grad(y,H,[a,b]))); c.drawLine(-300,y,W+300,y,line(INK,9))
def cash(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-62,-32,124,64),8,8); c.drawRRect(r,fill('#8fd19a')); c.drawRRect(r,line(INK,7)); c.drawCircle(0,0,20,fill('#d9f5dd')); text(c,'\u20ac',0,14,'bold',38,'#2c6b3a'); c.restore()
def cam(c,z,x=540,y=960,r=0): c.translate(540,960); c.scale(z,z); c.rotate(r); c.translate(-x,-y)
def shot_at(L,t):
    """index of the line on screen at t"""
    for i in range(len(L)):
        if t<(L[i+1][0]-.08 if i+1<len(L) else 1e9): return i
