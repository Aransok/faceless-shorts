from stickman.kit import *
X=T('first_microwave'); w=X.word; A=[l[0] for l in X.lines]
def oven(c,x,y,s=1.,t=0,glow=False,face=None):
    with at(c,x,y,s):
        box(c,-190,-720,380,720,'#b8c3cf',14,14); box(c,-150,-660,300,270,'#ffe48f' if glow else '#3b4250',10,12); [c.drawLine(-140,-640+k*36,140,-640+k*36,line(INK,5,.5)) for k in range(7)]; [circ(c,-100+k*100,-330,34,'#e9edf5') for k in range(3)]; [c.drawLine(-100+k*100,-330,-100+k*100+20*math.cos(t*2+k),-330-20*abs(math.sin(t*2+k)),line('#e2392f',8)) for k in range(3)]; [c.drawLine(-140,-220+k*44,140,-220+k*44,line(INK,9,.6)) for k in range(4)]
        if face is not None: eyes(c,0,-560,1.6); mouth(c,0,-470,90,np.array(MS[face]),.8,7,INK)
def percy(c,x,y,s,t,**k): me(c,x,y,s,t,None,shirt='#4a6a8a',hatfn=bare,**k); hx,hy=x+k.get('look',(0,0))[0]*13*s,y-355*s; [c.drawCircle(hx+q*32*s,hy-16*s,32*s,line(INK,8*s)) for q in(-1,1)]
def lab(c,t): room(c,t,('#4a5a4a','#8a9a7a'),('#7a6a55','#4a3f32'),deco='panel')
def machine(c,x,y,t):
    box(c,x-150,y-520,300,520,'#5a6b74',12,14); circ(c,x,y-380,90,'#062b1a'); radar(c,x,y-380,86,t,False); [curve(c,[(x-170-k*44,y-300-j*40-k*6) if 0 else (x-180-k*46-20*math.sin(j/4*math.pi),y-460+j*50) for j in range(5)],12,'#ffb02e') for k in range(3) if (t*6+k)%3<2]
def s0(c,t,u,m):
    k_=w('three')-.1; cam(c,1.02+.04*prog(t,0,4)); room(c,t,('#c98a5a','#e8c08a'),('#a85a4a','#7a3a30'),deco='tile'); oven(c,740,1700,1.15,t); me(c,280,1710,1.5,t,m,look=(.8,-.6),rh=(130,-80+wave_(t)),mood=.8,smile=.1); tag(c,'FIRST MICROWAVE',280,124,-1,t,'#FFE14D'); tag(c,'340 KILOS',420,120,k_,t,'#ffffff','#e2392f',rot=2)
def s1(c,t,u,m):
    me_=w('melted',-1)-.1; lab(c,t); machine(c,890,1690,t); percy(c,590,1690,1.35,t,look=(.4,0) if t<me_ else (0,1),lh=(-90,40),rh=(80,50),mood=.1 if t<me_ else 1,smile=.4 if t<me_ else -.7)
    if t>me_: q=prog(t,me_,me_+1); blob(c,[(555,1480),(625,1480),(620,1500+110*q),(600,1500+60*q),(585,1500+140*q),(562,1500+50*q)],'#5a3018',8)
    me(c,210,1750,1.3,t,m,look=(.8,-.2),rh=(110,-60),mood=.2); tag(c,'PERCY SPENCER',300,134,w('Percy')-.1,t,'#ffffff') if t<me_ else tag(c,'WARM POCKET',300,150,me_,t,'#FFE14D')
def s2(c,t,u,m):
    p=w('popcorn')-.2; lab(c,t); machine(c,900,1690,t); 
    if t<p-.5: percy(c,600,1690,1.4,t,look=(0,.8),lh=(-60,50),rh=(60,50),mood=.4,smile=.2); tag(c,'NORMAL PEOPLE: PANTS',300,104,A[2],t,'#ffffff')
    else: percy(c,600,1690,1.4,t,look=(.6,0),rh=(110,-60),mood=-.5,smile=1.2); bucket(c,770,1430,.8,t); tag(c,'PERCY: SNACKS',300,140,p-.5,t,'#FFE14D')
    me(c,220,1750,1.3,t,m,look=(.8,-.2),rh=(110,-50))
def s3(c,t,u,m):
    e=w('next',-1)-.1; burst(c,t,'#3f8f8a','#1f5a5e'); machine(c,860,1690,t) if t<e else None
    if t<e: kernels(c,640,1300,t,20,220); tag(c,'POP! POP!',300,190,A[3],t,'#FFE14D')
    else: k=pop(t,e); oval(c,760,1500,150*k,200*k,'#fff6e6',12); eyes(c,760,1440,2.2*max(.01,k),-.2,0); mouth(c,760,1570,90,np.array(MS['B']),-.8,9,INK); [c.drawLine(640+q*60,1240,630+q*70,1180,line(INK,8)) for q in(0,4)]; tag(c,'EGG: NERVOUS',300,150,e+.2,t,'#ffffff')
    me(c,260,1720,1.45,t,m,look=(.8,-.2),rh=(120,-60),smile=.8)
