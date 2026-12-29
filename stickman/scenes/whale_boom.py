from stickman.kit import *
X=T('whale_boom'); w=X.word; A=[l[0] for l in X.lines]
def beach(c,t,sky=('#7cc4e8','#cfe9ee','#fff0cf')): c.drawRect(skia.Rect.MakeLTRB(-400,-400,W+400,1100),skia.Paint(Shader=grad(0,1000,list(sky)))); circ(c,860,600,80,'#fff8df',0); waves(c,t,990,amp=12); c.drawRect(skia.Rect.MakeLTRB(-400,1160,W+400,H+400),skia.Paint(Shader=grad(1160,H,['#f3d9a0','#d9ae68']))); c.drawLine(-400,1160,W+400,1160,line('#ffffff',14,.8)); [c.drawOval(skia.Rect.MakeXYWH((k*191)%W,1200+(k*83)%640,40,12),fill('#b98a4e',.4)) for k in range(26)]
def whale(c,x,y,s=1.,t=0,st=True):
    with at(c,x,y,s):
        blob(c,[(-330,-40),(-420,-150),(-500,-170),(-440,-90),(-490,-10),(-330,0)],'#5d6b80'); blob(c,[(-380,-10),(-250,-130),(0,-240),(260,-250),(360,-170),(370,-40),(300,0),(-200,0)],'#6f7f96'); blob(c,[(60,-10),(360,-50),(330,0),(60,4)],'#c3cbdc',7); [c.drawLine(210+q,-128+q*0,240+q,-98,line(INK,9)) for q in(0,)]; c.drawLine(240,-128,210,-98,line(INK,9)); blob(c,[(20,-30),(90,-20),(40,50),(-20,30)],'#5d6b80')
        if st: [curve(c,[(-200+k*150+16*math.sin(t*3+k+j),-270-j*44) for j in range(5)],11,'#8fae4a') for k in range(4)]; [c.drawCircle(-150+((k*97+t*60)%440),-300+30*math.sin(t*5+k),7,fill(INK)) for k in range(6)]
def boss(c,x,y,s,t,m=None,**k): me(c,x,y,s,t,m,shirt='#e8743a',hatfn=hard,**k)
def gull(c,x,y,s,t,look=0):
    with at(c,x,y,s): q=30*math.sin(t*12+x); curve(c,[(-100,-q),(-46,-40),(0,0),(46,-40),(100,-q)],22); curve(c,[(-100,-q),(-46,-40),(0,0),(46,-40),(100,-q)],10,'#ffffff'); oval(c,0,4,36,24,'#ffffff',8); poly(c,[(32,0),(62,8),(32,14)],'#ffb02e',6); c.drawCircle(18,-4,5,fill(INK))
def s0(c,t,u,m):
    cam(c,1.02+.05*prog(t,0,3)); beach(c,t); whale(c,600,1420,1.05,t); dynamite(c,640,1560,1.1,t,5,True); boss(c,230,1740,1.4,t,m,look=(.8,-.2),rh=(120,-50+wave_(t)),mood=-.3,smile=.6); tag(c,'WHALE + DYNAMITE',280,112,-1,t,'#FFE14D'); tag(c,'WHAT COULD GO WRONG',420,82,-1,t,INK,'#fff6e6',rot=2)
def s1(c,t,u,m):
    g=w('smell')-.1; beach(c,t); whale(c,560,1460,1.18,t); me(c,230,1740,1.4,t,m,look=(.8,-.2),lh=(-90,50),rh=(30,-96) if t>g else (110,-40),mood=.9,smile=-.6); tag(c,'8 TONS',300,210,A[1],t,'#ffffff'); t>g and tag(c,'STINK LEVEL: MAX',440,96,g,t,'#ffffff','#6b8a2f',rot=2)
