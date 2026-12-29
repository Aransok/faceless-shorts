from stickman.engine import *
from stickman.cast import guy,boil,INK
X=T('dive'); L=X.lines
KD=[(0,0),(L[0][0]+2.6,2),(L[1][0]-.1,40),(L[2][0]-.9,40),(L[2][0]+.1,332),(L[3][0]-1.0,332),(L[3][0]+.15,1000),(L[4][0]-1.1,1000),(L[4][0]+.1,3800),(L[5][0]-.9,3800),(L[5][0]+.4,8336),(L[6][0]-.6,8336),(L[6][0]+2.2,10898),(X.dur+1,10898)]
# world y (px) for each stop: evenly spaced so every stop gets its own set
WY={0:0,2:60,40:2600,332:5600,1000:9000,3800:12800,8336:17000,10898:20600}
def seg(t):
    for (a,p),(b,q) in zip(KD,KD[1:]):
        if t<b: return p,q,smooth((t-a)/(b-a)) if p!=q else 0
    return KD[-1][1],KD[-1][1],0
def depth(t): p,q,k=seg(t); return lerp(p,q,k)
def cy(t): p,q,k=seg(t); hold=0; return lerp(WY[p],WY[q],k)+22*math.sin(t*1.1)
PAL=[(0,'#38d0e8'),(700,'#18a9d8'),(2600,'#0b7fc0'),(5600,'#0a4a8c'),(7600,'#08255a'),(9000,'#050d2c'),(12800,'#030717'),(17000,'#02040d'),(21500,'#04040a')]
def pal(y):
    for (a,p),(b,q) in zip(PAL,PAL[1:]):
        if y<b: return mix(p,q,clamp((y-a)/(b-a)))
    return PAL[-1][1]
R=np.random.default_rng(11); SN=[(R.uniform(0,W),R.uniform(0,2300),R.uniform(1.2,4.5),R.uniform(.35,1.5),R.uniform(0,6)) for _ in range(170)]
BIO=[(R.uniform(0,W),R.uniform(7300,16500),R.uniform(0,6),['#38f5d0','#4aa8ff','#c06bff','#7dffb0'][k%4],R.uniform(3,9)) for k in range(260)]
blur=lambda s:skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,s)
def fish(c,x,y,s,co,ph,fl=1):
    c.save(); c.translate(x,y); c.scale(s*fl,s); w=math.sin(ph)*9
    c.drawPath(path([(-34,0),(-66,-24+w),(-58,w),(-66,24+w)],True),fill(co)); c.drawOval(skia.Rect.MakeXYWH(-42,-19,88,38),fill(co)); c.drawOval(skia.Rect.MakeXYWH(-30,2,66,14),fill('#ffffff',.35)); c.drawCircle(28,-4,5,fill('#0b1020')); c.restore()
def jelly(c,x,y,s,co,t):
    c.save(); c.translate(x,y+20*math.sin(t*1.3+x)); pu=1+.1*math.sin(t*3+x); c.scale(s,s)
    c.drawCircle(0,0,170,skia.Paint(Shader=rad(0,0,170,[col(co,.5),col(co,0)]),BlendMode=skia.BlendMode.kPlus))
    for k in range(7):
        pts=[((k-3)*20*pu+math.sin(t*2.2+k+j*.7)*(4+j*3),j*30) for j in range(8)]; c.drawPath(path(pts,sm=True),line(co,5 if k%2 else 9,.6))
    p=skia.Path(); p.moveTo(-82*pu,8); p.cubicTo(-88*pu,-104/pu,88*pu,-104/pu,82*pu,8); p.quadTo(41,-10,0,8); p.quadTo(-41,-10,-82*pu,8); p.close()
    c.drawPath(p,skia.Paint(Shader=grad(-90,10,[mix(co,'#ffffff',.65),co]),AntiAlias=True,Alphaf=.9)); c.drawPath(p,line('#ffffff',4,.7)); c.restore()
