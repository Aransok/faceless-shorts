"""Stickman engine: skia canvas piped to ffmpeg, captions, lip sync, drawing helpers.

A scene module defines draw(c, t, i) for one frame and calls cli(name, draw, dur).
"""
import json,math,subprocess,sys,os,bisect
from pathlib import Path
import numpy as np, skia
W,H=(1920,1080) if os.environ.get('STICKMAN_WIDE') else (1080,1920); FPS=30   # wide = long videos
ROOT=Path(__file__).resolve().parent.parent
FD=str(ROOT/'assets'/'fonts')+'/'
OUT=Path(os.environ.get('STICKMAN_OUT',ROOT/'assets'/'stickman_work'))
_tf={k:skia.Typeface.MakeFromFile(FD+v) for k,v in dict(cap='Montserrat-Black.ttf',bold='Montserrat-ExtraBold.ttf',big='Anton-Regular.ttf',mono='JetBrainsMono-Bold.ttf',type='SpecialElite-Regular.ttf').items()}
def font(k,s): f=skia.Font(_tf[k],s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); return f
def col(h,a=1.0):
    h=h.lstrip('#'); return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(255*max(0,min(1,a))))
def fill(h,a=1.0,**k): return skia.Paint(Color=col(h,a),AntiAlias=True,**k)
def line(h,w,a=1.0,**k): return skia.Paint(Color=col(h,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join,**k)
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def prog(t,a,b): return clamp((t-a)/(b-a)) if b>a else float(t>=a)
def smooth(x): x=clamp(x); return x*x*(3-2*x)
def out(x): x=clamp(x); return 1-(1-x)**3
def back(x,s=1.7): x=clamp(x)-1; return x*x*((s+1)*x+s)+1
def lerp(a,b,k): return a+(b-a)*k
def mix(a,b,k):
    a=a.lstrip('#');b=b.lstrip('#'); return '#'+''.join('%02x'%int(lerp(int(a[i:i+2],16),int(b[i:i+2],16),clamp(k))) for i in(0,2,4))
def grad(y0,y1,cols,pos=None,x0=0,x1=0): return skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[c if isinstance(c,int) else col(c) for c in cols],pos)
def rad(x,y,r,cols,pos=None): return skia.GradientShader.MakeRadial((x,y),r,[c if isinstance(c,int) else col(c) for c in cols],pos)
def text(c,s,x,y,k,size,color='#ffffff',a=1.,stroke=0,sc='#000000',align='c',track=0,shadow=0):
    f=font(k,size); w=f.measureText(s); x0=x-(w/2 if align=='c' else w if align=='r' else 0)
    if shadow:
        c.drawString(s,x0,y+shadow*.6,f,skia.Paint(Color=col('#000000',.75*a),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,shadow)))
    if stroke: c.drawString(s,x0,y,f,line(sc,stroke*2,a))
    c.drawString(s,x0,y,f,fill(color,a)); return w