def s2(c,t,u,m):
    d=w('half')-.15; beach(c,t); whale(c,640,1380,.95,t); 
    if t>d: [dynamite(c,330+k*130,1560+30*(k%2)-lerp(700,0,pop(t,d+k*.07)),.85,t,5) for k in range(6)]
    boss(c,220,1740,1.35,t,m,look=(.7,-.1),lh=(-90,40),rh=(120,-70),mood=-.5 if t>d else .3,smile=.7 if t>d else -.2); tag(c,'WHO WANTS TO CUT IT?',300,96,A[2],t,'#ffffff') if t<d else (tag(c,'HALF A TON',290,170,d,t,'#e2392f'),tag(c,'OF DYNAMITE',430,104,d+.1,t,INK,'#fff6e6',rot=2))
def s3(c,t,u,m):
    e=w('seagulls')-.2; burst(c,t,'#3f8fd0','#205a96'); box(c,330,680,660,560,'#fff6e6',14); text(c,'THE PLAN',660,770,'big',80,INK); whale(c,520,930,.3,t,False); boom(c,760,880,70,t); [box(c,430+k*70,1010+20*(k%2),34,26,'#e88a9a',6,6) for k in range(6)] if t>w('Tiny')-.1 else 0; t>e and [gull(c,440+k*150,1160,.75,t) for k in range(4)]; boss(c,230,1720,1.45,t,m,look=(.8,-.6),rh=(130,-150),mood=-.2,smile=.7); tag(c,'GENIUS PLAN',300,150,A[3],t,'#FFE14D')
def s4(c,t,u,m):
    beach(c,t); whale(c,620,1300,.9,t); [dynamite(c,330+k*130,1460+20*(k%2),.7,t,5,True) for k in range(6)]; boss(c,240,1760,1.35,t,m,look=(.6,-.2),lh=(-60,-70),rh=(60,-70),mood=.6,smile=.3); n=3 if t<w('Two')-.05 else 2 if t<w('One')-.05 else 1; tag(c,'WHALE + DYNAMITE',600,96,-1,t,INK,'#fff6e6',rot=2); tag(c,str(n),470,380,[0,w('One')-.05,w('Two')-.05,-1][n],t,'#e2392f',rot=0)
def s5(c,t,u,m):
    f=w('flattened')-.15; b=1-prog(u,0,.9); cam(c,1,540+boil(t*4,1,34*b),960+boil(t*4,2,34*b)); beach(c,t,('#c98a6a','#e8b88a','#fff0cf'))
    if u<1.0: boom(c,600,1150,760*out(u/.35)*(1-.25*u),t)
    else: box(c,480,1030,240,140,'#6b5a4a',0,0) if 0 else blob(c,[(460,1190),(520,1090),(700,1080),(780,1190)],'#8a6a4c')
    for k in range(20): x=(k*173)%1000+40; y=(k*271+(t-A[5])*900)%1500+100 if u>.3 else -100; box(c,x,y,40+k%4*16,30+k%3*12,'#e88a9a',10,7)
    car(c,760,1660,1.05,'#3a6fb0',t,smooth(prog(t,f+.25,f+.4)))
    if t>f-.2: y=lerp(-200,1500,prog(t,f-.2,f+.28)); blob(c,[(620,y-60),(700,y-120),(860,y-110),(910,y-40),(860,y+20),(660,y+24)],'#e88a9a')
    boss(c,250,1760,1.35,t,m,look=(.8,-.7),lh=(-60,-150),rh=(60,-150),mood=1,smile=-.6); tag(c,'BOOM',340,300,A[5],t,'#FFE14D') if u<1 else tag(c,'RAINING WHALE' if t<f else 'BYE, CAR',300,150,A[5]+1 if t<f else f+.25,t,'#ffffff','#e2392f')
def s6(c,t,u,m):
    st=w('still')-.6; beach(c,t); whale(c,640,1400,1.0,t); [box(c,(k*173)%1000,1240+(k*97)%520,40,30,'#e88a9a',10,7) for k in range(12)]; boss(c,240,1750,1.45,t,m,look=(.7,-.1) if t>st else (0,0),lh=(-90,60),rh=(110,40),mood=.9,smile=-.5); tag(c,'NOBODY HURT',300,150,A[6],t,'#8dffb0') if t<st else tag(c,'STILL THERE',300,160,st,t,'#ffffff','#e2392f')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6])
if __name__=='__main__': cli('whale_boom',draw,X.dur)