def angler(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(-s,s); lx,ly=175,-135+10*math.sin(t*3)
    B=path([(-150,0),(-95,-85),(20,-112),(120,-62),(150,-10),(128,70),(40,108),(-80,78)],True,True)
    c.drawPath(path([(-125,0),(-215,-60+14*math.sin(t*5)),(-190,0),(-215,60+14*math.sin(t*5))],True),fill('#1c2744')); c.drawPath(B,skia.Paint(Shader=rad(120,-90,280,['#8fa6e6','#34457c','#1a2446'],[0,.5,1]),AntiAlias=True)); c.drawPath(B,line('#8fa6e6',5))
    j=18+14*max(0,math.sin(t*2.2)); M=path([(148,-8),(70,4),(18,26),(66,58+j),(134,54+j)],True,True); c.drawPath(M,fill('#3a0d22'))
    for k in range(7): u=k/6; c.drawPath(path([(40+u*96,14-u*12),(50+u*96,12-u*12),(44+u*96,42-u*4)],True),fill('#f4f7ff')); c.drawPath(path([(46+u*82,56+j),(56+u*82,56+j),(52+u*82,28+j)],True),fill('#f4f7ff'))
    c.drawCircle(68,-42,23,fill('#d9ffe9')); c.drawCircle(74,-42,9,fill('#06131a'))
    c.drawPath(path([(20,-104),(60,-190),(140,-190),(lx,ly)],sm=True),line('#5b6fa8',7)); c.drawCircle(lx,ly,150,skia.Paint(Shader=rad(lx,ly,150,[col('#8dffd9',.85),col('#8dffd9',0)]),BlendMode=skia.BlendMode.kPlus)); c.drawCircle(lx,ly,17,fill('#eafff8')); c.restore()
def titanic(c,x,y,lit):
    c.save(); c.translate(x,y); c.rotate(-7); D=mix('#0a1220','#5d5a4c',lit); D2=mix('#070d18','#8a5a36',lit)
    hull=path([(-90,-330),(20,-318),(900,-300),(900,330),(120,330),(40,200),(-30,-40)],True); c.drawPath(hull,skia.Paint(Shader=grad(-330,330,[D,mix(D,'#05080f',.75)]),AntiAlias=True))
    c.save(); c.clipPath(hull,skia.ClipOp.kIntersect,True)
    for k in range(40): xx=-60+k*24; c.drawLine(xx,-320+R2[k]*60,xx+R2[k+40]*14,-320+R2[k]*60+60+R2[k+80]*330,line(D2,6+R2[k]*9,.55))
    for r in range(3):
        for k in range(16): c.drawCircle(130+k*52,-190+r*92,11,fill('#02040a')); c.drawCircle(130+k*52,-190+r*92,11,line(D2,4,.8))
    c.restore()
    for k in range(20): c.drawLine(-80+k*50,-330,-80+k*50,-385,line(D,6))
    c.drawPath(path([(-88,-385),(900,-372)]),line(D,7)); c.drawLine(180,-330,300,-760,line(D,17)); c.drawPath(path([(150,0-250),(142,-130),(170,-90),(200,-130)],sm=True),line(mix(D2,'#000000',.2),16))
    for k in range(26): xx=-85+k*38; c.drawPath(path([(xx,-330),(xx+math.sin(k)*8,-330+30+R2[k]*70)]),line('#b06a34',8,.2+.7*lit))
    c.restore()
R2=list(R.uniform(0,1,200))
def snail(c,x,y,s,t):
    c.save(); c.translate(x,y+12*math.sin(t*1.7)); c.scale(s,s); w=lambda k:math.sin(t*4-k*.8)*k*3.2
    up=[(130,-10),(92,-62),(20,-60),(-60,-34+w(2)),(-150,-16+w(4)),(-250,w(6))]; lo=[(-150,16+w(4)),(-60,36+w(2)),(20,62),(92,56),(130,20)]; B=path(up+lo,True,True)
    c.drawPath(B,line('#ffd9e6',46,.25,MaskFilter=blur(22))); c.drawPath(B,skia.Paint(Shader=grad(-60,60,['#fff3f6','#f3b7cb']),AntiAlias=True)); c.drawPath(B,line('#a85a78',6)); 
    f=path([(34,24),(-26,84+10*math.sin(t*5)),(-70,60+10*math.sin(t*5)),(-6,22)],True,True); c.drawPath(f,fill('#ffdbe6')); c.drawPath(f,line('#a85a78',5)); c.drawCircle(78,-18,12,fill('#1b1024')); c.drawCircle(74,-23,4,fill('#ffffff')); c.drawPath(path([(100,16),(112,26),(126,18)],sm=True),line('#8a3d5c',6)); c.drawOval(skia.Rect.MakeXYWH(52,6,30,16),fill('#ff8fb0',.6)); c.restore()
def bag(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); w=math.sin(t*1.6)*10
    B=path([(-95,0),(-120,-90+w*.3),(-86,-190),(-30,-176),(0,-190+w*.4),(34,-174),(88,-196),(118,-92-w*.3),(98,2),(0,10)],True,True)
    c.drawPath(B,line('#ffffff',50,.22,MaskFilter=blur(26)))
    for sx in(-1,1): c.drawPath(path([(sx*78,-176),(sx*74+w,-262),(sx*36+w,-268),(sx*28,-168)],sm=True),line('#eef4ff',15))
    c.drawPath(B,skia.Paint(Shader=grad(-200,10,[col('#ffffff',.97),col('#b9c8e4',.95)]),AntiAlias=True)); c.drawPath(B,line('#8294bd',5))
    for q in((-60,-150,-70,-20),(-10,-160,6,-30),(56,-160,72,-24)): c.drawLine(q[0],q[1],q[2],q[3],line('#8fa3cc',5,.6))
    text(c,'THANK YOU',0,-86,'bold',26,'#e0364c'); text(c,'have a nice day',0,-56,'bold',17,'#e0364c'); c.restore()
def diver(c,x,y,s,t,co,rope=False):
    if rope: c.drawLine(x+95,y-1500,x+95,y+300,line('#f4e4b0',7,.8))
    c.save(); c.translate(x,y+10*math.sin(t*2)); c.scale(s,s); c.rotate(8*math.sin(t*1.4)); k=math.sin(t*5)*16
    for q in(-1,1): c.drawLine(q*16,70,q*20+k*q,150,line('#12182a',22)); c.drawPath(path([(q*20+k*q-16,146),(q*20+k*q+16,146),(q*20+k*q*1.6+30,215),(q*20+k*q*1.6-26,215)],True),fill(co))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(22,-52,36,112),16,16),fill('#f2c230')); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-34,-46,68,126),30,30); c.drawRRect(r,fill('#1d2742')); c.drawRRect(r,line(co,5))
    c.drawLine(28,-22,88,-20 if rope else -78+k,line('#1d2742',22)); c.drawLine(-28,-20,-74,24,line('#1d2742',22)); c.drawCircle(0,-86,44,fill('#1d2742')); g=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-36,-108,72,42),16,16); c.drawRRect(g,fill('#a8ecff')); c.drawRRect(g,line(co,7)); c.drawCircle(-14,-88,5,fill('#0c1020')); c.drawCircle(14,-88,5,fill('#0c1020')); c.drawCircle(0,-54,13,fill('#8a93a8')); c.restore()
    for q in range(6): u=(t*.6+q/6)%1; c.drawCircle(x+math.sin(t*4+q)*16,y-130*s-u*330,(5+u*13)*s,line('#dff8ff',4,.8*(1-u)))
