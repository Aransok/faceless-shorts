from stickman.kit import *
X=T('popcorn_ban'); w=X.word; A=[l[0] for l in X.lines]
def usher(c,x,y,s,t,m=None,**k): me(c,x,y,s,t,m,shirt='#c22a38',hatfn=lambda c,s,h:(box(c,-56*s,-74*s,112*s,72*s,'#c22a38',12*s,8),box(c,-60*s,-24*s,120*s,20*s,'#ffd23c',4,6)),**k)
def fancy(c,x,y,s,t,m=None,**k): me(c,x,y,s,t,m,shirt='#23263a',hatfn=tophat,**k)
def s0(c,t,u,m):
    y=w('Yes')-.1; cam(c,1.02+.04*prog(t,0,3)); cinema(c,t,seats=False); ground(c,1420,('#8a1f2e','#4e0f1a')); bucket(c,770,1690,1.5,t); 
    k=pop(t,.0) if t<y else 1; circ(c,770,1470,215,'#000000',0) if 0 else c.drawCircle(770,1520,225,line('#e2392f',42)); c.drawLine(620,1360,920,1680,line('#e2392f',42)); usher(c,290,1690,1.5,t,m,look=(.7,0),rh=(130,-50+wave_(t)),mood=-.7,smile=-.3); tag(c,'POPCORN',290,190,-1,t,'#FFE14D'); tag(c,'BANNED',440,130,-1,t,'#ffffff','#e2392f',rot=2)
def s1(c,t,u,m):
    n=w('crunching')-.2; cinema(c,t); fancy(c,250,1500,1.1,t,None,look=(.2,-.4),smile=.3); me(c,840,1500,1.05,t,None,hatfn=wig,shirt='#8a5aa8',look=(-.2,-.4),smile=.3); fancy(c,540,1760,1.5,t,m,look=(0,0) if t<n else (math.sin(t*9),0),lh=(-90,60),rh=(110,-70) if t<n else (22,-105),mood=-.4,smile=.2); tag(c,'VERY FANCY',300,160,A[1],t,'#FFE14D'); t>n and tag(c,'NO CRUNCHING',440,104,n,t,'#ffffff','#e2392f',rot=2)
def s2(c,t,u,m):
    s=w('smuggled')-.3; street(c,t,True)
    if t<s:
        box(c,520,1270,430,250,'#e2392f'); [poly(c,[(500+k*78,1090),(578+k*78,1090),(578+k*78,1150),(500+k*78,1150)],'#ffffff' if k%2 else '#e2392f',7) for k in range(6)]; [c.drawLine(q,1150,q,1270,line(INK,14)) for q in(530,940)]; kernels(c,740,1230,t,14,120); [circ(c,q,1540,56,'#8a94a3') for q in(610,860)]; me(c,280,1690,1.45,t,m,look=(.6,0),rh=(130,-60),smile=.9,shirt='#ffffff',hatfn=cap); tag(c,'5 CENTS',300,190,w('five')-.1,t,'#FFE14D')
    else:
        me(c,540,1690,1.55,t,m,look=(math.sin(t*8),0),lh=(-40,50),rh=(40,50),shirt='#6a5a48',mood=.6,smile=.5); blob(c,[(430,1385),(650,1385),(690,1580),(390,1580)],'#6a5a48'); [circ(c,450+k*40,1385+10*math.sin(k*3),24,'#fff3c4',6) for k in range(6)]; tag(c,'NOTHING TO SEE HERE',300,108,s,t,'#ffffff')
