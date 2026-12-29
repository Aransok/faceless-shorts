"""Join parts + voice + original synthesised music bed (no samples, no licences, no sound effects)."""
import sys,subprocess,numpy as np,soundfile as sf,json
from pathlib import Path
from stickman.engine import OUT
SR=48000; R=np.random.default_rng(7)
def pluck(f,d,br=.5,a=1.):
    n=int(d*SR); N=int(SR/f); b=R.uniform(-1,1,N); b=np.convolve(b,np.ones(3)/3,'same'); o=np.zeros(n); 
    x=b.copy(); i=0
    while i<n:
        m=min(N,n-i); o[i:i+m]=x[:m]; x=(.5*x+.5*np.roll(x,1))*(.985+.012*br); i+=N
    return a*o*np.minimum(1,np.arange(n)/60)
def env(n,a,r): return np.minimum(1,np.arange(n)/(a*SR))*np.minimum(1,(n-np.arange(n))/(r*SR))
def pad(f,d,a=1.):
    n=int(d*SR); t=np.arange(n)/SR; o=sum(np.sin(2*np.pi*f*k*q*t+k)/k**1.6 for k in(1,2,3) for q in(.997,1,1.004)); return a*o*env(n,min(1,d/3),min(1.2,d/3))/3
def marimba(f,d,a=1.):
    n=int(d*SR); t=np.arange(n)/SR; return a*(np.sin(2*np.pi*f*t)*np.exp(-t*7)+.3*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*22))*np.minimum(1,np.arange(n)/90)
def bass(f,d,a=1.):
    n=int(d*SR); t=np.arange(n)/SR; return a*np.tanh(1.6*np.sin(2*np.pi*f*t))*np.exp(-t*3)*env(n,.006,.03)
def shaker(d,a): n=int(d*SR); x=R.normal(0,1,n); return a*np.diff(x,prepend=0)*np.exp(-np.arange(n)/SR*55)
mid=lambda m:440*2**((m-69)/12)
def bed(kind,dur):
    n=int((dur+4)*SR); o=np.zeros(n)
    def put(x,t):
        i=int(t*SR)
        if i<n: x=x[:n-i]; o[i:i+len(x)]+=x
    if kind=='emu':      # pompous little march
        b=60/126; ch=[(45,57,60,64),(45,57,60,64),(50,57,62,65),(40,56,59,64)]
        for k in range(int(dur/b)+4):
            c=ch[(k//4)%4]; put(bass(mid(c[0] if k%2==0 else c[0]+7-12*(k%4==3)),b*.9,.55),k*b)
            if k%2: [put(pluck(mid(x),.35,.2,.28),k*b) for x in c[1:]]
            mel=[69,None,72,71,69,None,64,None,65,None,69,65,64,None,68,71][k%16]
            if mel: put(marimba(mid(mel),.6,.4),k*b)
            put(shaker(.08,.05),k*b+b/2)
    if kind=='syrup':    # sneaky heist tiptoe
        b=60/118; roots=[45,45,50,40]
        for k in range(int(dur/b)+4):
            r=roots[(k//4)%4]; put(pluck(mid(r+[0,3,6,7][k%4]),.6,.35,.75),k*b)
            if k%2: put(marimba(mid(r+[24,27,30,31][k%4]),.35,.28),k*b+b/2)
            if k%8 in(6,7): put(marimba(mid(r+36-(k%8==7)),.4,.25),k*b)
            put(shaker(.05,.05),k*b+b/2)
    if kind=='cheese':   # little Italian waltz
        b=60/152; ch=[(48,64,67,72),(43,65,67,71),(43,62,65,71),(48,64,67,76)]
        for k in range(int(dur/b)+4):
            c=ch[(k//6)%4]; put(bass(mid(c[0]),b*1.2,.5),k*b) if k%3==0 else [put(pluck(mid(x),.3,.6,.2),k*b) for x in c[1:]]
            mel=[76,None,74,72,None,71,74,None,72,71,None,67,71,None,74,77,None,76,79,None,76,72,None,None][k%24]
            if mel: [put(pluck(mid(mel),.35,.8,.26*q),k*b+o) for q,o in((1,0),(.6,b/3),(.5,b*2/3))]
    if kind=='tomato':   # bouncy kitchen swing
        b=60/132; ch=[(48,64,67,70),(53,63,69,72),(48,64,67,70),(55,65,71,74)]
        for k in range(int(dur/b)+4):
            c=ch[(k//4)%4]; put(bass(mid(c[0]-12+[0,7,9,7][k%4]),b,.5),k*b)
            if k%2: [put(marimba(mid(x),.4,.2),k*b) for x in c[1:]]
            put(shaker(.07,.05),k*b); put(shaker(.05,.03),k*b+b*.66)
            if k%4 in(0,3): put(pluck(mid(c[1+(k%3)]+12),.5,.6,.22),k*b+(b*.66 if k%4 else 0))
    if kind=='chaos':
        b=60/112/2; arp=[57,64,69,72,76,72,69,64]; roots=[0,-4,-7,-2]
        for k in range(int(dur/b)+4):
            r=roots[(k//16)%4]; g=.4+.6*min(1,k*b/13); put(pluck(mid(arp[k%8]+r),1.1,.9,.26*g),k*b)
            if k%16==0: [put(pad(mid(x+r),16*b+1,.16) ,k*b) for x in(45,52,60)]
            if k%4==0 and k*b>13.1: put(bass(mid(33+r),b*3,.5),k*b)
    if kind=='dive':
        for k in range(int(dur/6)+2):
            f=max(0,1-k/6); 
            for x in((50,57,65,69),(46,53,62,65),(43,50,58,65),(45,52,57,64))[k%4]: put(pad(mid(x-(12 if k>2 else 0)),7.5,.2),k*6)
            put(pad(mid(26),7.5,.35),k*6)
        b=1.5
        for k in range(int(dur/b)+2): put(marimba(mid([81,77,74,69][k%4]-(12 if k*b>12 else 0)),1.4,.16),k*b); put(marimba(mid([81,77,74,69][k%4]-(12 if k*b>12 else 0)),1.4,.06),k*b+.45)
    return o[:int(dur*SR)]
name=sys.argv[1]; d=OUT/name; v,_=sf.read(d/'voice.wav'); dur=len(v)/SR; T=json.loads((d/'t.json').read_text()); mu=T.get('music',name)
if isinstance(mu,str): m=bed(mu,dur)
else:   # long videos: [["syrup",0],["emu",30]] = this tune from this line on
    m=np.zeros(len(v)); at=[T['lines'][i][0]-.15 if i else 0 for _,i in mu]+[dur]
    for (kind,_),a,b in zip(mu,at,at[1:]):
        x=bed(kind,b-a); x*=env(len(x),.05,.5)/np.sqrt(np.mean(x**2)); i=int(a*SR); x=x[:len(m)-i]; m[i:i+len(x)]+=x
rms=lambda x:np.sqrt(np.mean(x**2)); m*=rms(v[np.abs(v)>.01])/rms(m)*10**(-17/20); m*=env(len(m),.02,.8)
sf.write(d/'mix.wav',np.stack([v+m]*2,1).astype('float32')*.8,SR)
ps=sorted(d.glob('v[0-9].mp4')); (d/'l.lst').write_text(''.join(f"file '{p}'\n" for p in ps))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',d/'l.lst','-i',d/'mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[2]],check=True)
