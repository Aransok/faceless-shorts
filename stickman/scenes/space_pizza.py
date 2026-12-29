from stickman.kit import *
X=T('space_pizza'); w=X.word; A=[l[0] for l in X.lines]
def earth(c,y=1560,r=1500): c.drawCircle(540,y+r,r+40,fill('#7cc4ff',.25)); circ(c,540,y+r,r,'#2f7fc8'); [blob(c,[(x,y+a),(x+130,y+a-20),(x+190,y+a+60),(x+60,y+a+110)],'#5aa84f',0) for x,a in((120,190),(520,90),(820,230),(330,330))]
def iss(c,x,y,s=1.,rot=0):
    with at(c,x,y,s,rot):
        [box(c,q*250-90,-150,180,300,'#2a55b8',4) for q in(-1,1)]; [[c.drawLine(q*250-90,-150+k*60,q*250+90,-150+k*60,line('#8fb8ff',5)) for k in range(1,5)] for q in(-1,1)]; c.drawLine(-170,0,170,0,line(INK,30)); c.drawLine(-170,0,170,0,line('#c3cbdc',14)); box(c,-100,-60,200,120,'#eef1f7',50); circ(c,0,0,32,'#a8ecff')
def cosmo(c,x,y,s,t,m=None,**k): guy(c,x,y-(m[1]*5 if m is not None else 0),s,t,m,shirt='#eef1f7',hatfn=k.pop('hf',bubble),**k)
def cabin(c,t): full(c,('#9aa6b8','#6b778a')); [box(c,60+k*330,620+r*330,290,290,'#c3cbdc',20) for k in range(3) for r in range(3)]; circ(c,540,760,110,'#0b0e2a',20); c.drawCircle(560,860,60,fill('#2f7fc8',.0))
def s0(c,t,u,m):
    burst(c,t,'#ff9a3c','#c2392f',720,1150); [cash(c,(k*211)%1080,(k*307+t*420)%2000-60,.9,k*31+t*60) for k in range(16)] if 'cash' in globals() else None
    pizza(c,730,1190+16*math.sin(t*3),1.7,t*30); me(c,270,1700,1.5,t,m,look=(.8,-.3),rh=(130,-90+wave_(t)),mood=.9,smile=-.1); tag(c,'$1,000,000',280,170,-1,t,'#8dffb0'); tag(c,'PIZZA. TO WHERE?',430,104,-1,t,INK,'#fff6e6',rot=2)
def s1(c,t,u,m):
    f=w('Four')-.1; cy_=lerp(0,900,smooth(prog(t,f,A[2]-.3))); c.save(); c.translate(0,cy_); c.drawRect(skia.Rect.MakeLTRB(-400,-1600,W+400,2400),skia.Paint(Shader=grad(-1200,1700,['#05061a','#1a1a4e','#5cb8e8','#bfe6ef']))); [c.drawCircle((k*197)%W,-900+(k*131)%900,2+k%3,fill('#ffffff',.8)) for k in range(60)]; iss(c,640,-180,1.1,5); ground(c,1500,('#7cb85a','#3f7d3c')); 
    with at(c,760,1600): box(c,-130,-60,220,50,'#c23a3a',20); poly(c,[(60,-60),(110,-170),(90,-60)],'#c23a3a'); [circ(c,q,0,42,INK,0) for q in(-90,90)]; box(c,-160,-150,120,90,'#fff6e6',6)
    c.restore(); me(c,300,1700+cy_*.0,1.45,t,m,look=(.2,-.9),lh=(-90,50),rh=(100,-110),shirt='#c23a3a',hatfn=cap,mood=.8); tag(c,'ADDRESS: SPACE',290,130,A[1]+.5,t,'#FFE14D'); t>f and tag(c,f'{int(400*prog(t,f,A[2]-.4))} km UP',430,110,f,t,INK,'#fff6e6',rot=2)