def s3(c,t,u,m):
    p=w('Please')-.1; room(c,t,('#6b1f2e','#a83a48'),('#8a1f2e','#4e0f1a')); box(c,520,1330,480,300,'#8a5a34'); [c.drawLine(560,700,960,700,line(INK,18))]; 
    for k in range(3): x=600+k*150; blob(c,[(x,720),(x-60,780),(x-66,960),(x+66,960),(x+60,780)],['#4a5a8a','#7a5a3a','#3f6f5a'][k])
    if t>p: [bucket(c,600+k*160,1330,.75*pop(t,p+k*.12),t) for k in range(3)]
    usher(c,270,1690,1.45,t,m,look=(.5,0),rh=(130,-40),smile=.3,mood=-.2); sign(c,760,1240,['CHECK','POPCORN','HERE'],.0001) if 0 else None; tag(c,'COATS',290,150,A[3],t,'#ffffff'); t>p and tag(c,'AND POPCORN',430,110,p,t,INK,'#FFE14D',rot=2)
def s4(c,t,u,m):
    p=w('popcorn')-.1; full(c,('#4a4e58','#8a8e96')); ground(c,1420,('#6a6e76','#44474e')); [c.drawLine((k*83+t*60)%W,(k*211+t*900)%H,(k*83+t*60)%W-12,(k*211+t*900)%H+50,line('#c9d3e0',5,.5)) for k in range(50)]
    me(c,330,1690,1.5,t,m,look=(.4,.2) if t<p else (.9,-.1),lh=(-100,60),rh=(110,50) if t<p else (130,-60),mood=1 if t<p else .1,smile=-.8 if t<p else .8,shirt='#7a6a58'); 
    if t<p: [poly(c,[(q*70-20+330,1560),(q*70+330+20,1560),(q*70+330+q*30,1610),(q*70+330+q*8,1610)],'#fff6e6',7) for q in(-1,1)]
    else: bucket(c,770,1680,1.45*pop(t,p),t); kernels(c,770,1420,t,14,130)
    tag(c,'NO MONEY',300,170,w('Nobody')-.1,t,'#ffffff') if t<p else tag(c,'CHEAP. SMELLS AMAZING.',300,104,p,t,'#FFE14D')
def s5(c,t,u,m):
    r=w('Many')-.1; land(c,t,y=1250,gr=('#8b9a7a','#5e6b52'))
    for x,ok in((290,1),(800,0)):
        k=0 if ok or t<r else smooth(prog(t,r+.5,r+1.1))
        with at(c,x,1420,1,0,1-.55*k): box(c,-210,-520,420,520,'#c23a4a' if ok else '#7a7f8a'); box(c,-230,-400,460,90,'#fff6e6'); text(c,'POPCORN' if ok else ('NO POPCORN' if k<.5 else 'CLOSED'),0,-332,'big',66 if ok else 58,INK); box(c,-60,-190,120,190,'#3a2417'); [circ(c,-200+q*50,-520,14,'#ffd23c' if ok and int(t*8+q)%2 else '#fff6e6',5) for q in range(9)]
    [me(c,120+((k*90+t*50)%330),1560,.5,t+k,None,seed=k,shirt=['#4a8a7a','#d9a23c','#5a6ab8','#c25a5a'][k],hatfn=bare,smile=1,rh=(50,-30)) for k in range(4)]; bucket(c,290,900,.8,t); me(c,560,1790,1.2,t,m,look=(-.8,-.4) if t<r else (.8,-.4),lh=(-120,-60),rh=(120,-60),mood=.2); tag(c,'SURVIVED' if t<r else 'BROKE',300,180,A[5]+.4 if t<r else w('broke')-.1,t,'#ffffff','#2f8f5b' if t<r else '#e2392f')
def s6(c,t,u,m):
    burst(c,t,'#c22a38','#5e1626'); sv=w('saved')-.1; bucket(c,730,1640,2.0,t); crown_=t>sv; crown_ and [None for _ in [crown(c)] if 0]
    if t>sv:
        with at(c,730,1230-lerp(300,0,pop(t,sv)),1.7): crown(c)
    usher(c,260,1700,1.4,t,m,look=(.8,-.2),lh=(-90,50),rh=(100,-80),smile=.7,mood=.5); tag(c,'THE HERO',300,190,sv,t,'#FFE14D')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6])
if __name__=='__main__': cli('popcorn_ban',draw,X.dur)
