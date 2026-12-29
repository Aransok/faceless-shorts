from stickman.kit import *
X=T('lake_plug'); w=X.word; A=[l[0] for l in X.lines]
def rig(c,x,y,s=1.,rot=0):
    with at(c,x,y,s,rot): poly(c,[(-90,0),(-28,-420),(28,-420),(90,0)],'#d9dde6'); [c.drawLine(-84+k*13,-k*90,84-k*19,-90-k*80,line(INK,8)) for k in range(5)]; box(c,-170,-10,340,60,'#c23a3a',4); box(c,-150,-110,90,100,'#ffd23c',4)
def swirl(c,x,y,rx,ry,t,co='#0b2f4f'):
    for k in range(9): f=1-k/9; c.save(); c.translate(x,y+k*6); c.rotate(0); c.drawOval(skia.Rect.MakeXYWH(-rx*f,-ry*f,2*rx*f,2*ry*f),fill(mix('#4fa3cc',co,k/8))); an=t*200*(1+k*.2); c.scale(1,ry/rx); c.drawArc(skia.Rect.MakeXYWH(-rx*f,-rx*f,2*rx*f,2*rx*f),an%360,80,False,line('#ffffff',9,.7)); c.drawArc(skia.Rect.MakeXYWH(-rx*f,-rx*f,2*rx*f,2*rx*f),(an+180)%360,60,False,line('#ffffff',7,.5)); c.restore()
def host(c,x,y,s,t,m,**k): k.setdefault('hatfn',hard); me(c,x,y,s,t,m,shirt='#e8743a',**k)
def tree(c,x,y,s=1.,rot=0):
    with at(c,x,y,s,rot): box(c,-14,-90,28,90,'#7a4a2a',4,8); blob(c,[(0,-300),(-90,-190),(-70,-80),(70,-80),(90,-190)],'#3f8f3f')
def s0(c,t,u,m):
    cam(c,1.02+.05*prog(t,0,3)); land(c,t,y=900,gr=('#7cb85a','#4a8a3f')); oval(c,640,1330,430,210,'#4fa3cc'); swirl(c,640,1330,400,185,t); a=t*2.4
    for k in range(3): r=300-60*k; an=a+k*2.1; tree(c,640+r*math.cos(an),1330+r*.45*math.sin(an),.42,40*math.sin(an))
    host(c,220,1730,1.4,t,m,look=(.9,-.3),rh=(130,-70+wave_(t)),lh=(-90,-60),mood=.9,smile=-.3); tag(c,'WHERE DID',270,120,-1,t,'#ffffff'); tag(c,'THE LAKE GO?',420,150,-1,t,'#FFE14D')
def s1(c,t,u,m):
    d=w('three')-.1; land(c,t,y=1000,gr=('#7cb85a','#4a8a3f')); waves(c,t,1130,amp=9); rig(c,700,1190,1.15,1.5*math.sin(t*20)); host(c,270,1200,1.1,t,m,look=(.5,.2),lh=(-90,40),rh=(100,-50),smile=.4) if t<d else guy(c,270,1330,1.35,t,m,look=(0,.7),lh=(-130,-30),rh=(130,-30),shirt='#e8743a',hatfn=hard,smile=.5)
    if t>d: waves(c,t,1290,amp=9); c.drawLine(90,1290,90,1700,line('#ffffff',9)); c.drawLine(60,1290,120,1290,line('#ffffff',9)); c.drawLine(60,1700,120,1700,line('#ffffff',9)); tag(c,'3 METERS',440,110,d,t,INK,'#fff6e6',rot=2)
    tag(c,'LOUISIANA, 1980',290,120,A[1],t,'#FFE14D')
def under(c,t,hit=0):
    c.drawRect(skia.Rect.MakeLTRB(-400,-400,W+400,560),fill('#a8dcee')); waves(c,t,520,amp=7); c.drawRect(skia.Rect.MakeLTRB(-400,690,W+400,H+400),skia.Paint(Shader=grad(690,H,['#8a5a34','#4a2f22']))); 
    for k in range(30): oval(c,(k*211)%W,760+(k*97)%340,16,9,'#6b4428',0)
    box(c,-60,1130,1200,620,'#e9edf5',50,14); [box(c,x,1130,110,620,'#c3cbdc',4,9) for x in(120,840)]; c.drawRect(skia.Rect.MakeLTRB(-400,1700,W+400,H+400),fill('#aab4c8'))
def s2(c,t,u,m):
    p=w('people')-.1; under(c,t); rig(c,700,560,.6)
    c.drawLine(700,590,700,lerp(720,900,prog(u,0,4)),line(INK,22)); host(c,400,1690,1.2,t,m,look=(.4,-.8),lh=(-110,-60),rh=(110,-80),mood=.7,smile=-.1)
    if t>p: [me(c,610+k*130,1690,.72*pop(t,p+k*.08),t+k,None,hatfn=hard,shirt='#3a6fb0',look=(0,-.8),mood=1,smile=-.4,seed=k) for k in range(3)]
    tag(c,'SALT MINE',300,160,w('salt')-.1,t,'#ffffff'); t>p and tag(c,'WITH PEOPLE',440,100,p,t,'#ffffff','#e2392f',rot=2)
