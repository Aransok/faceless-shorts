"""Shapes, sets and props for quick scenes. A scene is a list of shot functions f(c,t,u,m), one per spoken line:
t = video time, u = time since the line started, m = the talking mouth. See scenes/carrot_lie.py for a short example."""
from stickman.cast import *
def circ(c,x,y,r,co,lw=9): c.drawCircle(x,y,r,fill(co)); lw and c.drawCircle(x,y,r,line(INK,lw))
def oval(c,x,y,rx,ry,co,lw=9): o=skia.Rect.MakeXYWH(x-rx,y-ry,2*rx,2*ry); c.drawOval(o,fill(co)); lw and c.drawOval(o,line(INK,lw))
def box(c,x,y,w,h,co,r=12,lw=10): q=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r); c.drawRRect(q,fill(co)); lw and c.drawRRect(q,line(INK,lw))
def poly(c,p,co,lw=10): q=path(p,True); c.drawPath(q,fill(co)); lw and c.drawPath(q,line(INK,lw))
def blob(c,p,co,lw=10): q=path(p,True,True); c.drawPath(q,fill(co)); lw and c.drawPath(q,line(INK,lw))
def curve(c,p,w,co=INK): c.drawPath(path(p,sm=True),line(co,w))
class at:
    """with at(c,x,y,scale,rotation): draw around 0,0"""
    def __init__(s,c,x=0,y=0,k=1.,r=0.,ky=None): s.c=c;s.a=(x,y,k,r,ky)
    def __enter__(s): x,y,k,r,ky=s.a; s.c.save(); s.c.translate(x,y); s.c.rotate(r); s.c.scale(k,k if ky is None else ky)
    def __exit__(s,*a): s.c.restore()
def full(c,cols): c.drawRect(skia.Rect.MakeLTRB(-400,-400,W+400,H+400),skia.Paint(Shader=grad(0,H,list(cols))))
def ground(c,y,cols): c.drawRect(skia.Rect.MakeLTRB(-400,y,W+400,H+400),skia.Paint(Shader=grad(y,H,list(cols)))); c.drawLine(-400,y,W+400,y,line(INK,9))
def pop(t,t0,d=.25): return back(prog(t,t0,t0+d))
# ---- sets
def burst(c,t,a='#f3b23c',b='#d9762a',x=540,y=1000):
    full(c,(a,b))
    for k in range(16): an=k*math.pi/8+t*.25; c.drawPath(path([(x,y),(x+1700*math.cos(an),y+1700*math.sin(an)),(x+1700*math.cos(an+.2),y+1700*math.sin(an+.2))],True),fill('#ffffff',.13))
def room(c,t,wall=('#7a4b5e','#b97a72'),fl=('#8d6a4c','#5a3d2a'),y=1400,deco='panel'):
    full(c,wall)
    if deco=='panel':
        for k in range(-1,6): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(k*230-30,640,180,y-720),10,10),line('#ffffff',7,.13))
    if deco=='stripe':
        for k in range(-3,16): c.drawRect(skia.Rect.MakeXYWH(k*100,-400,50,y+400),fill('#ffffff',.06))
    if deco=='tile':
        for k in range(-3,16): c.drawLine(k*110,-400,k*110,y,line('#ffffff',4,.16))
        for k in range(18): c.drawLine(-400,k*110-200,W+400,k*110-200,line('#ffffff',4,.16)) if k*110-200<y else 0
    c.drawRect(skia.Rect.MakeXYWH(-400,y-54,W+800,54),fill('#ffffff',.14)); ground(c,y,fl)
def land(c,t,sky=('#5cb8e8','#bfe6ef','#fff3d0'),gr=('#7cb85a','#3f7d3c'),y=1180,sun=(800,600,100),clouds=3,cx=0):
    c.drawRect(skia.Rect.MakeLTRB(-400,-400,W+400,y+5),skia.Paint(Shader=grad(0,y,list(sky)))); 
    if sun: c.drawCircle(*sun[:2],sun[2]*2,skia.Paint(Shader=rad(sun[0],sun[1],sun[2]*2,[col('#fff6cf',.7),col('#fff6cf',0)]))); c.drawCircle(*sun,fill('#fff8df'))
    for k in range(clouds):
        x=(k*430+t*14-cx*.05)%(W+400)-200; yy=600+k*97%260
        for dx,r in((-60,38),(0,56),(62,40)): c.drawCircle(x+dx,yy,r,fill('#ffffff',.85))
    ground(c,y,gr)
