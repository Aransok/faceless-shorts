from stickman.kit import *
X=T('pigeon_bomb'); w=X.word; A=[l[0] for l in X.lines]
def missile(c,x,y,s=1.,rot=0,n=1,t=0,pk=0,fire=True):
    with at(c,x,y,s,rot):
        if fire: k=1+.2*math.sin(t*50); blob(c,[(-290,-50),(-290,50),(-400*k,30),(-520*k,0),(-400*k,-30)],'#ff8a1f',0)
        [poly(c,[(-270,q*70),(-350,q*180),(-220,q*170),(-150,q*90)],'#7c8450') for q in(-1,1)]; blob(c,[(-300,-90),(100,-110),(300,-70),(390,0),(300,70),(100,110),(-300,90)],'#8a94a3'); c.save(); q=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-60,-80,310,160),60,60); c.drawRRect(q,fill('#bfe6f2')); c.clipRRect(q,skia.ClipOp.kIntersect,True); [pigeon(c,60+(k-(n-1)/2)*96,104,.62,t,pk*(.5+.5*math.sin(t*14+k)),hatf=None) for k in range(n)]; c.restore(); c.drawRRect(q,line(INK,12))
def lab(c,t): room(c,t,('#3f5f6b','#7a9fa8'),('#8fa3ad','#5a6b74'),deco='tile')
def prof(c,x,y,s,t,**k): me(c,x,y,s,t,None,shirt='#ffffff',hatfn=bare,**k); hx,hy=x,y-(150+120+85)*s; dx=k.get('look',(0,0))[0]*13*s; [c.drawCircle(hx+dx+q*32*s,hy-16*s,32*s,line(INK,8*s)) for q in(-1,1)]
def s0(c,t,u,m):
    cam(c,1.02+.04*prog(t,0,3)+0,540,960); land(c,t,('#3f6fa8','#8fb8d9','#dfeef5'),('#4a7a5a','#2f5a3f'),1500,sun=None,cx=t*400); missile(c,600+14*math.sin(t*3),950,1.15,14+2*math.sin(t*4),1,t,.6); me(c,270,1740,1.4,t,m,look=(.6,-.9),rh=(120,-110+wave_(t)),mood=.9,smile=.1); tag(c,'PIGEON',270,190,-1,t,'#FFE14D'); tag(c,'GUIDED BOMB',420,130,-1,t,'#ffffff','#e2392f',rot=2)
def s1(c,t,u,m):
    si=w('silly')-.3; pd=w('paid')-.2; lab(c,t); prof(c,540,1600,1.15,t,look=(.5,0),rh=(90,-40),smile=.6); pigeon(c,680,1380,.6,t); [me(c,860+k*110,1660-k*20,1.1,t,None,shirt='#7c8450',hatfn=helmet,look=(-.8,0),mood=-.6 if t<pd else .2,smile=-.5 if t<pd else .3,seed=k) for k in range(2)]; me(c,210,1740,1.35,t,m,look=(.8,-.1),rh=(110,-60)); 
    if t>pd: [cash(c,620+(k*77)%260,lerp(700,1540,prog(t,pd+k*.05,pd+.6+k*.05)),.9,k*31) for k in range(8)]
    tag(c,'B. F. SKINNER',300,140,w('Skinner')-.3,t,'#ffffff') if t<si else tag(c,'ARMY: LOL' if t<pd else '$25,000',300,170,si if t<pd else pd,t,'#FFE14D')