def s3(c,t,u,m):
    h=w('hits')-.05; pl=w('plug')-.35; cam(c,1,540+boil(t*3,1,8*(t>h)),960+boil(t*3,2,8*(t>h)))
    if t<pl:
        under(c,t); rig(c,700,560,.6); c.drawLine(700,590,700,lerp(900,1170,prog(t,A[3],h)),line(INK,26)); 
        if t>h: q=prog(t,h,h+.5); c.drawRect(skia.Rect.MakeXYWH(660,1120,80,600*q),fill('#4fa3cc')); c.drawRect(skia.Rect.MakeLTRB(-400,1700-160*prog(t,h+.3,pl+.4),W+400,H+400),fill('#4fa3cc')); boom(c,700,1140,90,t)
        host(c,330,1690,1.25,t,m,look=(.9,-.4),lh=(-120,-60),rh=(120,-60),mood=1,smile=-.4)
    else:
        burst(c,t,'#7cc4e8','#3f7fae'); oval(c,540,1560,430,190,'#eef4fa'); swirl(c,540,1550,320,125,t); y=lerp(1420,1000,out(prog(t,pl,pl+.35))); curve(c,[(540,y-60),(620,y-200),(500,y-330),(600,y-520)],14,'#8a94a3'); blob(c,[(470,y),(610,y),(590,y+70),(490,y+70)],'#3b3f4a'); guy(c,210,1720-m[1]*7,1.25,t,m,look=(.8,-.4),rh=(110,-70),shirt='#e8743a',hatfn=hard,mood=1,smile=-.3)
    tag(c,'OOPS' if t<pl else 'PLUG PULLED',300,200 if t<pl else 150,h if t<pl else pl,t,'#ffffff','#e2392f')
def s4(c,t,u,m):
    full(c,('#5b7f9a','#3a5a72')); swirl(c,540,1180,620,440,t); a=t*1.7
    for k in range(9):
        q=(t*.22+k/9)%1; r=lerp(560,60,q); an=a+k*2.4; x,y=540+r*math.cos(an),1180+r*.7*math.sin(an); s=lerp(.9,.15,q)
        if k%3==0: rig(c,x,y+60*s,s*.8,an*57)
        elif k%3==1:
            with at(c,x,y,s,30*math.sin(an)): box(c,-130,-40,260,70,'#c25a3a',6); box(c,60,-100,50,62,'#fff6e6',4)
        else: tree(c,x,y,s*.8,an*50)
    guy(c,540,1770-m[1]*7,1.2,t,m,look=(math.sin(t*4)*.7,-.8),lh=(-120,-80),rh=(120,-80),shirt='#e8743a',hatfn=hard,mood=1,smile=-.2); n=1+int(10*prog(t,w('eleven')-.1,w('eleven')+.6)); tag(c,'NOM NOM NOM',290,140,A[4],t,'#FFE14D'); t>w('eleven')-.1 and tag(c,f'{n} BARGES',430,100,w('eleven')-.1,t,INK,'#fff6e6',rot=2)
def s5(c,t,u,m):
    f=w('waterfall')-.2; land(c,t,y=760,gr=('#8fb86a','#5a8a4a'),clouds=2,sun=(880,560,70)); poly(c,[(430,820),(1500,820),(1500,2300),(430,2300)],'#8a6a4c'); c.drawRect(skia.Rect.MakeLTRB(430,824,1500,900),fill('#4fa3cc')); 
    for k in range(5): x=1100-(t*700+k*230)%760+0; c.drawLine(max(430,x),850+k*9,max(430,x)+90,850+k*9,line('#ffffff',7,.8))
    q=out(prog(t,A[5],A[5]+.6)); c.drawRect(skia.Rect.MakeXYWH(250,824,190,1100*q),fill('#6fc0e4')); [c.drawLine(268+k*30,840+((t*1500+k*170)%900)*q,268+k*30,940+((t*1500+k*170)%900)*q,line('#ffffff',9,.7)) for k in range(6)]; [circ(c,220+k*45,1860+20*math.sin(t*9+k),50,'#ffffff',0) for k in range(7)]
    me(c,740,1700,1.35,t,m,look=(-.9,-.7),lh=(-120,-80),rh=(90,50),shirt='#e8743a',hatfn=hard,mood=.8); c.drawLine(140,830,140,1800,line('#ffffff',11)); tag(c,'50 m WATERFALL',300,130,f,t,'#FFE14D') if t>f else tag(c,'CANAL IN REVERSE',300,116,A[5],t,'#ffffff')
def s6(c,t,u,m):
    b=w('nine')-.1; land(c,t,y=880,gr=('#7cb85a','#4a8a3f')); 
    if t>b:
        for k in range(9): 
            q=pop(t,b+k*.09,.35); x=120+(k%5)*210+(105 if k>4 else 0); y=1160+(k//5)*120+(1-q)*300+8*math.sin(t*4+k)
            with at(c,x,y,.62,5*math.sin(t*3+k)): box(c,-130,-60,260,80,'#c25a3a',6); box(c,60,-120,50,62,'#fff6e6',4)
    waves(c,t,1230,amp=12); host(c,540,1760,1.4,t,m,look=(0,-.5),lh=(-120,-80),rh=(120,-80),smile=.8,mood=.2); tag(c,'0 PEOPLE LOST',300,140,A[6],t,'#8dffb0'); t>b and tag(c,'9 BARGES: POP!',440,96,b,t,INK,'#fff6e6',rot=2)
draw=play(X,[s0,s1,s2,s3,s4,s5,s6])
if __name__=='__main__': cli('lake_plug',draw,X.dur)