def street(c,t,night=False,y=1330,cx=0,cols=('#d98f5c','#c9715a','#e0b46a','#8fae8a')):
    c.drawRect(skia.Rect.MakeLTRB(-400,-400,W+400,y),skia.Paint(Shader=grad(0,y,['#101a3c','#2c3f73','#54699b'] if night else ['#7cc4e8','#cfe9ee','#fff0cf'])))
    if night: circ(c,850,560,80,'#fff8df',0)
    for k in range(-2,7):
        x=k*250-(cx%250); i=(k+int(cx//250))%4; h=[620,760,560,690][i]; co=mix(cols[i],'#1a2450',.55 if night else 0)
        box(c,x,y-h,246,h+20,co,4); poly(c,[(x-14,y-h+6),(x+123,y-h-110),(x+260,y-h+6)],mix('#8a3f35','#1a2450',.5 if night else 0))
        for r in range(2):
            for q in range(2): box(c,x+38+q*104,y-h+90+r*190,68,104,'#ffd873' if night and (k*3+r+q+i)%3 else '#5f88a8' if not night else '#22305c',6,8)
        box(c,x+82,y-160,84,180,mix('#5a3a2a','#1a2450',.4 if night else 0),6,8)
    ground(c,y,('#4a4f66','#2e3247') if night else ('#b9a78c','#8b7a62'))
    for k in range(40): oval(c,(k*173-cx)%1500-200,y+40+(k*67)%560,34,11,'#000000',0) if 0 else c.drawOval(skia.Rect.MakeXYWH((k*173-cx)%1500-200,y+30+(k*67)%560,58,18),fill('#000000',.10))
def space(c,t,sp=0):
    full(c,('#05061a','#141238','#2a1c4e'))
    for k in range(110): x=(k*197.3)%W; yy=(k*331.7+t*sp*(1+k%3))%H; c.drawCircle(x,yy,1.5+k%4,fill('#ffffff',.45+.4*math.sin(t*2+k)))
def cinema(c,t,screen='#fff6da',seats=True):
    full(c,('#3a0f1c','#5e1626')); 
    for k in range(-1,9): c.drawRect(skia.Rect.MakeXYWH(k*150,-400,70,2700),fill('#000000',.10))
    box(c,150,560,780,470,screen,6,16); c.drawRect(skia.Rect.MakeXYWH(158,568,764,454),fill('#000000',.04+.05*(int(t*11)%2)))
    for q in(-1,1): blob(c,[(540+q*400,500),(540+q*560,480),(540+q*580,1200),(540+q*440,1200),(540+q*470,800)],'#b3202e')
    if seats:
        for r in range(3):
            for k in range(-1,8): box(c,k*170-(85 if r%2 else 0),1240+r*150,150,190,mix('#c22a38','#5e1626',.35-.15*r),34)
# ---- hats
def crown(c,s=1,co=None):
    with at(c,0,0,s): poly(c,[(-78,8),(-92,-88),(-42,-44),(0,-112),(42,-44),(92,-88),(78,8)],'#ffd23c',9); [circ(c,x,yy,11,'#e2392f',5) for x,yy in((-92,-92),(0,-116),(92,-92))]
def helmet(c,s=1,co=None):
    with at(c,0,0,s): blob(c,[(-104,16),(-96,-60),(-40,-104),(40,-104),(96,-60),(104,16),(0,2)],'#7c8450',9); c.drawLine(-114,12,114,12,line(INK,16))
def pilot(c,s=1,co=None):
    with at(c,0,0,s): blob(c,[(-96,44),(-94,-50),(-40,-96),(40,-96),(94,-50),(96,44),(60,0),(-60,0)],'#8a5a34',9); box(c,-74,-44,64,44,'#a8ecff',16,8); box(c,10,-44,64,44,'#a8ecff',16,8)
def bubble(c,s=1,co=None):
    with at(c,0,0,s): c.drawCircle(0,62,128,fill('#bfe6ff',.20)); c.drawCircle(0,62,128,line(INK,10)); curve(c,[(-84,10),(-60,-34),(-20,-52)],12,'#ffffff')
def wig(c,s=1,co=None):
    with at(c,0,0,s):
        for x,yy,r in((-84,62,30),(84,62,30),(-90,16,32),(90,16,32),(-66,-34,40),(66,-34,40),(0,-58,50)): circ(c,x,yy,r,'#f2f0f5',8)
def cap(c,s=1,co='#3a6fb0'):
    with at(c,0,0,s): blob(c,[(-88,6),(-80,-56),(-30,-88),(30,-88),(80,-56),(88,6)],co,9); blob(c,[(20,-4),(130,-8),(150,14),(20,18)],co,9)
def bare(c,s=1,co=None): pass
def hard(c,s=1,co=None):
    with at(c,0,0,s): blob(c,[(-92,6),(-80,-60),(0,-92),(80,-60),(92,6)],'#ffc21a',9); c.drawLine(-110,4,114,4,line(INK,14))
def _on_hat(extra):
    def f(c,s=1,co=None): hat(c,s,'#8a6a3c'); extra(c,s)
    return f
def _mini_crown(c,s):
    with at(c,6,-84*s,s*.62,8): crown(c)
def _goggles(c,s): c.drawLine(-64*s,-46*s,64*s,-46*s,line('#3d2a16',12)); [box(c,x*s,-72*s,52*s,40*s,'#a8ecff',14*s,7) for x in(-56,4)]
def _tin(c,s):
    with at(c,4,-70*s,s*.78,4): helmet(c)
HOST_EXTRA.update(crown=_on_hat(_mini_crown),pilot=_on_hat(_goggles),bubble=_on_hat(bubble),helmet=_on_hat(_tin))
# ---- props, x,y = bottom centre unless noted
def pineapple(c,x,y,s=1.,rot=0,rotten=0,face=None):
    with at(c,x,y,s,rot):
        for k in range(-3,4): poly(c,[(k*12-14,-196),(k*34,-318+abs(k)*24),(k*12+14,-196)],mix('#3f9a3c','#6b5a2a',rotten),7)
        co=mix('#f0a81e','#6b4a2a',rotten); oval(c,0,-108,82,108,co); c.save(); q=skia.Path(); q.addOval(skia.Rect.MakeXYWH(-82,-216,164,216)); c.clipPath(q,skia.ClipOp.kIntersect,True)
        for k in range(-6,8): c.drawLine(k*36-110,0,k*36+110,-216,line(mix('#a8640f','#3a2a1a',rotten),5)); c.drawLine(k*36+110,0,k*36-110,-216,line(mix('#a8640f','#3a2a1a',rotten),5))
        c.restore(); oval(c,0,-108,82,108,co,0) if 0 else c.drawOval(skia.Rect.MakeXYWH(-82,-216,164,216),line(INK,9))
        if face: eyes(c,0,-126,1); mouth(c,0,-82,50,np.array(MS[face]),.7,6,INK)
def eyes(c,x,y,s=1,dx=0,dy=0):
    for e in(-1,1): circ(c,x+e*28*s,y,17*s,'#ffffff',6*s); c.drawCircle(x+e*28*s+dx*7*s,y+dy*7*s,8*s,fill(INK))
def cup(c,x,y,s=1.,t=0,co='#ffffff',steam=True):
    with at(c,x,y,s):
        c.drawArc(skia.Rect.MakeXYWH(42,-104,70,66),-90,180,False,line(INK,24)); c.drawArc(skia.Rect.MakeXYWH(42,-104,70,66),-90,180,False,line(co,8)); blob(c,[(-80,-124),(80,-124),(74,-20),(40,0),(-40,0),(-74,-20)],co); oval(c,0,-122,78,20,'#5a3018')
        if steam:
            for k in range(3): curve(c,[(k*36-36+14*math.sin(t*3+k+j*.9),-160-j*34) for j in range(5)],9,'#ffffff')
def carrot(c,x,y,s=1.,rot=0,face=None,hatf=None):
    """y = tip at the bottom"""
    with at(c,x,y,s,rot):
        for k in(-1,0,1): blob(c,[(0,-236),(k*40-18,-330),(k*52,-360),(k*40+18,-320)],'#4aa53a',7)
        blob(c,[(0,0),(-34,-90),(-72,-200),(-40,-248),(40,-248),(72,-200),(34,-90)],'#f5831f'); [c.drawLine(a,b,a+d,b+4,line('#b8540f',6)) for a,b,d in((-54,-150,34),(18,-110,24),(-30,-70,26),(24,-190,34))]
        if face is not None: eyes(c,0,-182,1); mouth(c,0,-138,46,np.array(MS[face]) if isinstance(face,str) else face,.7,6,INK)
        if hatf: c.translate(0,-250); hatf(c,.62)
def bucket(c,x,y,s=1.,t=0,full_=1.):
    with at(c,x,y,s):
        for k in range(17): circ(c,-74+(k*37)%150,-178-(k*23)%44-14*(k%3),24,['#fff3c4','#ffe48f','#fffbe8'][k%3],5) if full_ else 0
        poly(c,[(-100,-176),(100,-176),(72,0),(-72,0)],'#ffffff'); [poly(c,[(-100+k*40,-176),(-80+k*40,-176),(-58+k*29,0),(-72+k*29,0)],'#e2392f',0) for k in range(5)]; c.drawPath(path([(-100,-176),(100,-176),(72,0),(-72,0)],True),line(INK,10))
def kernels(c,x,y,t,n=16,sp=260,seed=0):
    for k in range(n): u=(t*1.1+k/n)%1; an=-math.pi/2+((k*.618+seed)%1-.5)*1.7; circ(c,x+math.cos(an)*sp*u*1.6,y+math.sin(an)*sp*2.2*u+900*u*u,20,['#fff3c4','#ffe48f'][k%2],5)
def plane(c,x,y,s=1.,t=0,rot=0,co='#6f7f55',flip=1,pil=None):
    with at(c,x,y,s,rot):
        c.scale(flip,1); poly(c,[(-250,-20),(-310,-130),(-240,-130),(-170,-30)],co); blob(c,[(-290,-20),(-150,-66),(80,-78),(220,-50),(250,0),(200,46),(60,60),(-140,40)],co); blob(c,[(-40,-70),(-10,-126),(70,-130),(120,-70)],'#bfe6f2',9); pil and pil(); blob(c,[(-70,10),(90,10),(50,78),(-120,86)],mix(co,'#ffffff',.2)); circ(c,-150,-14,28,'#2a55b8',7); circ(c,-150,-14,11,'#e2392f',0); oval(c,262,0,10,120*abs(math.sin(t*40))+14,'#d9dde6',5); circ(c,254,0,22,INK,0)
def radar(c,x,y,r,t,blip=True):
    circ(c,x,y,r,'#062b1a',14); [c.drawCircle(x,y,r*k/3,line('#3dff8f',4,.5)) for k in(1,2)]; an=t*3
    for k in range(18): c.drawLine(x,y,x+r*.95*math.cos(an-k*.05),y+r*.95*math.sin(an-k*.05),line('#3dff8f',7,.6*(1-k/18)))
    if blip: a=.5+.5*math.sin(t*7); c.drawCircle(x+r*.42,y-r*.38,16,fill('#b8ffd4',a)); c.drawCircle(x+r*.42,y-r*.38,30,line('#b8ffd4',4,a))
def pizza(c,x,y,s=1.,rot=0,top='#c23a2e',bite=0,face=None,ky=1.):
    with at(c,x,y,s,rot,ky*s):
        circ(c,0,0,130,'#d9974a'); circ(c,0,0,106,'#ffd766',5); [circ(c,62*math.cos(k*1.256)*(1 if k else 0),62*math.sin(k*1.256)*(1 if k else 0),22,top,5) for k in range(6)]
        if bite: [c.drawCircle(120*math.cos(q),120*math.sin(q),44,fill('#141238')) for q in(-.5,-.05,.35)]
        if face: eyes(c,0,-20,1); mouth(c,0,34,60,np.array(MS[face]),.8,6,INK)
def rocket(c,x,y,s=1.,t=0,rot=0,fire=True):
    with at(c,x,y,s,rot):
        if fire: k=1+.18*math.sin(t*50); blob(c,[(-46,0),(46,0),(30,110*k),(0,210*k),(-30,110*k)],'#ff8a1f',0); blob(c,[(-26,0),(26,0),(0,120*k)],'#fff0a8',0)
        for q in(-1,1): poly(c,[(q*60,-10),(q*130,30),(q*120,-90),(q*60,-150)],'#c23a3a')
        blob(c,[(-68,0),(-74,-260),(-40,-420),(0,-490),(40,-420),(74,-260),(68,0)],'#eef1f7'); circ(c,0,-300,38,'#a8ecff')
def boom(c,x,y,r,t,a='#ffd21f',b='#ff7a1f'):
    for k,(rr,co) in enumerate(((1.,b),(.72,a),(.4,'#ffffff'))): n=18; poly(c,[(x+rr*r*(1 if j%2 else .66)*math.cos(j*2*math.pi/n+k+int(t*12)),y+rr*r*(1 if j%2 else .66)*math.sin(j*2*math.pi/n+k+int(t*12))) for j in range(n)],co,10 if k<2 else 0)
def car(c,x,y,s=1.,co='#d6452e',t=0,flat=0.,rot=0):
    with at(c,x,y,s,rot):
        h=lerp(1,.38,flat)
        with at(c,0,-60,1,0,h): blob(c,[(-130,-70),(-96,-176),(90,-176),(150,-72)],co); poly(c,[(-84,-84),(-66,-150),(-6,-150),(-6,-84)],'#bfe6f2',8); poly(c,[(16,-84),(16,-150),(70,-150),(108,-84)],'#bfe6f2',8); blob(c,[(-230,10),(-236,-56),(-150,-86),(160,-86),(236,-50),(236,10)],co)
        for w in(-140,140): circ(c,w,-34,48,INK,0); circ(c,w,-34,20,'#c9ced8',0)
def dynamite(c,x,y,s=1.,t=0,n=5,lit=False):
    with at(c,x,y,s):
        for k in range(n): box(c,-n*21+k*42,-150,40,150,'#e2392f',8,8)
        c.drawRect(skia.Rect.MakeXYWH(-n*21-4,-96,n*42+8,28),fill('#f2e3c0')); curve(c,[(0,-150),(10,-200),(50,-210),(70,-250)],8)
        if lit: flash(c,70,-256,34,int(t*16))
def bear(c,x,y,s=1.,t=0,m=None,look=0,hatf=None,lh=(-120,-40),rh=(120,-40),co='#8a5a34',crate=None,smile=.8):
    """standing bear, x,y = ground"""
    with at(c,x,y,s):
        L2=mix(co,'#ffffff',.35); [blob(c,[(q*30,-60),(q*110,-70),(q*120,0),(q*30,0)],co) for q in(-1,1)]; blob(c,[(-120,-60),(-140,-220),(-90,-360),(90,-360),(140,-220),(120,-60),(0,-20)],co); c.drawOval(skia.Rect.MakeXYWH(-76,-290,152,220),fill(L2))
        for q,(hx,hy) in((-1,lh),(1,rh)): curve(c,[(q*100,-310),(q*100+hx*.5+q*20,-280+hy*.4),(q*70+hx,-290+hy)],72); curve(c,[(q*100,-310),(q*100+hx*.5+q*20,-280+hy*.4),(q*70+hx,-290+hy)],52,co)
        if crate: crate(c)
        [circ(c,q*88,-540,38,co) for q in(-1,1)]; [c.drawCircle(q*88,-540,18,fill(L2)) for q in(-1,1)]; oval(c,0,-450,124,112,co); oval(c,0,-410,58,44,L2,7); oval(c,0,-434,20,14,INK,0); eyes(c,0,-480,1.05,look,0); mouth(c,0,-396,50,np.array(MS['X']) if m is None else m,smile,6,INK)
        if hatf: c.translate(0,-545); hatf(c,.9)
def pigeon(c,x,y,s=1.,t=0,peck=0.,flip=1,hatf=None,look=0,co='#8f9bb0'):
    """x,y = feet"""
    with at(c,x,y,s):
        c.scale(flip,1); [c.drawLine(q,-50,q+4,0,line('#e8743a',11)) for q in(-16,22)]; poly(c,[(-90,-130),(-190,-90),(-180,-60),(-60,-70)],mix(co,'#2a3350',.4)); blob(c,[(-110,-100),(-60,-170),(40,-180),(90,-130),(70,-60),(0,-36),(-70,-50)],co); blob(c,[(-80,-110),(0,-140),(30,-100),(-30,-70)],mix(co,'#2a3350',.35),8)
        hx,hy=72+peck*66,-226+peck*70; curve(c,[(50,-130),(72,-170),(hx,hy)],78); curve(c,[(50,-130),(72,-170),(hx,hy)],60,'#5fa08f'); circ(c,hx,hy,46,co); poly(c,[(hx+36,hy-10),(hx+88,hy+8),(hx+36,hy+18)],'#f0a83a',7); circ(c,hx+8,hy-10,17,'#ff9d1e',6); c.drawCircle(hx+11+look*4,hy-10,7,fill(INK))
        if hatf: c.translate(hx-6,hy-34); hatf(c,.46)
def crate(c,x,y,s=1.,txt=''):
    with at(c,x,y,s): box(c,-100,-120,200,120,'#b98a4e',4); c.drawLine(-100,-60,100,-60,line(INK,6)); txt and text(c,txt,0,-18,'big',44,INK)
def sign(c,x,y,rows,s=1.,co='#fff6e6',post=True,size=62):
    with at(c,x,y,s):
        h=len(rows)*size*1.2+44; w=max(font('big',size).measureText(r) for r in rows)+70; post and box(c,-14,-40,28,240,'#8a5a34',2); box(c,-w/2,-h,w,h,co,12); [text(c,r,0,-h+size*1.02+18+i*size*1.2,'big',size,INK) for i,r in enumerate(rows)]
def ship(c,x,y,s=1.,t=0,flag='#e2392f',co='#8a5a34'):
    with at(c,x,y+8*math.sin(t*2+x),s,2.5*math.sin(t*1.6+x)):
        for q,h in((-70,250),(60,300)): c.drawLine(q,-60,q,-60-h,line(INK,14)); blob(c,[(q-6,-70-h*.9),(q+110,-60-h*.55),(q-6,-90)],'#fff6e6'); poly(c,[(q,-60-h),(q+64,-44-h),(q,-28-h)],flag,7)
        blob(c,[(-200,-90),(-150,-60),(150,-60),(220,-110),(170,20),(-140,20)],co)
def waves(c,t,y,cols=('#2f8fc0','#15507f'),amp=16):
    for k,(dy,co) in enumerate(((0,mix(cols[0],'#ffffff',.25)),(50,cols[0]),(150,mix(*cols,.5)),(330,cols[1]))): p=[(x,y+dy+amp*math.sin(x*.012+t*(1.6+k*.3)+k*2)) for x in range(-400,W+401,30)]; c.drawPath(path([(-400,H+400)]+p+[(W+400,H+400)],True),fill(co)); k==0 and c.drawPath(path(p),line('#ffffff',9,.9))
from contextlib import contextmanager
@contextmanager
def hidden(c,on=True,color='#1b1420'):
    """everything drawn inside becomes one dark silhouette, for a mystery"""
    if on: c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(col(color),skia.BlendMode.kSrcIn)))
    try: yield
    finally:
        if on: c.restore()
def play(X,shots,cap=None,name=None):
    """returns draw(): picks the shot, runs it inside a saved canvas, then puts the caption on top"""
    L=X.raw; cap=cap or {}
    def draw(c,t,i):
        i_=shot_at(L,t); s=X.shots[i_]; c.save(); shots[s](c,t,t-L[i_][0],X.m(t)); c.restore(); y=cap.get(s,1510); X.caption(c,t,y(t) if callable(y) else y)
    return draw
def me(c,x,y,s,t,m=None,**k): shadow(c,x,y+8,200*s); guy(c,x,y-(m[1]*7 if m is not None else 0),s,t,m,**k)
def wave_(t,v=8,a=12): return a*math.sin(t*v)