def s2(c,t,u,m):
    r=w('rocket')-.2; cam(c,1,540+boil(t*3,1,7*(t>r)),960+boil(t*3,2,7*(t>r))); land(c,t,y=1450,gr=('#a8a08a','#7a735e'),sun=None); y=lerp(1470,200,prog(t,r+.1,A[4]+.6)**2) if t>r else 1470; rocket(c,730,y,1.5,t,0,t>r); 
    with at(c,730,y-450,.42): pizza(c,0,0,1)
    if t>r: [circ(c,560+k*60,1500+20*math.sin(k*3+t*9),70+20*(k%3),'#ffffff',0) for k in range(7)]
    me(c,260,1720,1.4,t,m,look=(.8,-.5),rh=(110,-90),shirt='#c23a3a',hatfn=cap,smile=.8); tag(c,'2001',300,220,A[2],t,'#FFE14D')
def s3(c,t,u,m):
    p=w('Pepperoni')-.1; s=w('Salami')-.1; room(c,t,('#cfe3e8','#9fc0c9'),('#8fa3ad','#66797f'),deco='tile'); box(c,60,1420,960,90,'#e9edf5'); 
    pizza(c,320,1300,1.25,0,'#c23a2e' if t<p+.3 else '#5f8a3f',face='C' if t>p else 'X'); t>p+.3 and [circ(c,320+100*math.cos(k*1.1),1300+90*math.sin(k*1.1),20,'#8fbf5a',5) for k in range(6)]; pizza(c,780,1300,1.25,0,'#d97a6a',face='D' if t>s else 'X')
    me(c,545,1900,1.25,t,m,look=(-.8,-.6) if p<t<s else (.8,-.6) if t>s else (0,-.5),lh=(-110,-60),rh=(110,-60),shirt='#ffffff',hatfn=bare,mood=.4); tag(c,f'DAY {int(60*prog(t,A[3],p))}',290,180,A[3],t,'#ffffff'); t>p and tag(c,'PEPPERONI: MOLD' if t<s else 'SALAMI WINS',430,100,p if t<s else s,t,'#ffffff','#e2392f' if t<s else '#2f8f5b',rot=2)
def s4(c,t,u,m):
    cabin(c,t); pizza(c,770,1130+20*math.sin(t*2),1.3,t*14); 
    with at(c,560,860,1.1,130+8*math.sin(t*20)): box(c,-40,-120,80,120,'#ffffff',14); box(c,-44,-160,88,50,'#c3cbdc',14); text(c,'S',0,-34,'big',70,INK)
    [circ(c,600+(k*37)%190,960+((t*260+k*61)%170),6,'#ffffff',3) for k in range(12)]; cosmo(c,290,1560+24*math.sin(t*2),1.45,t,m,look=(.8,-.4),lh=(-110,-60),rh=(140,-150),lean=-8,mood=.3); tag(c,'EXTRA FLAVOR',300,150,w('extra')-.1,t,'#FFE14D')
def s5(c,t,u,m):
    b=w('bite')-.3; th=w('thumbs')-.2; cabin(c,t); fl=24*math.sin(t*2); cosmo(c,430,1600+fl,1.6,t,m,look=(.6,0) if t<th else (0,0),lh=(-110,-40),rh=(170,-110) if t<th else (120,-120),lean=6*math.sin(t*1.5),mood=.2,smile=1,hf=bare); pizza(c,810,1130+fl,1.15,20,bite=t>b); 
    if t>th: k=pop(t,th); [None]; box(c,618-16,1075+fl-70*k,32,72*k,'#fff6e6',14,8)
    tag(c,'10/10',300,230,th,t,'#8dffb0') if t>th else tag(c,'DELIVERED',300,170,A[5],t,'#FFE14D')
def s6(c,t,u,m):
    space(c,t,30); earth(c,1500); iss(c,540,820,1.35,4*math.sin(t)); me(c,300,1760,1.35,t,m,look=(.4,-.8),lh=(-90,50),rh=(120,30),shirt='#c23a3a',hatfn=cap,mood=.9,smile=-.4); tag(c,'TIP: $0',300,200,w('tip')-.2,t,'#ffffff','#e2392f')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6],{3:1670})
if __name__=='__main__': cli('space_pizza',draw,X.dur)