def sub(c,x,y,s,t,m,look,mood,lamp):
    if lamp>.02:
        c.save(); c.translate(x,y+185*s); p=path([(-60,0),(60,0),(620,1150),(-620,1150)],True); c.drawPath(p,skia.Paint(Shader=grad(0,1100,[col('#fff4c4',.50*lamp),col('#fff4c4',0)]),BlendMode=skia.BlendMode.kPlus,MaskFilter=blur(24))); c.restore()
    c.save(); c.translate(x,y); c.rotate(3*math.sin(t*1.3)); c.scale(s,s)
    for q in(-1,1): c.drawLine(q*150,150,q*180,222,line(INK,20)); c.drawLine(q*110,226,q*240,226,line(INK,24)); c.drawLine(q*112,226,q*238,226,line('#8d97a8',10))
    c.drawRect(skia.Rect.MakeXYWH(-64,-300,128,110),fill('#e89a12')); c.drawRect(skia.Rect.MakeXYWH(-64,-300,128,110),line(INK,12)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-84,-322,168,34),14,14),fill('#ffc637')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-84,-322,168,34),14,14),line(INK,11))
    for q in(-1,1): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(q*245-36,-62,72,124),24,24),fill('#d6452e')); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(q*245-36,-62,72,124),24,24),line(INK,11))
    c.drawCircle(0,0,226,skia.Paint(Shader=rad(-80,-110,420,['#ffe27a','#ffc021','#dd8609'],[0,.5,1]),AntiAlias=True)); c.drawCircle(0,0,226,line(INK,14))
    c.save(); w=skia.Path(); w.addCircle(0,4,160); c.clipPath(w,skia.ClipOp.kIntersect,True); c.drawPaint(skia.Paint(Shader=grad(-160,160,['#7a4a2a','#3d2036']))); 
    for q in range(5): c.drawCircle(-110+q*55,-128,8,fill(['#ff5a5a','#7dff9a','#ffd84a'][(q+int(t*3))%3]))
    guy(c,0,338-m[1]*5,1.08,t,m,look,lh=(-60,90),rh=(60,90),mood=mood,shirt='#e2564a',hatc='#d6452e',hats=0,smile=.3,seed=3); c.restore()
    c.drawCircle(0,4,160,line(INK,34)); c.drawCircle(0,4,160,line('#aeb8c8',18))
    for q in range(10): an=q*math.pi/5; c.drawCircle(160*math.cos(an),4+160*math.sin(an),6,fill(INK))
    c.save(); c.clipPath(w,skia.ClipOp.kIntersect,True); c.drawPath(path([(-150,-40),(-60,-150),(-20,-150),(-150,10)],True),fill('#ffffff',.22)); c.restore()
    c.drawCircle(0,190,26,fill('#fffbe0')); c.drawCircle(0,190,26,line(INK,10)); c.restore()
