"""Teaser for the long video about alarm clocks. Borrows its people and props."""
from stickman.kit import *
from stickman.long.wide import mary,sleeper,windowed,clock,nightcap,flatcap,grey
X=T('pea_lady'); w=X.word; A=[l[0] for l in X.lines]; PEA='#8fd14a'
WX,WY,WS=700,560,300
def win(c,lit=False): box(c,WX-50,WY-50,WS+400,H,'#6a4650',4); windowed(c,WX,WY,WS,WS,'#ffd873' if lit else '#22305c',14)
def peas(c,t,t0,n=6,gap=.42,a=(832,985),b=(850,720)):
    for k in range(n):
        q=prog(t,t0+k*gap,t0+k*gap+.22); x,y=b[0]+(k%3-1)*46,b[1]+(k%2)*50
        if 0<q<1: circ(c,lerp(a[0],x,q),lerp(a[1],y,q),17,PEA,7)
        if q>=1 and t<t0+k*gap+.42: flash(c,x,y,62,k)
def pealady(c,t,x=540,tube=-52,s=1.25,**k): k.setdefault('look',(.7,-.8)); mary(c,x,1690,s,t,tube,rh=(100,-60),**k)
def s0(c,t,u,m):
    p=w('pay')-.25; cam(c,1.02+.05*prog(t,0,3)); street(c,t,True); win(c); pealady(c,t,mood=-.6,smile=.7); peas(c,t,-.12); me(c,215,1700,1.25,t,m,look=(.8,-.3) if t<p else (.4,0),lh=(-70,50),rh=(80,-90) if t<p else (90,-40),mood=.9 if t<p else -.2,smile=-.2 if t<p else .5); tag(c,'PEA SHOOTER',290,140,-1,t,PEA) if t<p else tag(c,'YOU PAY HER',300,140,p,t,INK,'#FFE14D',rot=2)
def s1(c,t,u,m):
    a=w('costs')-1.15
    if t<a: full(c,('#0e1738','#2c3f73','#54699b')); street(c,t,True,1330,t*30); clock(c,700,830,230,4,0,bells=False); me(c,300,1700,1.5,t,m,look=(.7,-.6),rh=(120,-110),mood=.5); tag(c,'4:00 AM',300,190,A[1],t,'#FFE14D')
    else: room(c,t,('#8a5a7a','#c99ab0'),deco='stripe'); box(c,500,1340,500,60,'#7a4a2a',8); [box(c,q,1395,46,320,'#5a3a2a',6) for q in(530,920)]; clock(c,760,1180,150,7,0,ring=.4,t=t); sign(c,770,960,['££££££'],1.0,post=False,size=96); me(c,270,1700,1.45,t,m,look=(.8,-.4),lh=(-60,40),rh=(60,40),mood=1,smile=-.7); tag(c,'WAY TOO EXPENSIVE',300,108,a+.5,t,'#ffffff','#e2392f')
def s2(c,t,u,m):
    j=w('lose')-.2; h=w('So')-.1
    if t<h:
        room(c,t,('#f2b35a','#f7d79a'),deco='stripe'); 
        windowed(c,560,560,330,330,'#bfe6f2',14); circ(c,725,725,80,'#fff3b0',0)
        with at(c,480,1470,.95): sleeper(c,0,0,1,t,awake=t>j,mood=1,smile=-.9)
        me(c,200,1700,1.25,t,m,look=(.7,-.2),lh=(-60,-100),rh=(60,-110),mood=1,smile=-.6); tag(c,'OOPS',300,200,A[2],t,'#FFE14D') if t<j else tag(c,'FIRED',300,210,j,t,'#ffffff','#e2392f',rot=3)
    else: burst(c,t,'#7a5ac0','#3f2a7a',680,1200); mary(c,680,1700,1.75*pop(t,h,.3),t,None,look=(-.2,0),lh=(-90,-20),rh=(90,-110),smile=.9,mood=-.4); me(c,215,1740,1.2,t,m,look=(.9,-.2),rh=(110,-70),smile=.8); tag(c,'MARY SMITH',300,160,w('Mary')-.1,t,'#FFE14D')
def s3(c,t,u,m):
    l=w('loads')-.1; f=w('fires')-.12; z=1+.35*smooth(prog(t,l,f)); street(c,t,True,1330,220*max(0,min(1,(t-A[3])/.9)) ); win(c); z=z if t<f else 1
    c.save(); c.translate(560,1250); c.scale(z,z); c.translate(-560,-1250); wa=math.sin(t*14)*36 if t<l else 0
    mary(c,540,1690,1.25,t,-10-42*smooth(prog(t,l,l+.4)),look=(.7,-.8),rh=(100,-60),mood=-.8,smile=-.2,lf=(-38+wa,0),rf=(38-wa,0)); 
    if l<t<f: circ(c,577,1307-70+70*prog(t,l,l+.35),20,PEA,7)
    c.restore(); peas(c,t,f,8,.16,b=(850,700)); me(c,200,1720,1.15,t,m,look=(.8,-.4),mood=.6 if t<f else 1,smile=.2 if t<f else 1,lh=(-60,-20),rh=(70,-60)); tag(c,'LOADING...',300,150,l,t) if l<t<f else (t>=f and tag(c,'FIRE!',300,230,f,t,PEA))
