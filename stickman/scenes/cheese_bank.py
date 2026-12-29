from stickman.engine import *
from stickman.cast import *
X=T('cheese'); L=X.lines; w=X.word
def host(c,x,y,s,t,m,look=(0,0),**k): k.setdefault('shirt','#2f8f5b'); guy(c,x,y-m[1]*7,s,t,m,look,hatfn=k.pop('hf',hat),hatc='#c23a3a',**k)
def banker(c,x,y,s,t,m=None,look=(0,0),**k): guy(c,x,y,s,t,m,look,shirt='#34405c',hatfn=tophat,hatc='#2a2433',**k)
def maker(c,x,y,s,t,m=None,look=(0,0),**k): guy(c,x,y,s,t,m,look,shirt='#ffffff',hatfn=chefhat,**k)
def door(c,x,y,r,op,t):
    """round vault door, op 0 shut .. 1 swung open"""
    sx=lerp(1,.12,op); c.save(); c.translate(x-r*op*1.05,y); c.scale(sx,1); c.drawCircle(0,0,r,skia.Paint(Shader=rad(-r*.3,-r*.4,r*1.8,['#e8eef5','#9aa8b8','#566274'],[0,.5,1]),AntiAlias=True)); c.drawCircle(0,0,r,line(INK,14)); c.drawCircle(0,0,r*.78,line(INK,8,.6))
    for k in range(12): an=k*math.pi/6; c.drawCircle(r*.89*math.cos(an),r*.89*math.sin(an),13,fill(INK))
    for k in range(5): an=k*1.2566+t*(3 if op<.05 else 0); c.drawLine(0,0,r*.5*math.cos(an),r*.5*math.sin(an),line(INK,34)); c.drawLine(0,0,r*.5*math.cos(an),r*.5*math.sin(an),line('#c9a227',18))
    c.drawCircle(0,0,r*.15,fill('#c9a227')); c.drawCircle(0,0,r*.15,line(INK,9)); c.restore()
def bank(c,t,fy=1400,wall=('#1f4f4a','#3f8078')):
    c.drawRect(skia.Rect.MakeLTRB(-300,-300,W+300,fy),skia.Paint(Shader=grad(0,fy,list(wall))))
    for k in range(-1,6): x=k*260-70; r=skia.Rect.MakeXYWH(x,620,150,fy-620); c.drawRect(r,fill('#f2ead8',.16)); c.drawRect(skia.Rect.MakeXYWH(x-20,590,190,36),fill('#f2ead8',.2))
    c.drawRect(skia.Rect.MakeLTRB(-300,fy,W+300,H+300),skia.Paint(Shader=grad(fy,H,['#e9ddc4','#b9a67f']))); c.drawLine(-300,fy,W+300,fy,line(INK,9))
    for k in range(-3,9): c.drawLine(540+(k-3)*150,fy,540+(k-3)*420,H+300,line('#8c7a55',5,.5))