def draw(c,t,i):
    k=smooth(prog(t,X.word('plastic')-.3,X.dur)); c.save(); c.translate(540,960); c.scale(1+.16*k,1+.16*k); c.translate(-540-70*k,-960-60*k)
    d=depth(t); y0=cy(t)-960; m=X.m(t); sy=lambda wy,p=1:960+(wy-cy(t))*p
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=grad(0,H,[pal(y0+H*k/4) for k in range(5)])))
    surf=sy(-420)
    dark=clamp((cy(t)-5600)/3300)
    for k in range(7):  # sun rays
        a=.20*(1-clamp(cy(t)/6000))*(.7+.3*math.sin(t*.9+k*2)); x=90+k*160+40*math.sin(t*.3+k)
        if a>.004: c.drawPath(path([(x+190,max(surf,-60)),(x+270,max(surf,-60)),(x+20-120,H),(x-240-120,H)],True),fill('#e9fdff',a,BlendMode=skia.BlendMode.kPlus,MaskFilter=blur(18)))
    if surf>-80:
        wv=[(x,surf+16*math.sin(x*.011+t*2.2)+8*math.sin(x*.027-t*3)) for x in range(-20,W+41,20)]
        c.drawPath(path([(-20,-400)]+wv+[(W+40,-400)],True),skia.Paint(Shader=grad(surf-560,surf,['#ffb25e','#ffe0a3','#fff6df']))); c.drawCircle(820,surf-230,85,fill('#fffdf0')); 
        c.save(); c.translate(230,surf-6+8*math.sin(t*2)); c.rotate(3*math.sin(t*1.7)); c.drawPath(path([(-150,-50),(170,-50),(120,30),(-110,30)],True),fill('#d6452e')); c.drawPath(path([(-150,-50),(170,-50),(120,30),(-110,30)],True),line(INK,9)); c.drawRect(skia.Rect.MakeXYWH(-70,-125,130,75),fill('#fff6e6')); c.drawRect(skia.Rect.MakeXYWH(-70,-125,130,75),line(INK,9)); c.drawRect(skia.Rect.MakeXYWH(-46,-106,36,34),fill('#8fdcf0')); c.drawRect(skia.Rect.MakeXYWH(6,-106,36,34),fill('#8fdcf0')); c.restore()
        c.drawPath(path(wv),line('#ffffff',12,.9))
    for x,y,r,p,f in SN:  # marine snow with parallax
        yy=(y-cy(t)*p*.9)%2300-150; c.drawCircle(x+12*math.sin(t*.8+f),yy,r*p,fill('#dff3ff',.20+.35*p*.6))
    for k in range(9): # shallow fish
        yy=sy(1500+k*330,.8); 
        if -100<yy<H+100: fish(c,(k*290+t*(70+k*9)*(1 if k%2 else -1))%1400-150,yy,.7+.25*(k%3),['#ffb02e','#ff6f59','#ffe27a'][k%3],t*9+k,1 if k%2 else -1)
    for k in range(16):
        yy=sy(4300+(k*197)%900,.9); 
        if -60<yy<H+60: fish(c,(k*83+t*150)%1500-200,yy,.42,'#a8c6e8',t*12+k)
    for x,y,f,co,r in BIO:
        yy=sy(y); 
        if -30<yy<H+30: a=max(0,math.sin(t*2.4+f))**2; c.drawCircle(x+20*math.sin(t*.7+f),yy,r*3.4,skia.Paint(Shader=rad(x+20*math.sin(t*.7+f),yy,r*3.4,[col(co,a),col(co,0)]),BlendMode=skia.BlendMode.kPlus)); c.drawCircle(x+20*math.sin(t*.7+f),yy,r*.5,fill('#ffffff',a))
    if abs(cy(t)-2600)<2200: diver(c,200,sy(2790),1.25,t,'#ff6f59')
    if abs(cy(t)-5600)<2400: diver(c,190,sy(5760),1.25,t+1,'#38d0e8',True)
    if abs(cy(t)-9000)<2600:
        for q in((205,8480,.95,'#ff6bd0'),(880,9350,1.15,'#4aa8ff'),(170,9450,.7,'#7dffb0'),(860,8230,.65,'#c08bff')): jelly(c,q[0],sy(q[1]),q[2],q[3],t)
        angler(c,lerp(1350,790,smooth(prog(t,L[3][0]+2.0,L[3][0]+3.8))),sy(9420),1.2,t)
    lamp=dark; near=lambda w:clamp(1-abs(cy(t)-w)/900)
    if abs(cy(t)-12800)<2600: titanic(c,250,sy(13420),.25+.75*near(12800))
    if abs(cy(t)-17000)<2400: snail(c,lerp(-300,330,out(prog(t,L[5][0]+.2,L[5][0]+1.9))),sy(17400),1.25,t)
    fl=sy(20960)
    if fl<H+100:
        c.drawPath(path([(-20,H+20)]+[(x,fl+18*math.sin(x*.008)+9*math.sin(x*.03)) for x in range(-20,W+41,20)]+[(W+40,H+20)],True),skia.Paint(Shader=rad(540,fl+20,820,['#b59a72','#5a4a3c','#15121a'],[0,.45,1])))
        for k in range(24): c.drawOval(skia.Rect.MakeXYWH((k*191)%W,fl+50+(k*67)%330,26+k%5*9,9+k%3*4),fill('#2a2226',.55))
        bag(c,850,fl+70,1.2,t)
    snap=L[6][0]; lk=(0,.2)
    if L[1][0]<t<L[3][0]-1: lk=(-.9,.3)
    if L[3][0]+1.9<t<L[4][0]-.8: lk=(.8,.7)
    if L[4][0]-.6<t<L[5][0]-.8: lk=(.4,.9)
    if L[5][0]+.6<t<snap-.5: lk=(-.6,.9)
    bw=X.word('plastic')-.35
    if t>bw: lk=(.95,.7)
    fall=clamp(abs(cy(t+.05)-cy(t-.05))/400); mood=.2+.5*dark; mood=-.3 if t>bw+.6 else mood
    shake=boil(t*3,2,7*fall); sx,syy=lerp(540,470,smooth(prog(t,L[6][0],L[6][0]+2))),lerp(860,820,smooth(prog(t,0,3)))
    for q in range(12): u=(t*(.7+fall)+q/12)%1; c.drawCircle(sx+(-1 if q%2 else 1)*(190+20*math.sin(q*3+t*3)),syy-60-u*700*(1+fall),(4+u*12),line('#e8fbff',4,.75*(1-u)*(1-.6*dark)))
    sub(c,sx+shake,syy+boil(t*3,3,6*fall),1.12,t,m,lk,mood,lamp)
    c.restore()
    # vignette + depth read-out
    if dark>0: c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=rad(540,1000,1250,[col('#000000',0),col('#000000',.0),col('#000000',.75*dark)],[0,.5,1])))
    c.drawRect(skia.Rect.MakeWH(W,430),skia.Paint(Shader=grad(0,430,[col('#021020',lerp(.55,.8,dark)),col('#021020',0)])))
    s=f'{int(d+.5) if abs(d-8336)>60 else 8336:,}'; k=1+.05*math.sin(clamp(fall)*math.pi); w=font('big',210).measureText(s); wm=font('big',92).measureText(' m'); x=540-(w+wm)/2
    text(c,s,x,300,'big',210,'#ffffff',1,10,'#03131f','l'); text(c,' m',x+w,300,'big',92,'#FFE14D',1,8,'#03131f','l'); text(c,'BELOW THE SURFACE' if t>1.2 else 'HOW DEEP DOES IT GO?',540,364,'bold',38,'#bfe9ff',1,6,'#03131f')
    # ruler: true scale progress to the bottom
    x0=44; c.drawLine(x0,470,x0,1370,line('#ffffff',5,.35)); yy=470+900*d/10935; c.drawLine(x0,470,x0,yy,line('#FFE14D',9)); c.drawCircle(x0,yy,15,fill('#FFE14D')); c.drawCircle(x0,yy,15,line(INK,5))
    g,cb=X.word('Going')-.1,X.word('Coming')-.1
    for t0,a,b,y,co in((g,'DOWN','15 MIN',1190,'#7dff9a'),(cb,'UP','14 HOURS',1330,'#ff8a6a')):
        e=L[3][0]-1.0
        if t0<t<e+.3:
            k=back(prog(t,t0,t0+.25))*(1-prog(t,e,e+.3)); c.save(); c.translate(790,y); c.scale(k,k); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-205,-62,410,118),24,24); c.drawRRect(r,fill('#04182c',.85)); c.drawRRect(r,line(co,6)); text(c,a,-175,18,'bold',44,'#cfe6ff',align='l'); text(c,b,180,26,'big',74,co,align='r'); c.restore()
    X.caption(c,t,1500,100)
if __name__=='__main__': cli('dive',draw,X.dur)
