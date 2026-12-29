from stickman.kit import *
X=T('nutmeg_deal'); w=X.word; A=[l[0] for l in X.lines]; SEA=('#2f8fc0','#15507f')
def nut(c,x,y,s=1.,face=None,rot=0):
    with at(c,x,y,s,rot): oval(c,0,-90,72,90,'#a86a3a'); [curve(c,[(-40+k*26,-150+abs(k-1.5)*16),(-52+k*34,-90),(-40+k*26,-30-abs(k-1.5)*10)],6,'#7a4522') for k in range(4)]; face and (eyes(c,0,-112,.95),mouth(c,0,-66,42,np.array(MS[face]),.8,6,INK))
def isle(c,x,y,s=1.): 
    with at(c,x,y,s): blob(c,[(-250,30),(-190,-60),(0,-110),(190,-60),(250,30)],'#f3d9a0'); blob(c,[(-170,-40),(-60,-150),(90,-140),(170,-40)],'#5aa84f'); [(curve(c,[(q,-110),(q+14,-190),(q+34,-250)],16),[curve(c,[(q+34,-250),(q+34+d*50,-280),(q+34+d*90,-230)],15,'#3f8f3f') for d in(-1,1)]) for q in(-70,50)]
def dutch(c,x,y,s,t,**k): me(c,x,y,s,t,None,shirt='#e8842a',hatfn=tophat,**k)
def eng(c,x,y,s,t,**k): me(c,x,y,s,t,None,shirt='#c23a3a',hatfn=wig,**k)
def city(c,x,y,s=1.):
    with at(c,x,y,s): [(box(c,q,-h,90,h,co,4),[box(c,q+18+a*32,-h+24+b*56,20,30,'#ffe48f',2,0) for a in range(2) for b in range(int(h//62))]) for q,h,co in((-260,330,'#5a6b8a'),(-165,470,'#7a8aa8'),(-70,640,'#4a5a7a'),(25,420,'#8a9ab8'),(120,540,'#5f7090'))]; c.drawLine(-25,-640,-25,-740,line(INK,12))
def s0(c,t,u,m):
    k=w('kept')-.1; cam(c,1.02+.05*prog(t,0,3.5)); burst(c,t,'#3f8fa8','#1f5a6b'); city(c,790,1290,.8); nut(c,740,1700,1.5,face='X' if t<k else 'D'); me(c,270,1710,1.45,t,m,look=(.8,-.4),rh=(130,-60+wave_(t)),mood=.9,smile=-.1); tag(c,'NEW YORK',285,160,-1,t,'#ffffff'); tag(c,'FOR A NUT?',430,120,-1,t,INK,'#FFE14D',rot=2)
def s1(c,t,u,m):
    d=w('three')-.1; land(c,t,y=700,gr=SEA,sun=(850,560,80)); waves(c,t,900); isle(c,680,1180,1.25); waves(c,t+2,1240); me(c,230,1760,1.35,t,m,look=(.8,-.5),rh=(110,-80)); tag(c,'RUN',290,220,w('Run')-.1,t,'#FFE14D')
    if t>d: c.drawLine(380,1290,980,1290,line('#ffffff',12)); [c.drawLine(q,1260,q,1320,line('#ffffff',12)) for q in(380,980)]; tag(c,'3 km x 1 km',440,110,d,t,INK,'#fff6e6',rot=2)
def s2(c,t,u,m):
    e=w('Europe')-.1; room(c,t,('#5a3a2a','#a8784a'),deco='panel') if t>e else full(c,('#3f8f5a','#a8d08a')); ground(c,1430,('#8d6a4c','#5a3d2a'))
    if t<e: box(c,690,900,60,560,'#7a4a2a',6); [circ(c,x,yy,150,'#4f9a4a') for x,yy in((600,860),(840,860),(720,740))]; [nut(c,x,yy,.42) for x,yy in((580,960),(700,880),(850,940),(780,780),(640,770))]; tag(c,'NUTMEG TREE',300,140,A[2]+.2,t,'#ffffff')
    else: box(c,560,1290,360,160,'#c9a227',10); c.drawLine(740,1290,740,1040,line(INK,20)); c.drawLine(560,1060,920,1090,line(INK,18)); nut(c,600,1290,.8,face='D'); [circ(c,850+(k%3)*34-34,1270-(k//3)*30,28,'#ffd23c',6) for k in range(9)]; tag(c,'WORTH A FORTUNE',300,120,e,t,'#FFE14D')
    me(c,240,1720,1.4,t,m,look=(.8,-.4),rh=(120,-60),mood=.4)
def s3(c,t,u,m):
    land(c,t,('#6b7a8a','#a8b4bf','#d9dfe5'),SEA,y=800,sun=None); waves(c,t,900); ship(c,300,1130,1.25,t,'#c23a3a'); c.save(); c.translate(W,0); c.scale(-1,1); ship(c,300,1130,1.25,t+1,'#e8842a'); c.restore()
    k=(t*1.6)%1; x=lerp(420,680,k); nut(c,x if int(t*1.6)%2 else W-x,980-200*math.sin(k*math.pi),.42,rot=k*300); int(t*3.2)%2==0 and boom(c,430 if int(t*1.6)%2 else 660,1070,60,t); waves(c,t+2,1210); me(c,540,1720,1.25,t,m,look=(math.sin(t*5)*.8,-.6),lh=(-110,-60),rh=(110,-60),mood=1,smile=-.2); tag(c,'THE SPICE WAR',300,134,A[3],t,'#ffffff'); tag(c,'OVER THIS',440,96,w('spice')-.2,t,INK,'#FFE14D',rot=2)
def s4(c,t,u,m):
    n=w('Dutch')-.1; e=w('England')-.1; room(c,t,('#4a3a5e','#8a7aa8'),('#6b4a2f','#46301e')); box(c,120,1390,840,60,'#a8703f',6); [box(c,q,1450,40,260,'#7a4a2a',4) for q in(170,870)]; dutch(c,220,1390+90,.95,t,look=(.7,0),smile=1 if t>n else .2); eng(c,860,1390+90,.95,t,look=(-.7,0),smile=-.6 if t>e else .2,mood=.6 if t>e else 0); box(c,100,1390,880,62,'#a8703f',6)
    if t>n: nut(c,350,1392,.9*pop(t,n),face='D')
    if t>e: blob(c,[(590,1396),(620,1340),(760,1340),(790,1396)],'#6b4a2f'); [poly(c,[(640+k*60,1340),(640+k*60,1290),(662+k*60,1262),(684+k*60,1290),(684+k*60,1340)],'#d9c08a',7) for k in range(2)]
    me(c,540,1840,1.2,t,m,look=(-.8 if n<t<e else .8 if t>e else 0,-.7),lh=(-110,-70),rh=(110,-70)); tag(c,'1667: THE DEAL',300,130,A[4],t,'#FFE14D')
def s5(c,t,u,m):
    q=w('nutmeg',-1)-.45
    if t<q: land(c,t,('#f39a5e','#f7c98a','#fff0cf'),('#4a5a6a','#2f3a46'),y=1480,sun=(300,720,110)); city(c,720,1490,1.25); tag(c,'NEW YORK',300,180,w('New')-.1,t,'#ffffff')
    else: 
        full(c,('#a8d0dc','#7ab0c4')); [blob(c,p,'#d9c99a',9) for p in([(80,700),(330,660),(380,900),(200,1080),(60,900)],[(560,640),(980,620),(1040,860),(760,940),(600,820)],[(640,1100),(900,1060),(960,1300),(740,1340)])]; circ(c,520,1170,8,'#5aa84f',3); mx,my=520+60*math.sin(t*3),1130+40*math.cos(t*4); c.drawLine(mx+80,my+80,mx+190,my+190,line(INK,34)); c.drawCircle(mx,my,110,fill('#ffffff',.3)); c.drawCircle(mx,my,110,line(INK,18)); tag(c,'WHERE IS IT?',300,150,q,t,'#ffffff','#e2392f')
    me(c,230,1750,1.35,t,m,look=(.8,-.5),rh=(110,-70),mood=.5)
def s6(c,t,u,m):
    burst(c,t,'#e8842a','#a84f1a'); dutch(c,760,1690,1.45,t,look=(-.2,.3),lh=(-20,20),rh=(20,20),smile=1.2); nut(c,760,1500,1.0,face='X'); me(c,260,1720,1.4,t,m,look=(.8,-.2),mood=.6,rh=(110,-50),smile=.3); tag(c,'NO REGRETS',300,160,w('fair')-.2,t,'#FFE14D')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6],{4:1610})
if __name__=='__main__': cli('nutmeg_deal',draw,X.dur)
