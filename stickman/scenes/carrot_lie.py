from stickman.kit import *
X=T('carrot_lie'); w=X.word
def dark(c,t): full(c,('#070b1f','#16224a','#2a3a68')); [c.drawCircle((k*197)%W,(k*113)%900,2+k%3,fill('#ffffff',.5+.3*math.sin(t*3+k))) for k in range(60)]
def s0(c,t,u,m):
    l=w('lie')-.15; cam(c,1.02+.05*prog(t,0,3)); dark(c,t); ground(c,1450,('#2c3a5c','#141c36'))
    k=1 if t<l else .25
    c.drawPath(path([(420,1075),(1300,760),(1300,1330)],True),fill('#ffd873',.55*k)); carrot(c,800,1600,1.35,8,face='X' if t<l else 'C')
    me(c,310,1690,1.5,t,m,look=(.9,-.1),rh=(130,-80+wave_(t)),mood=-.3,smile=.4,hatfn=pilot)
    tag(c,'NIGHT VISION',290,150,-1,t,'#FFE14D'); tag(c,'FROM CARROTS?' if t<l else 'A LIE',440,100,-1 if t<l else l,t,INK if t<l else '#ffffff','#fff6e6' if t<l else '#e2392f',rot=2)
def s1(c,t,u,m):
    sh=w('shooting')-.1; cam(c,1,540,960+boil(t*3,1,5)); dark(c,t); circ(c,850,600,75,'#fff8df',0)
    for k in range(9): x=(k*260-t*500)%1700-300; c.drawOval(skia.Rect.MakeXYWH(x,1250+k*61%420,330,70),fill('#3a4a78',.7))
    ex=lerp(1300,800,smooth(u/1.5)); 
    if t<sh+1.1: plane(c,ex,820,.62,t,0,'#4a4f5c',-1)
    else: boom(c,800,820,190*(1-.4*prog(t,sh+1.1,sh+2)),t)
    if t>sh and int(t*16)%2: c.drawLine(640,1190,770,860,line('#fff3b0',9))
    plane(c,440,1230+10*math.sin(t*5),1.35,t,-4,'#6f7f55',1,pil=lambda:guy(c,40,60,.62,t,m,look=(.7,-.5),hatfn=pilot,mood=-.6,hip=60))
    tag(c,'1940',300,230,X.lines[1][0],t,'#FFE14D'); tag(c,'PITCH BLACK',440,90,X.lines[1][0]+.2,t,INK,'#fff6e6',rot=2)
def s2(c,t,u,m):
    n=w('nobody')-.1; full(c,('#10261c','#1c4a36')); ground(c,1480,('#23382d','#111d17')); radar(c,640,900,300,t); box(c,560,1200,160,290,'#3b5a4a'); tag(c,'RADAR',300,210,w('radar')-.1,t,'#8dffb0')
    me(c,250,1700,1.42,t,m,look=(.8,-.3) if t<n else (0,0),lh=(-80,60),rh=(110,-90) if t<n else (22,-105),mood=.2,smile=.1,hatfn=pilot); t>n and tag(c,'TOP SECRET',455,110,n,t,'#ffffff','#e2392f',rot=-6)
def s3(c,t,u,m):
    p=w('pilots')-.1; room(c,t,('#5b6b7a','#8fa3ad'),deco='stripe'); box(c,470,1240,520,260,'#7a4a2a'); 
    for k in range(3): me(c,560+k*170,1660,.85,t+k,None,look=(-.8,-.3),lh=(-60,-10),rh=(50,-20),hatc='#5a5f6c',shirt='#d9d3c0',seed=k,mood=.4)
    me(c,240,1700,1.45,t,m,look=(.6,0),rh=(120,-70+wave_(t)),lh=(-90,40),shirt='#2f4468',hatfn=tophat,smile=.6)
    if t>p: k=pop(t,p); carrot(c,365,1195,.62*k,30,face='D')
    tag(c,'DAILY NEWS',290,150,X.lines[3][0],t,'#ffffff'); t>p and tag(c,'PILOTS LOVE CARROTS',430,82,p,t,INK,'#fff6e6',rot=2)
def s4(c,t,u,m):
    d=w('Doctor')-.1; h=w('top')-.15; burst(c,t,'#3f8fd0','#205a96')
    if t>d: carrot(c,680,1560,1.75*pop(t,d,.35),5*math.sin(t*6),face=X.m(t) if t>h else 'D',hatf=tophat if t>h else None)
    me(c,230,1700,1.35,t,m,look=(.9,-.3),rh=(110,-90),mood=-.1,smile=.6,hatfn=pilot); tag(c,'DOCTOR CARROT',290,130,d,t,'#FFE14D')
def s5(c,t,u,m):
    g=w('grandma')-.45; room(c,t,('#8a4a5e','#c98a86') if t>g else ('#3a4250','#69748a'),deco='panel')
    if t<g: me(c,540,1690,1.55,t,m,look=(math.sin(t*3)*.6,0),lh=(-125,-60),rh=(125,-60),mood=.5,smile=0,hatfn=pilot); tag(c,'WHO KNOWS?',300,150,X.lines[5][0],t,'#ffffff')
    else:
        me(c,320,1690,1.5,t,m,look=(.7,0),rh=(135,-60),hatfn=wig,shirt='#8a5aa8',mood=-.4,smile=.8); me(c,810,1690,.95,t,None,look=(-.6,-.5),hatfn=bare,shirt='#4aa5d8',mood=.8,smile=-.5); carrot(c,590,1330,.8,wave_(t,12,8)); tag(c,'EAT YOUR CARROTS',300,120,g,t,'#FFE14D')
def s6(c,t,u,m):
    full(c,('#ffb25e','#ffe0a3')); n=int(46*prog(u,0,1.6))
    for k in range(n): x=(k*167)%1000+40; yy=1760-(k//9)*120+30*math.sin(k); carrot(c,x,yy+40,.72,(k*53)%120-60)
    guy(c,540,1420-m[1]*7,1.4,t,m,lh=(-120,-70),rh=(120,-70),mood=.8,smile=-.1,hatfn=pilot); 
    for k in range(9): x=(k*131)%1000+40; carrot(c,x,1900+20*math.sin(k),.8,(k*71)%140-70)
    tag(c,f'{int(100000*prog(u,.3,1.8)):,} t',300,190,X.lines[6][0],t,'#e2392f'); tag(c,'SPARE CARROTS',440,96,X.lines[6][0]+.2,t,INK,'#fff6e6',rot=2)
draw=play(X,[s0,s1,s2,s3,s4,s5,s6])
if __name__=='__main__': cli('carrot_lie',draw,X.dur)