def s4(c,t,u,m):
    b=w('sees')-.1; n=w('snooze')-.35; street(c,t,True); win(c,t>b)
    if t>b: c.save(); c.clipRect(skia.Rect.MakeXYWH(WX+7,WY+7,WS-14,WS-14)); me(c,WX+150,WY+470,.95,t,None,hatfn=nightcap,shirt='#ffffff',mood=-.9,smile=-1,look=(-.6,.7)); c.restore(); [c.drawLine(*q,line('#fff6e6',14)) for q in((WX,WY,WX+WS,WY),(WX,WY,WX,WY+WS),(WX+WS,WY,WX+WS,WY+WS),(WX,WY+WS,WX+WS,WY+WS))]
    mary(c,560,1690,1.3,t,None,look=(.7,-.8),lh=(-60,-20),rh=(50,-20),mood=-.8,smile=-.4); me(c,205,1700,1.2,t,m,look=(.7,-.4) if t<n else (0,0),mood=.4 if t<n else -.5,rh=(80,-60)); tag(c,'I CAN WAIT',290,150,A[4]+.4,t) if t<n else tag(c,'NO SNOOZE',290,170,n,t,'#ffffff','#e2392f',rot=2)
def s5(c,t,u,m):
    e=w('earlier')-.3; k=smooth(prog(t,e,e+.7)); burst(c,t,'#22305c','#0e1738',700,900); clock(c,700,860,230,4,0) if t<e else clock(c,700,860,230,3,60-60*k if k<1 else 0,ring=.5 if k>=1 else 0,t=t); mary(c,760,1720,1.25,t,None,look=(-.2,-.8),mood=1,smile=-.7,lh=(-70,-100),rh=(70,-100)); me(c,300,1720,1.4,t,m,look=(.6,-.3),rh=(110,-90),mood=.9,smile=-.1); tag(c,'WAIT...',290,190,A[5],t,'#ffffff') if t<e else tag(c,'3:00 AM??',300,180,e+.2,t,'#FFE14D')
def s6(c,t,u,m):
    burst(c,t,'#c2504a','#5e1626',540,1000); [text(c,'?',x,y+22*math.sin(t*4+x),'big',z*pop(t,A[6]+d),'#FFE14D',1,16,INK) for x,y,z,d in((210,900,240,.1),(540,900,240,.25),(870,900,240,.4))]
    mary(c,830,1690,1.15,t,None,look=(-.4,-.5),mood=.9,smile=-.4,lh=(-60,40)); me(c,560,1600,.95,t,None,seed=3,hatfn=flatcap,shirt='#6b6f7a',look=(.3,-.7),mood=.8,smile=-.4) if 0 else None
    me(c,540,1660,1.05,t,None,seed=3,hatfn=flatcap,shirt='#6b6f7a',look=(.2,-.7),mood=.8,smile=-.4); me(c,235,1720,1.4,t,m,look=(.5,-.4),lh=(-80,-80),rh=(80,-90),mood=.8); tag(c,'WHO WAKES THEM?',300,120,A[6]+.3,t,'#ffffff')
def s7(c,t,u,m):
    l=w('link')-.15; burst(c,t,'#2f8f5b','#134a30',540,1000); k=pop(t,A[7],.3)
    with at(c,540,700,k,-3+1.5*math.sin(t*2)):
        box(c,-370,-215,740,420,'#1a2450',26,16); c.save(); c.clipRect(skia.Rect.MakeXYWH(-360,-205,720,400)); street_(c,t); c.restore(); box(c,-370,-215,740,420,'#000000',26,0) if 0 else None; circ(c,0,0,78,'#e2392f',12); poly(c,[(-24,-40),(-24,40),(44,0)],'#ffffff',6)
        with hidden(c): clock(c,-235,70,82,4,0) if 0 else clock(c,240,70,92,4,0)
        text(c,'?',240,112,'big',130,'#FFE14D')
    me(c,300,1690,1.4,t,m,look=(.3,-.4) if t<l else (.2,.9),lh=(-90,60),rh=(110,-80) if t<l else (120,110),smile=1,mood=0); mary(c,800,1690,1.15,t,None,look=(-.4,-.3),smile=.9,lh=(-80,-60),rh=(60,40)); tag(c,'THE FULL STORY',290,130,A[7]+.1,t,'#ffffff') if t<l else tag(c,'TAP THE LINK',290,140,l,t,INK,'#FFE14D',rot=2)
    if t>l:
        with at(c,555,1640+26*math.sin(t*9),pop(t,l)): poly(c,[(-38,-60),(38,-60),(38,40),(92,40),(0,150),(-92,40),(-38,40)],'#FFE14D',12)
def street_(c,t):
    c.drawRect(skia.Rect.MakeXYWH(-370,-215,740,420),fill('#2c3f73')); [box(c,-380+k*150,-60-(k%2)*50,146,300,['#5a4a6a','#6a4650','#4a5a72','#6a5a5a','#4a4a6a'][k],4,8) for k in range(5)]
    with at(c,-215,195,.62): mary(c,0,0,1,t,-30,look=(.8,-.5),rh=(100,-60),mood=-.4)
draw=play(X,[s0,s1,s2,s3,s4,s5,s6,s7])
if __name__=='__main__': cli('pea_lady',draw,X.dur)
