from stickman.engine import *
from stickman.cast import *
X=T('emu'); L=X.lines
def shot(t): 
    for i,(a,b) in enumerate(L):
        if t<(L[i+1][0]-.08 if i+1<len(L) else 99): return i
def cam(c,z,x=540,y=960,r=0): c.translate(540,960); c.scale(z,z); c.rotate(r); c.translate(-x,-y)
def draw(c,t,i):
    s=shot(t); a,b=L[s]; u=t-a; m=X.m(t); tk=.5+.5*m[1]; bobh=-m[1]*7
    c.save()
    if s==0:
        ls=X.word('lost')-.1; k=back(prog(t,ls,ls+.22)); peck=math.sin(prog(t,ls-.3,ls+.12)*math.pi)
        cam(c,1+.05*smooth(prog(t,0,ls))+.10*out(prog(t,ls,ls+.2)),560,930+40*k)
        outback(c,t,1050,t*14); shadow(c,300,1500,300); shadow(c,810,1510,420)
        emu(c,850,1500,1.72,0,0,-1,neck=.18+.34*peck,t=t,lid=.42,beak=.5*peck,hats=1 if t>ls+.05 else 0,seed=1)
        got=t>ls+.05
        guy(c,290,1500+bobh,1.42,t,m,(lerp(.9,0,smooth(prog(t,ls+.1,ls+.35))),0 if not got else .1),lh=(-70,95),rh=((60,20+10*math.sin(t*9)) if not got else (55,100)),mood=-.6 if not got else .9,hats=0 if got else 1,sq=1-.13*math.sin(prog(t,ls+.05,ls+.35)*math.pi),smile=.1 if not got else -.35)
        tag(c,'1932',300,230,-1,t,'#FFE14D'); tag(c,'AUSTRALIA vs BIRDS',455,84,-1,t,INK,'#fff6e6',rot=2)
    elif s==1:
        cam(c,1+.07*smooth(u/3.3),540,1000); outback(c,t,900,0,('#4fb7e8','#a8e0ee','#fff0c4'),('#e8b23e','#c98422'),(230,560,95))
        eat=X.word('ate')-.2; front=lerp(960,1700,smooth(prog(t,a,b)))
        rows=11
        for r in range(rows):
            d=r/(rows-1); z=lerp(.16,1.05,d**1.5); y=lerp(925,1560,d**1.25); eaten=front>y+60
            if eaten or r%1==0:
                nW=int(lerp(46,12,d))
                for k in range(nW):
                    x=(k+.5+.3*math.sin(r*3+k*5))*W/nW; g=smooth(prog(front,y+0,y+120)); hh=lerp(175,16,g)*z*1.3
                    c.drawLine(x,y,x+math.sin(t*2+k+r)*8*z,y-hh,line('#a86a14',max(2,9*z)))
                    if g<.5: c.drawOval(skia.Rect.MakeXYWH(x-10*z+math.sin(t*2+k+r)*8*z,y-hh-50*z,20*z,62*z),fill('#ffd35a')); 
            if front>y:
                nE=int(lerp(30,3,d**.8))
                for k in range(nE):
                    x=(k+.5+.36*math.sin(r*7+k*2.3))*W/nE; e=math.sin(t*9+k*2.1+r); fl=1 if (k*7+r)%3 else -1
                    if d>.72 and abs(x-540)<330: continue
                    emu(c,x,y+boil(t,k,1),z*.92,t*9+k,.35,fl,neck=max(0,.55+.6*e),t=t,beak=max(0,-e),lid=.3,det=d>.45,seed=k+r*9)
        guy(c,540,1700+bobh,1.5,t,m,(math.sin(t*3)*.8,-.2),lh=(-110,-70+14*math.sin(t*7)),rh=(110,-70+14*math.cos(t*7)),mood=.9,smile=-.1)
        n=int(20000*out(prog(t,a,a+1.0))); tag(c,f'{n:,}',330,230,a,t,'#FFE14D'); tag(c,'EMUS',470,100,a+.12,t,INK,'#fff6e6',rot=2)
    elif s==2:
        cam(c,1.02+.06*smooth(u/3.5),540,980); outback(c,t,1000,u*30,sun=(200,640,120))
        t1,t2,t3=X.word('soldiers')-.1,X.word('machine')-.1,X.word('bullets')-.75
        for j,(x,sc) in enumerate(((235,1.0),(850,1.0))):
            y=lerp(-500,1330,back(prog(t,t1+j*.12,t1+.3+j*.12),.8)); shadow(c,x,1335,230)
            g=(lambda cc,x0,y0:lewis(cc,x0-40,y0)) if t>t2+j*.18 else None
            guy(c,x,y,sc,t,None,(0,-.1),lh=(-60,90) if not g else (40,40),rh=(60,90) if not g else (30,30),mood=-.5,seed=j+4,gun=g,shirt='#a8a05a',smile=.05,flip=1 if j==0 else -1)
        k=prog(t,t3,t3+.7); n=int(90*k)
        for q in range(n):  # bullet pile
            rw=int((math.sqrt(8*q+1)-1)/2); rw=min(rw,12); xx=540+((q*137)%(120+rw*56))-(60+rw*28); yy=1740-((q*53)%max(1,(230-abs(xx-540)*.55)))
            c.save(); c.translate(xx,yy); c.rotate((q*47)%160-80); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-10,-34,20,56),6,6); c.drawRRect(r,fill('#e8b23e')); c.drawPath(path([(-10,-32),(0,-58),(10,-32)],True),fill('#c0673a')); c.drawRRect(r,line(INK,5)); c.restore()
        guy(c,540,1585+bobh,1.5,t,m,(0,0),lh=(-120,-20+20*math.sin(t*6)),rh=(120,-20-20*math.sin(t*6)),mood=-.2,seed=1,smile=.4)
        for tt,sx,lab in((a,'2','SOLDIERS'),(t2,'2','MACHINE GUNS'),(t3,f'{int(10000*prog(t,t3,t3+.7)):,}','BULLETS')):
            nx=min([q for q in(t2,t3,99) if q>tt]) 
            if tt<=t<nx: tag(c,sx if lab!='SOLDIERS' else 'THE ARMY',330,200 if lab!='SOLDIERS' else 170,tt,t,'#FFE14D'); (lab!='SOLDIERS') and tag(c,lab,465,96,tt+.08,t,INK,'#fff6e6',rot=2)
    elif s==3:
        sp=X.word('split')-.15; k=smooth(prog(t,sp,sp+.7)); fire=u>.1 and u<sp-a+.7
        cam(c,1.03,540+(boil(t*3,1,9) if fire else 0),960+(boil(t*3,2,9) if fire else 0)); outback(c,t,960,0,sun=(540,690,140))
        for r in range(7):
            d=r/6; y=lerp(1000,1290,d); z=lerp(.24,.78,d); nE=9-r
            for q in range(nE):
                x0=540+(q-(nE-1)/2)*lerp(74,150,d); sd=1 if x0>=540 else -1; go=smooth(prog(t,sp+(r%3)*.06,sp+.9+(r%3)*.06)); x=x0+sd*go*1150
                emu(c,x,y,z,t*17+q+r,.12+.88*go,sd if go>.02 else (1 if (q+r)%2 else -1),t=t,lid=.35 if go<.1 else .1,det=d>.4,seed=q+r*9,neck=.05)
        for j,x in((0,205),(1,875)):
            gx,gy=x+(60 if j==0 else -60),1450
            if fire and int(t*16)%2==0:
                for q in range(3): ex=540+(q-1)*230+boil(t*2,q+j,60); c.drawLine(gx,gy-10,lerp(gx,ex,.9),lerp(gy,1010,.9),line('#fff3b0',7,.9))
            c.save(); c.translate(gx,gy+boil(t*3,j,6 if fire else 0)); c.rotate(-66 if j==0 else -114); lewis(c,-60,0); 
            c.restore()
            if fire and int(t*16)%2==0: flash(c,gx+(75 if j==0 else -75),gy-160,72,int(t*16)+j)
            guy(c,x-(30 if j==0 else -30),1650,1.12,t,None,(.5 if j==0 else -.5,-.6),lh=(80,-30),rh=(60,-20),mood=-.9 if t<sp+.3 else .8,seed=7+j,shirt='#a8a05a',flip=1 if j==0 else -1)
        for r in range(2):  # sandbags
            for q in range(8): rr=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-50+q*150-(75 if r else 0),1720-r*62,158,74),34,34); c.drawRRect(rr,fill('#d9b578')); c.drawRRect(rr,line(INK,8))
        pop=back(prog(t,sp-.25,sp)); guy(c,540,lerp(2150,1800,pop)+bobh,1.42,t,m,(math.sin(t*8)*.9 if t>sp else 0,-.2),lh=(-120,-10),rh=(120,-10),mood=.8,smile=-.1)
        tag(c,'DAY 1',300,190,a,t,'#FFE14D')
        if t>sp: tag(c,'THIS WAS NOT THE PLAN',440,76,sp+.4,t,'#ffffff','#e2392f',rot=2)
    elif s==4:
        fs=X.word('faster')-.25; cx=t*1500; cam(c,1.0,540,960+8*math.sin(t*31)); outback(c,t,960,cx,sun=(840,640,120))
        for q in range(14): y=990+((q*173)%760); x=(q*331-t*2600)%1700-300; c.drawLine(x,y,x+230,y,line('#ffe9b0',5,.5))
        b1=abs(math.sin(t*21))*20; tx=430+30*math.sin(t*2); ty=1500-b1
        def truck():
            c.save(); c.translate(tx,ty); c.rotate(2.5*math.sin(t*21)); shadow(c,0,60+b1,760)
            for r in(path([(-370,-60),(-370,-210),(60,-210),(60,-60)],True),path([(60,-40),(60,-350),(225,-350),(262,-215),(395,-190),(405,-40)],True)): c.drawPath(r,fill('#5f7f4a')); c.drawPath(r,line(INK,12))
            for q in range(4): c.drawLine(-350+q*105,-200,-350+q*105,-70,line(INK,6,.5))
            w=path([(95,-315),(205,-315),(232,-215),(95,-215)],True); c.drawPath(w,fill('#bfe6f2')); c.drawPath(w,line(INK,9)); c.drawCircle(388,-120,24,fill('#fff3b0')); c.drawCircle(388,-120,24,line(INK,8))
            for wx in(-235,275):
                c.drawCircle(wx,-10,84,fill(INK)); c.drawCircle(wx,-10,42,fill('#c9b48a'))
                for q in range(5): an=t*20+q*1.257; c.drawLine(wx,-10,wx+40*math.cos(an),-10+40*math.sin(an),line(INK,7))
            c.restore()
        for q in range(3): emu(c,-500+(t-a)*330+q*250,1215+q*22,.72,t*22+q*2,1,1,t=t,seed=q,lid=.3)
        guy(c,tx-150,ty-205+boil(t*3,3,9),1.2,t,m,(.2 if t<fs else lerp(0,.9,smooth(prog(t,fs+.2,fs+.6))),.1),lh=(40,40),rh=(50+boil(t*3,4,10),30+boil(t*3,5,14)),lean=boil(t*3,6,5),mood=-.4 if t<fs else .9,gun=lambda cc,x,y:lewis(cc,x-20,y),smile=.2 if t<fs else -.3)
        truck()
        k=smooth(prog(t,fs-.25,b)); ex=lerp(-450,790,k); shadow(c,ex,1690,360); emu(c,ex,1690,1.42,t*24,1,1,neck=.06,t=t,lid=.62,hats=1,beak=.25*max(0,math.sin(t*8)),seed=2)
        for q in range(5): u1=(t*3+q*.2)%1; c.drawCircle(ex-190-u1*200,1690-u1*50-q*6,(1-u1)*42,fill('#f1b27a',.7*(1-u1)))
        tag(c,'PLAN B',300,190,a,t,'#FFE14D')
        if t>fs: tag(c,'OVERTAKEN',440,90,fs+.3,t,'#ffffff','#e2392f',rot=2)
    elif s==5:
        q0=X.word('Ten',-1)-.1; cam(c,1+.05*smooth(u/4),540,960); outback(c,t,1090,0,('#5b2a86','#c2477a','#ff9a5a'),('#a33e3a','#6d2338'),(540,900,170))
        bw=skia.Rect.MakeXYWH(90,190,900,620); c.drawRect(skia.Rect.MakeXYWH(250,780,30,420),fill(INK)); c.drawRect(skia.Rect.MakeXYWH(800,780,30,420),fill(INK))
        rr=skia.RRect.MakeRectXY(bw,26,26); c.drawRRect(rr,fill('#1f4d3a')); c.drawRRect(rr,line(INK,26)); c.drawRRect(rr,line('#b98046',14))
        text(c,'FINAL SCORE',540,290,'big',80,'#ffffff'); 
        v1=int(9860*out(prog(t,a+.3,a+1.4))); v2=int(986*out(prog(t,a+.8,a+1.8)))
        text(c,'BULLETS FIRED',150,400,'bold',40,'#b8e0c8',align='l'); text(c,f'{v1:,}',930,410,'big',96,'#FFE14D',align='r'); text(c,'BIRDS CLAIMED',150,530,'bold',40,'#b8e0c8',align='l'); text(c,f'{v2}',930,540,'big',96,'#FFE14D',align='r')
        for j in range(10):
            k=back(prog(t,q0+j*.07,q0+j*.07+.16)) if t>q0+j*.07 else 0
            if k: 
                c.save(); c.translate(185+j*56,690); c.scale(k*1.25,k*1.25); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-13,-34,26,72),7,7); c.drawPath(path([(-13,-32),(0,-66),(13,-32)],True),fill('#e07a45')); c.drawRRect(r,fill('#e8b23e')); c.drawRRect(r,line(INK,5)); c.restore()
        if t>q0+.8: text(c,'=',775,725,'big',90); emu(c,868,778,.32*back(prog(t,q0+.8,q0+1.0)),0,0,1,t=t,lid=.45,seed=3)
        shadow(c,300,1650,330); shadow(c,800,1650,380)
        guy(c,300,1640+bobh,1.45,t,m,(.3,-.3),lh=(-60,80),rh=(130,-95+12*math.sin(t*7)),mood=.7,tilt=-4,smile=-.25,hats=0); emu(c,815,1640,1.3,0,0,-1,neck=.05+.05*math.sin(t*2.4),t=t,lid=.55,hats=1,seed=1)
    else:
        wk=u; cam(c,1+.03*u,540,980); outback(c,t,1000,wk*40,('#ff6f3d','#ffa74f','#ffe2a0'),('#d25f34','#9c3a28'),(540,860,230))
        for q in range(26):
            d=(q%5)/4; emu(c,40+(q*211)%1010,lerp(1030,1150,d),lerp(.26,.5,d),0,0,1 if q%2 else -1,neck=max(0,.7*math.sin(t*2+q*1.9)),t=t,dark=.55*(1-d),det=d>.6,seed=q,lid=.4)
        em=X.word('emus',-1)-.1; k=back(prog(t,em,em+.3),1)
        shadow(c,760,1620,400); emu(c,lerp(1500,790,k),1620,1.45,0,0,-1,neck=.12,t=t,lid=.5,hats=1,beak=.3*max(0,math.sin(t*10)) if t<em+.8 else 0,seed=1)
        ph=t*8; sl=1-smooth(prog(t,em,em+.3)); gx=lerp(330,290,prog(t,a,b)); shadow(c,gx,1620,280)
        guy(c,gx,1612+bobh-abs(math.sin(ph))*10*sl,1.42,t,m,(lerp(-.2,.9,1-sl),0),lh=(-50,100),rh=(70,60),lf=(-38+34*math.sin(ph)*sl,-max(0,math.cos(ph))*30*sl),rf=(38-34*math.sin(ph)*sl,-max(0,-math.cos(ph))*30*sl),mood=.5,smile=-.2,hats=0)
        tag(c,'EMUS 1 : 0 ARMY',330,120,em+.3,t,INK,'#FFE14D')
    c.restore()
    X.caption(c,t,1500 if s not in(1,2,3) else 1520)
if __name__=='__main__': cli('emu',draw,X.dur)
