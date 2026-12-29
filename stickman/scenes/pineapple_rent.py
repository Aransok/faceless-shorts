from stickman.kit import *
X=T('pineapple_rent'); w=X.word; A=[l[0] for l in X.lines]; CO=['#8a5aa8','#3f7f8a','#c25a7a','#4a6ab8']
def rich(c,x,y,s,t,k=0,**q): q.setdefault('smile',.5); me(c,x,y,s,t,None,shirt=CO[k%4],hatfn=wig if k%2 else tophat,seed=k,**q)
def ball(c,t): room(c,t,('#7a3a5e','#c98a7a'),('#a8703f','#6b4426')); c.drawLine(540,-300,540,560,line(INK,10)); [c.drawLine(540,560,540+q*150,620,line('#c9a227',12)) for q in(-1,1)]; [circ(c,540+q*75,600+abs(q)*10,16,'#fff3b0',5) for q in(-2,-1,0,1,2)]
def s0(c,t,u,m):
    n=w('Not')-.1; cam(c,1.02+.05*prog(t,0,3)); ball(c,t); pineapple(c,760,1690,1.75,3*math.sin(t*3),face='X' if t<n else 'B'); me(c,290,1700,1.5,t,m,look=(.8,-.2),rh=(130,-60+wave_(t)),smile=.6); tag(c,'FOR RENT',290,190,-1,t,'#FFE14D'); tag(c,'1 PINEAPPLE' if t<n else 'DO NOT EAT',440,104,-1 if t<n else n,t,INK if t<n else '#ffffff','#fff6e6' if t<n else '#e2392f',rot=2)
def s1(c,t,u,m):
    f=w('five')-.1; room(c,t,('#2f4a6b','#6b8aa8'),deco='stripe'); box(c,600,1360,320,340,'#c9a227',10); pineapple(c,760,1360,1.5); [c.drawLine(760+300*math.cos(a+t*.6),1130+300*math.sin(a+t*.6),760+350*math.cos(a+t*.6),1130+350*math.sin(a+t*.6),line('#FFE14D',12)) for a in[k*math.pi/6 for k in range(12)]]; me(c,270,1700,1.45,t,m,look=(.9,-.4),lh=(-60,-80) if t>f else (-90,50),rh=(60,-80) if t>f else (120,-60),mood=1 if t>f else .1,smile=-.2); tag(c,f'£{int(5000*prog(t,f,f+.7)):,}',300,230,f,t,'#FFE14D') if t>f else tag(c,'ENGLAND, 1700s',300,130,A[1],t,'#ffffff')
def s2(c,t,u,m):
    e=w('England',-1)-.1; h=w('heated')-.2; full(c,('#6b7a8a','#a8b4bf')); ground(c,1420,('#5a7a5a','#3a5a3f')); [c.drawLine((k*83)%W,(k*211+t*1300)%H,(k*83)%W-14,(k*211+t*1300)%H+60,line('#dfe9f5',5,.6)) for k in range(60)]
    if t>h:
        k=pop(t,h,.35)
        with at(c,730,1640,k): poly(c,[(-290,0),(-290,-460),(0,-660),(290,-460),(290,0)],'#cfeee0'); [c.drawLine(x,0,x,-460-200*(1-abs(x)/290),line(INK,9)) for x in(-145,0,145)]; c.drawLine(-290,-240,290,-240,line(INK,9)); blob(c,[(-60,0),(0,-110+20*math.sin(t*14)),(60,0)],'#ff8a1f')
    pineapple(c,730,1610 if t<h else 1540,1.2,0,face='A' if t<h else 'D'); me(c,240,1720,1.4,t,m,look=(.8,-.2),rh=(120,-50),mood=.4); tag(c,'TROPICAL FRUIT' if t<e else 'IN THIS WEATHER?' if t<h else 'FRUIT PALACE',300,124,A[2] if t<e else e if t<h else h,t,'#FFE14D' if t>h else '#ffffff')