def path(pts,close=False,sm=False):
    p=skia.Path(); p.moveTo(*pts[0])
    if sm:
        n=len(pts)
        if close:
            mid=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
            p=skia.Path(); p.moveTo(*mid(pts[-1],pts[0]))
            for i in range(n): p.quadTo(*pts[i],*mid(pts[i],pts[(i+1)%n]))
        else:
            for i in range(1,n-1): p.quadTo(*pts[i],(pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2)
            p.lineTo(*pts[-1])
    else:
        for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p
#            wide open round teeth tongue
MS=dict(X=(.62,.00,0,0,0),A=(.66,.00,0,0,0),B=(.82,.26,0,1,0),C=(.88,.55,0,.6,.5),D=(1.0,1.0,0,.6,.8),E=(.70,.66,.6,.3,.5),F=(.36,.42,1,0,.2),G=(.72,.20,0,1,0),H=(.80,.55,0,.6,1))
class T:
    def __init__(s,name):
        s.name=name; s.dir=OUT/name; s.__dict__.update(json.load(open(s.dir/'t.json')))
        s.mt=[m[0] for m in s.mouth]; s.n=int(round(s.dur*FPS))
        # "shots" in the script re-cuts a scene: line i is drawn by shot shots[i]. raw = spoken order, lines[k] = when shot k is on screen
        s.raw=s.lines; s.shots=s.__dict__.get('shots') or list(range(len(s.raw)))
        if s.shots!=list(range(len(s.raw))):
            at=dict(zip(s.shots,s.raw)); s.lines=[at.get(k) or [min([v[0] for q,v in at.items() if q>k],default=s.raw[-1][1])]*2 for k in range(max(s.shots)+1)]
        s.cards=[]; cur=[]
        for i,w in enumerate(s.words):
            cur.append(w); L=sum(len(x['w'])+1 for x in cur); nx=s.words[i+1] if i+1<len(s.words) else None
            if nx is None or nx['line']!=w['line'] or w['w'][-1] in '.,?!:' or L+len(nx['w'])>(13 if H>W else 30): s.cards.append(cur); cur=[]
    def m(s,t):
        """mouth params at t, blended ~60 ms"""
        o=np.zeros(5)
        for d,k in((-.03,.25),(0,.5),(.03,.25)):
            i=max(0,bisect.bisect_right(s.mt,t+d+.02)-1); o+=k*np.array(MS[s.mouth[i][1]])
        return o
    def word(s,sub,n=0):
        h=[w for w in s.words if sub.lower() in w['w'].lower()]; return h[n]['s']
    def talking(s,t): return any(a<=t<=b for a,b in s.raw)
    def badge(s,c,t,y=575):
        """Like + Subscribe, on screen only: a hand taps both buttons. No words spoken."""
        t0=s.dur*.72; u=t-t0
        if not 0<=u<=2.9: return
        k=back(u/.25) if u<2.6 else 1-(u-2.6)/.3; ink='#1b1420'
        c.save(); c.translate(W/2,y); c.scale(k,k); lk,sb=u>.75,u>1.45
        def pill(x,w,co,q): r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-w/2,-52,w,104),52,52); c.save(); c.translate(x,0); c.scale(q,q); c.translate(-x,0); c.drawRRect(r,fill(co)); c.drawRRect(r,line(ink,10))
        q=1-.12*math.sin(prog(u,.65,.95)*math.pi); pill(-265,130,'#3b82f6' if lk else '#ffffff',q); co='#ffffff' if lk else ink
        th=path([(-292,-6),(-272,-6),(-256,-36),(-246,-34),(-248,-8),(-228,-8),(-232,26),(-268,28),(-292,22)],True); c.drawPath(th,fill(co)); c.drawPath(th,line(co,7)); c.restore()
        q=1-.10*math.sin(prog(u,1.35,1.65)*math.pi); pill(75,500,'#8a8f9c' if sb else '#ff1f1f',q); text(c,'SUBSCRIBED' if sb else 'SUBSCRIBE',75,24,'big',70,'#ffffff'); c.restore()
        hx=lerp(lerp(330,-255,smooth(prog(u,.2,.7))),110,smooth(prog(u,.95,1.4)))+260*smooth(prog(u,1.8,2.3)); hy=lerp(190,30,smooth(prog(u,.2,.7)))+170*smooth(prog(u,1.8,2.3)); c.translate(hx,hy); c.rotate(-14)
        hand=path([(-12,0),(12,0),(14,58),(58,68),(62,128),(-34,132),(-54,84),(-14,70)],True,False); c.drawPath(hand,fill('#fff6e6')); c.drawPath(hand,line(ink,10)); c.restore()
    def caption(s,c,t,y=1470,size=104,hi='#FFE14D',base='#ffffff',maxw=900):
        if H>W: s.badge(c,t)
        for i,k in enumerate(s.cards):
            end=min(k[-1]['e']+.25, s.cards[i+1][0]['s'] if i+1<len(s.cards) else s.dur)
            if k[0]['s']-.03<=t<end:
                tx=' '.join(w['w'] for w in k).upper(); f=font('cap',size); w=f.measureText(tx); sz=min(size,size*maxw/w)
                f=font('cap',sz); w=f.measureText(tx); q=lerp(.78,1,back((t-k[0]['s']+.03)/.14))
                c.save(); c.translate(W/2,y); c.scale(q,q); x=-w/2
                c.drawString(tx,x,sz*.35+8,f,skia.Paint(Color=col('#000000',.7),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)))
                c.drawString(tx,x,sz*.35,f,line('#0b0b0f',22))
                for u in k:
                    s1=u['w'].upper(); on=u['s']-.02<=t<u['e'] or (u is k[-1] and t>=u['s'])
                    c.drawString(s1,x,sz*.35,f,fill(hi if on else base)); x+=f.measureText(s1+' ')
                c.restore(); return