def draw(c,t,i):
    s=shot_at(L,t); a,b=L[s]; u=t-a; m=X.m(t); c.save()
    if s==0:
        o=w("It's")-.15; op=smooth(prog(t,o,o+.55)); cam(c,1+.03*u+.06*out(op),540,940); bank(c,t,1480)
        c.save(); p=skia.Path(); p.addCircle(600,960,350); c.clipPath(p,skia.ClipOp.kIntersect,True); c.translate(0,520); shelfwall(c,t,0,rows=7,cols=7,w=210); c.restore()
        c.drawRect(skia.Rect.MakeXYWH(0,0,0,0),fill('#000000')); c.drawCircle(600,960,366,line(INK,44)); c.drawCircle(600,960,366,line('#9aa8b8',26)); door(c,600,960,350,op,t); shadow(c,250,1690,300)
        if op>.6: c.drawCircle(600,960,350,skia.Paint(Shader=rad(600,960,520,[col('#ffe08a',.35),col('#ffe08a',0)]),BlendMode=skia.BlendMode.kPlus))
        host(c,250,1690,1.45,t,m,(.7,-.4),lh=(-90,60),rh=(130,-90+8*math.sin(t*8)),mood=0 if op<.5 else .5,smile=.35)
        tag(c,'GOLD?' if op<.5 else 'CHEESE.',300,220,-1 if op<.5 else o+.3,t,'#FFE14D'); tag(c,'BANK VAULT',440,90,-1,t,INK,'#fff6e6',rot=2)
    elif s==1:
        cam(c,1.0); up=smooth(prog(t,w('stacked')-.1,b)); c.save(); c.translate(0,340*up); shelfwall(c,t,t*170,rows=21,cols=9,y0=-420); c.restore(); c.drawRect(skia.Rect.MakeWH(W,520),skia.Paint(Shader=grad(0,520,[col('#1a0f08',.85),col('#1a0f08',0)])))
        lx,ly=330,1690; c.save(); c.translate(0,0); [c.drawLine(q,500,q,1900,line(INK,24)) for q in(400,660)]; [c.drawLine(q,500,q,1900,line('#c98a4a',12)) for q in(400,660)]; [c.drawLine(400,560+q*120+(120*up*4)%120,660,560+q*120+(120*up*4)%120,line('#c98a4a',14)) for q in range(12)]; c.restore()
        host(c,540,1500-90*up,1.4,t,m,(math.sin(t*3)*.6,-.6*up),lh=(-110,-90+30*math.sin(t*9)*up),rh=(110,-90-30*math.sin(t*9)*up),lf=(-60,-30*max(0,math.sin(t*9))*up),rf=(60,-30*max(0,-math.sin(t*9))*up),mood=.7)
        n=int(500000*out(prog(t,a,a+1.1))); tag(c,f'{n:,}',300,200,a,t,'#FFE14D'); tag(c,'WHEELS OF PARMESAN',430,82,a+.12,t,INK,'#fff6e6',rot=2)
    elif s==2:
        h=w('hand')-.1; cam(c,1+.04*smooth(u/3.5)); bank(c,t,1420,('#6b3a2a','#b86a3f')); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(560,1180,560,300),14,14)
        banker(c,840,1480,1.3,t,None,(-.8,.1),lh=(-120,-10),rh=(90,60),mood=0 if t<h else .4,smile=.3); c.drawRRect(r,fill('#7a4a2a')); c.drawRRect(r,line(INK,12)); c.drawRect(skia.Rect.MakeXYWH(540,1160,600,36),fill('#a86c3f')); c.drawRect(skia.Rect.MakeXYWH(540,1160,600,36),line(INK,10))
        k=smooth(prog(t,h,h+.4)); shadow(c,280,1690,300); maker(c,280,1690-m[1]*6,1.42,t,m,(.7,-.1),lh=(-80,-10) if t<h else (60,-40),rh=(120,-60-30*k),mood=.7 if t<h else -.1,smile=-.3 if t<h else .5)
        cheese(c,lerp(300,690,k),lerp(1420,1165,k)-160*math.sin(k*math.pi),.95,age=.1,face='X' if k<1 else 'C')
        if t<h: [text(c,'€',150+q*110,980-40*math.sin(t*5+q)-q*20,'big',90,'#e2392f',.9,6,'#ffffff') for q in range(3)]
        tag(c,'ITALY',290,200,a,t,'#FFE14D'); tag(c,'NEEDS CASH' if t<h else 'HAS CHEESE',430,96,a+.2 if t<h else h,t,'#ffffff','#e2392f' if t<h else '#2f8f5b',rot=2)
    elif s==3:
        bs=w('babysits')-.12
        if t<bs:
            cam(c,1.03); bank(c,t,1420,('#6b3a2a','#b86a3f')); shadow(c,300,1690,300); shadow(c,800,1690,300); banker(c,800,1690-m[1]*6,1.45,t,m,(-.7,0),lh=(-130,-40),rh=(90,60),smile=.4); maker(c,290,1690,1.4,t,None,(.7,0),lh=(-60,-90),rh=(110,-70),mood=.6,smile=1)
            for q in range(7): k=prog(t,a+.3+q*.06,a+.8+q*.06); 0<k<1.01 and cash(c,lerp(660,400,k)+q*6,lerp(1260,1240,k)-220*math.sin(k*math.pi)+q*4,1.0,q*20+t*90*(k<1))
            tag(c,'HERE IS YOUR LOAN',290,120,a,t,'#8dffb0')
        else:
            cam(c,1.02+.05*prog(t,bs,b)); shelfwall(c,t,0,rows=9,cols=7,y0=-60); c.drawRect(skia.Rect.MakeLTRB(-300,-300,W+300,H+300),fill('#0d1433',.45)); floor(c,1330,'#6a4a34','#3f2a1e'); ro=9*math.sin(t*3.6); banker(c,290,1700-m[1]*6,1.42,t,m,(.7,.3),lh=(-60,80),rh=(140,-10+8*math.sin(t*3.6)),smile=.6,mood=.4)
            c.save(); c.translate(760,1400); c.rotate(ro); p=path([(-190,-150),(190,-150),(150,0),(-150,0)],True); cheese(c,0,-122,1.2,age=lerp(.1,.7,prog(t,bs,b)),face='A'); c.drawPath(p,fill('#5fa8d8')); c.drawPath(p,line(INK,12)); c.drawPath(path([(-170,20),(0,56),(170,20)],sm=True),line(INK,20)); c.restore()
            for q in range(3): k=(t*.7+q*.33)%1; text(c,'z',850+q*30+k*60,1140-k*240,'big',60+k*60,'#ffffff',1-k,6,INK)
            tag(c,'CHEESE DAYCARE',290,140,bs,t,'#FFE14D'); mo=int(lerp(0,24,prog(t,bs,b+.1))); tag(c,f'MONTH {mo}',430,92,-1,t,INK,'#fff6e6',rot=2)
    elif s==4:
        o=w('Old')-.1; y=w('young')-.1; cam(c,1+.04*smooth(u/4)); c.drawRect(skia.Rect.MakeLTRB(-300,-300,W+300,H+300),skia.Paint(Shader=grad(0,H,['#2b5f8a','#5fa8c0'])))
        for k in range(16): an=k*math.pi/8+t*.2; c.drawPath(path([(540,1000),(540+1700*math.cos(an),1000+1700*math.sin(an)),(540+1700*math.cos(an+.2),1000+1700*math.sin(an+.2))],True),fill('#ffffff',.09))
        for x,ag,t0,hh,lab,co in((790,.95,o,430,'OLD','#c98a2e'),(290,0,y,190,'YOUNG','#ffe08a')):
            k=back(prog(t,t0,t0+.3))
            if t>t0: r=skia.Rect.MakeXYWH(x-150,1560-hh*k,300,hh*k+20); c.drawRect(r,fill('#2f8f5b' if ag else '#8a94a3')); c.drawRect(r,line(INK,11)); text(c,'€'*(3 if ag else 1),x,1560-hh*k/2+30,'big',100,'#ffffff',clamp(k),8,INK); cheese(c,x,1560-hh*k,1.05,age=ag,face='D' if ag and t<y else 'X'); text(c,lab,x,1560-hh*k-150,'big',70,'#ffffff',clamp(k),9,INK)
        host(c,540,1840,1.25,t,m,(.7 if o<t<y else -.7 if t>y else 0,-.5),lh=(-120,-70),rh=(120,-70),mood=-.2,smile=.5); tag(c,'THE GENIUS PART',300,140,a,t,'#FFE14D')
    elif s==5:
        se=w('sells')-.3; ye=w("They've")-.1; cam(c,1.02); bank(c,t,1420,('#1f4f4a','#3f8078')); sh=t>se
        if t<ye:
            maker(c,220,1690,1.35,t,None,(.4,.3),lh=(-90,40),rh=(90,40),mood=1,smile=-.7); [c.drawLine(180+q*60,1560,170+q*70,1660,line('#ffffff',5,.0)) for q in range(2)]; banker(c,840,1690-m[1]*6,1.45,t,m,(-.3 if t<se else 0,0),lh=(-130,-60+10*math.sin(t*9)),rh=(100,40),smile=.4)
            r=skia.Rect.MakeXYWH(430,1300,180,330); c.drawRect(r,fill('#f2ead8')); c.drawRect(r,line(INK,11)); c.save(); c.translate(520,1300); cheese(c,0,0,1.15,age=.8,face='C'); c.restore()
            if sh: k=back(prog(t,se,se+.2)); c.save(); c.translate(545,1385); c.rotate(-12); c.scale(k,k); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-130,-60,260,110),16,16); c.drawRRect(r,fill('#e2392f')); c.drawRRect(r,line('#ffffff',9)); text(c,'SOLD',0,34,'big',92); c.restore()
            tag(c,"CAN'T PAY?",290,160,a,t,'#FFE14D'); sh and tag(c,'BYE, CHEESE',430,96,se,t,'#ffffff','#e2392f',rot=2)
        else:
            shadow(c,540,1690,330); host(c,540,1690,1.5,t,m,(0,0),lh=(-120,-50),rh=(120,-50),mood=.4,smile=.4); cheese(c,215,1700,.9,age=.9,face='X'); cheese(c,865,1700,.9,age=.9,face='X'); yr=int(lerp(2026,1953,out(prog(t,ye,ye+1.3)))); tag(c,f'{yr}',320,250,ye,t,'#FFE14D'); tag(c,'STILL DOING IT',460,92,ye+1.2,t,INK,'#fff6e6',rot=2)
    else:
        th=w('Theirs')-.12; cam(c,1+.03*u,540,960)
        if t<th:
            c.drawRect(skia.Rect.MakeLTRB(-300,-300,W+300,H+300),skia.Paint(Shader=grad(0,H,['#5c6470','#99a2ad']))); floor(c,1480,'#7b828c','#555b64'); p=path([(640,1640),(600,1540),(640,1440),(760,1410),(880,1440),(930,1520),(960,1530),(960,1580),(920,1590),(880,1640)],True,True); c.drawPath(p,fill('#d99aa8')); c.drawPath(p,line(INK,11)); c.drawCircle(890,1510,8,fill(INK)); c.drawLine(730,1424,800,1424,line(INK,14)); [c.drawLine(q,1640,q,1690,line(INK,22)) for q in(680,860)]
            for q in range(12): c.drawCircle(640+(q*97)%320,1380+(q*61)%200+14*math.sin(t*2+q),6+q%4*3,fill('#ffffff',.5))
            c.drawPath(path([(620,1440),(560,1360),(500,1250)],sm=True),line('#ffffff',4,.6)); host(c,300,1690,1.42,t,m,(.7,.3),lh=(-90,70),rh=(90,60),mood=.9,smile=-.6); tag(c,'YOUR SAVINGS',300,130,a,t,'#ffffff')
        else:
            shelfwall(c,t,0,rows=9,cols=7,y0=-60,age=.6); floor(c,1500); host(c,300,1720,1.42,t,m,(.8,.1),lh=(-90,-60),rh=(130,-40),mood=.2,smile=.9); banker(c,850,1720,1.3,t,None,(-.5,0),lh=(-70,50),rh=(80,50),smile=.9); k=back(prog(t,th,th+.3)); cheese(c,585,1420,1.0*k,age=.95,face='C')
            for q in range(5): an=q*1.256+t*2; c.drawCircle(585+190*math.cos(an),1360+130*math.sin(an),12,fill('#fff3b0'))
            tag(c,'THEIR SAVINGS',300,130,th,t,'#FFE14D')
    c.restore(); X.caption(c,t,1510 if s not in(1,4) else 1660 if s==1 else 1690)
if __name__=='__main__': cli('cheese',draw,X.dur)