def s4(c,t,u,m):
    b=w('exploded')-.1; f=w('face')-.35; sh=max(0,1-(t-b)*1.5) if t>b else 0; cam(c,1,540+boil(t*4,1,24*sh),960+boil(t*4,2,24*sh)); lab(c,t); box(c,560,1330,150,130,'#8a94a3',8); 
    if t<b: oval(c,635,1300,46,60,'#fff6e6'); 
    elif t<b+.6: boom(c,640,1220,330*(1-.4*prog(t,b,b+.6)),t,'#ffd21f','#fff6e6')
    me(c,850,1690,1.35,t,None,shirt='#8a5a4a',hatfn=bare,look=(-.7,0),mood=.2 if t<b else 1,smile=.3 if t<b else -.9,lh=(-60,30),rh=(60,40))
    if t>b+.1: hx,hy=850,1210; blob(c,[(hx-90,hy-90),(hx,hy-130),(hx+80,hy-80),(hx+70,hy-20),(hx+40,hy-50),(hx+20,hy+60),(hx-20,hy-30),(hx-60,hy+30)],'#ffd23c',8); [circ(c,(k*193)%W,700+(k*131)%900,12+k%3*7,'#ffd23c',5) for k in range(14)]
    box(c,530,1450,230,250,'#7a4a2a',6); me(c,220,1740,1.35,t,m,look=(.8,-.1),lh=(-90,-60),rh=(100,-60),mood=1,smile=-.1); tag(c,'SCIENCE!',300,190,b,t,'#ffffff','#e2392f')
def s5(c,t,u,m):
    p=w('five')-.15; room(c,t,('#e8a0a8','#f7d0c0'),('#7ab0a8','#4a8078'),deco='tile'); oven(c,740,1700,1.2,t,True,face='D'); me(c,250,1720,1.4,t,m,look=(.8,-.5),rh=(120,-60),smile=.7 if t<p else -.5,mood=.1 if t<p else 1); tag(c,'FITS ANY KITCHEN',300,118,A[5]+.3,t,'#ffffff') if t<p else tag(c,'$5,000',300,220,p,t,'#8dffb0')
def s6(c,t,u,m):
    f=w('frozen')-.6; room(c,t,('#5a6ab8','#a8b4e8'),('#8d6a4c','#5a3d2a'),deco='stripe'); box(c,540,1470,460,40,'#a8703f',6); [box(c,q,1500,36,220,'#7a4a2a',4) for q in(570,930)]; box(c,590,1200,370,270,'#3b4250',16,14); box(c,620,1230,240,210,'#ffe48f',8,9); pizza(c,740,1360,.62,t*50 if t<f else 0,ky=.45); [box(c,884,1240+k*48,50,34,'#e9edf5',6,6) for k in range(4)]; t>f and [text(c,'*',690+k*44,1370,'big',90,'#7fe0ff',1,6,INK) for k in range(3)]
    me(c,260,1720,1.45,t,m,look=(.7,0),lh=(-90,40),rh=(24,-90) if t<f else (110,-40),mood=1,smile=-.6); t<f and circ(c,290,1260,0,'#f0607a',0); tag(c,'LAVA OUTSIDE',300,140,A[6]+.2,t,'#ff8a3d') if t<f else tag(c,'ICE INSIDE',300,170,f,t,'#7fe0ff')
def s7(c,t,u,m):
    burst(c,t,'#ff8fb0','#8a2f5e',720,1200)
    with at(c,730,1330,1.5,8+3*math.sin(t*4)):
        q=.5+.5*prog(t,0,2.5); blob(c,[(-130,-250),(130,-250),(136,120),(90,130+120*q),(50,130),(10,130+190*q),(-40,130),(-80,130+90*q),(-136,120)],'#6b3a1f',12); [box(c,-104+(k%2)*108,-222+(k//2)*112,92,94,'#8a4e2a',10,7) for k in range(6)]; eyes(c,0,-60,1.5); mouth(c,0,30,74,np.array(MS['C']),-.8,8,INK)
    me(c,260,1720,1.5,t,m,look=(.9,-.3),rh=(130,-90+wave_(t)),mood=.9,smile=.1); tag(c,'MELTED CANDY BAR',280,120,-1,t,'#FFE14D'); tag(c,'CHANGED YOUR KITCHEN',415,84,-1,t,INK,'#fff6e6',rot=2)
draw=play(X,[s0,s1,s2,s3,s4,s5,s6,s7])
if __name__=='__main__': cli('first_microwave',draw,X.dur)