def mouth(c,x,y,w,m,smile=.25,lw=7,ink='#17131a',lip=None):
    """x,y centre; w full width at rest"""
    wd,op,ro,te,to=m; ww=w*wd/2; hh=w*.62*op; s=smile*w*.22*(1-ro)
    if hh<w*.035:
        p=skia.Path(); p.moveTo(x-ww,y-s*.6); p.quadTo(x,y+s*1.5,x+ww,y-s*.6); c.drawPath(p,line(ink,lw)); return
    k=lerp(.55,.95,ro); p=skia.Path(); p.moveTo(x-ww,y-s*.6)
    p.cubicTo(x-ww*k,y-hh*.42-s*.1,x+ww*k,y-hh*.42-s*.1,x+ww,y-s*.6)
    p.cubicTo(x+ww*1.0,y+hh*.95+s,x-ww*1.0,y+hh*.95+s,x-ww,y-s*.6); p.close()
    c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawPaint(fill('#5a1022'))
    if to>.05: c.drawOval(skia.Rect.MakeXYWH(x-ww*.6,y+hh*(.62-.3*to),ww*1.2,hh*.9),fill('#f0607a'))
    if te>.05: c.drawRect(skia.Rect.MakeXYWH(x-ww,y-hh*.5-s,ww*2,hh*.38*te+s*.6),fill('#ffffff'))
    c.restore(); c.drawPath(p,line(ink,lw))
def render(name,draw,dur=None,stills=None,part=None,crf=17):
    d=OUT/name; n=int(round(dur*FPS)); sf=skia.Surface.MakeRasterN32Premul(W,H) if hasattr(skia.Surface,'MakeRasterN32Premul') else skia.Surface(W,H)
    c=sf.getCanvas()
    def fr(i): 
        c.restoreToCount(1); c.resetMatrix(); c.clear(skia.ColorBLACK); draw(c,i/FPS,i); return sf.makeImageSnapshot()
    if stills:
        for t in stills: fr(int(t*FPS)).save(str(d/f's_{t:05.2f}.png'))
        return
    a,b=(0,n) if not part else (n*part[0]//part[1],n*(part[0]+1)//part[1])
    o=d/f'v{part[0] if part else 0}.mp4'; tmp=str(o).replace('.mp4','.tmp.mp4')
    P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf',str(crf),'-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',tmp],stdin=subprocess.PIPE)
    for i in range(a,b): P.stdin.write(fr(i).tobytes())
    P.stdin.close(); assert P.wait()==0; os.rename(tmp,o)
def cli(name,draw,dur):
    """python x.py still 0 1.2 | python x.py part 0 2"""
    a=sys.argv[1:]
    if a and a[0]=='still': render(name,draw,dur,stills=[float(x) for x in a[1:]])
    else: render(name,draw,dur,part=(int(a[1]),int(a[2])) if a else None)