def s3(c,t,u,m):
    st=w('stared')-.2; ball(c,t); [rich(c,x,1480,.95,t,k,look=(d,-.1),blink=t<st) for k,(x,d) in enumerate(((130,1),(330,.8),(760,-.8),(950,-1)))]; box(c,-60,1370,1200,110,'#fff6e6',8); pineapple(c,540,1376,1.2); me(c,540,1880,1.15,t,m,look=(0,-.8),lh=(-110,-50),rh=(110,-50),smile=.3); tag(c,'DINNER IS SERVED',300,118,A[3]+.2,t,'#ffffff') if t<st else tag(c,'NOBODY TOUCH IT',300,124,st,t,'#ffffff','#e2392f')
def s4(c,t,u,m):
    g=w('give')-.1; cr=w('carry')-.2
    if t<cr: street(c,t); box(c,520,1150,460,430,'#3f7f5a',8); box(c,500,1060,500,100,'#fff6e6',8); text(c,'PINEAPPLE RENTAL',750,1130,'big',58,INK); [pineapple(c,620+k*130,1450,.62) for k in range(3)]; me(c,260,1700,1.4,t,m,look=(.8,-.3),rh=(120,-40)); tag(c,'1 NIGHT ONLY',300,150,w('Rent')-.1,t,'#FFE14D')
    elif t<g: ball(c,t); [rich(c,x,1560,.95,t,k,look=(d,-.2),mood=.9,smile=-.1) for k,(x,d) in enumerate(((140,.9),(900,-.9)))]; x=540+90*math.sin(t*2.6); me(c,x,1720,1.5,t,m,look=(-.3,-.3),lh=(-90,40),rh=(120,-20),lean=-5,smile=1); pineapple(c,x+190,1420,1.0,8); tag(c,'LOOK AT ME',300,160,cr,t,'#ffffff')
    else: street(c,t); me(c,330,1700,1.45,t,m,look=(.6,.1),rh=(130,-20),mood=1,smile=-.8); pineapple(c,620,1420,1.0,8,face='B'); rich(c,860,1700,1.2,t,0,look=(-.8,0),lh=(-110,-30)); tag(c,'BACK TO THE SHOP',300,116,g,t,'#ffffff')
def s5(c,t,u,m):
    r=w('rotted')-.35; ro=smooth(prog(t,A[5],r+.2)); n=int(prog(t,A[5],r)*5); wl=[('#7a3a5e','#c98a7a'),('#2f4a6b','#6b8aa8'),('#3f6b4a','#8ab88a'),('#7a5a2a','#c9a25a'),('#5a3a7a','#a88ac9'),('#4a4a3a','#8a8a6a')][n]; room(c,t,wl,('#a8703f','#6b4426')); rich(c,880,1640,1.2,t,n,look=(-.8,0),mood=0 if t<r else 1,smile=.6 if t<r else -.8); pineapple(c,600,1690,1.6,6*math.sin(t*8),ro,face='X' if t<r else 'C')
    if t>r: [curve(c,[(500+k*90+14*math.sin(t*3+k+j),1150-j*44) for j in range(5)],11,'#8fae4a') for k in range(3)]
    me(c,240,1720,1.35,t,m,look=(.8,-.1),rh=(110,-40),mood=.3); tag(c,f'PARTY #{n+1}' if t<r else 'STILL IMPRESSIVE',300,170 if t<r else 118,A[5] if t<r else r,t,'#ffffff')
def s6(c,t,u,m):
    ball(c,t); [rich(c,130+k*270,1500,.95,t,k,look=(.2,-.3),lh=(-40,-30),rh=(40,-30+wave_(t,18,14)),smile=1) for k in range(4)]; me(c,430,1740,1.5,t,m,look=(.6,-.2),rh=(130,-80),smile=.9); pineapple(c,690,1420,1.2,6*math.sin(t*6),.8,face='X'); tag(c,'WOW',300,250,A[6]+.2,t,'#FFE14D')
draw=play(X,[s0,s1,s2,s3,s4,s5,s6],{3:1700})
if __name__=='__main__': cli('pineapple_rent',draw,X.dur)