def s2(c,t,u,m):
    l=w('left')-.2; lab(c,t); tx=-90*smooth(prog(t,l,l+.3)); box(c,560,800,440,440,'#22303a',20,14); box(c,590,830,380,380,'#bfe6f2',8); waves_=[c.drawLine(600,1040+k*50,960,1040+k*50,line('#4fa3cc',12)) for k in range(3)]; 
    with at(c,780+tx,1070,.62): blob(c,[(-160,-40),(160,-40),(110,30),(-110,30)],'#5a6b74'); box(c,-40,-110,80,70,'#5a6b74',4)
    c.drawCircle(780+tx,1040,50,line('#e2392f',9)); pk=max(0,math.sin(t*12)); pigeon(c,480,1360,1.15,t,pk*.5); box(c,380,1356,230,300,'#b98a4e',4); me(c,210,1740,1.3,t,m,look=(.8,-.4),rh=(90,-70),smile=.5); tag(c,'PECK = STEER',300,140,A[2]+.4,t,'#FFE14D') if t<l else tag(c,'LEFT!',300,220,l,t,'#ffffff','#2f8f5b')
def s3(c,t,u,m):
    v=w('voted')-.5; full(c,('#4a5560','#8a959f')); circ(c,600,1040,440,'#bfe6f2',22); [pigeon(c,360+k*240,1390,1.05,t+k,0,flip=1 if k<2 else -1,hatf=pilot) for k in range(3)]; 
    if t>v: [sign(c,390+k*240,1060-40*pop(t,v+k*.1),['LEFT' if k!=1 else 'RIGHT'],.8*max(.01,pop(t,v+k*.1)),size=70) for k in range(3)]
    me(c,200,1790,1.2,t,m,look=(.8,-.6),rh=(100,-60),mood=.5); tag(c,'3 PILOTS',300,180,A[3]+.1,t,'#ffffff') if t<v else tag(c,'DEMOCRACY',300,170,v,t,'#FFE14D')
def s4(c,t,u,m):
    q=w('nobody')-.2; lab(c,t); prof(c,720,1690,1.4,t,look=(-.4,.2),mood=1,smile=-.9,lh=(-90,50),rh=(90,50)); pigeon(c,900,1690,.8,t,.8,flip=-1); 
    if t<q: k=pop(t,w('cancelled')-.15); 
    me(c,240,1720,1.4,t,m,look=(.8,0),mood=.8,smile=-.4,rh=(110,-30)); tag(c,'CANCELLED',300,170,w('cancelled')-.15,t,'#ffffff','#e2392f'); t>q and tag(c,'PIGEONS: OFFENDED',445,90,q,t,INK,'#fff6e6',rot=2)
def s5(c,t,u,m):
    e=w('electronics')-.2; land(c,t,y=900,gr=('#4fa3cc','#1f5f8f'),sun=(840,560,90)); waves(c,t,980); ship(c,300,1010,1.0,t) if 0 else None
    with at(c,680,1130+8*math.sin(t*2),1.2): blob(c,[(-330,-60),(330,-70),(270,60),(-280,60)],'#7a8594'); box(c,-90,-200,190,140,'#8a94a3',6); c.drawLine(0,-200,0,-320,line(INK,14)); pigeon(c,-200,-60,.7,t) if t<e else (box(c,-260,-190,130,130,'#3b4250',8),circ(c,-195,-125,40,'#8dffb0'))
    waves(c,t+1,1230); me(c,230,1760,1.35,t,m,look=(.8,-.5),rh=(110,-70),hatfn=cap,smile=.3); tag(c,'NAVY: LET ME TRY',300,118,A[5],t,'#ffffff') if t<e else tag(c,'COMPUTER 1 : 0 PIGEON',300,100,e,t,'#FFE14D')
def s6(c,t,u,m):
    burst(c,t,'#3f8fd0','#205a96'); box(c,520,1400,420,300,'#ffd23c',8); text(c,'1',730,1590,'big',190,INK); pigeon(c,720,1400,1.7,t,0,hatf=pilot,look=.5); me(c,240,1730,1.4,t,m,look=(.8,-.6),rh=(24,-104),smile=.7); tag(c,'TOP GUN',300,200,w('mission',-1)-.1,t,'#FFE14D')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6])
if __name__=='__main__': cli('pigeon_bomb',draw,X.dur)
