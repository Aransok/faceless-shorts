"""python -m stickman.voice scenes/x.json : script -> voice, word times, mouth shapes. All offline and free."""
import json,os,re,subprocess,sys
from pathlib import Path
import numpy as np, soundfile as sf
from stickman.engine import OUT
M=Path(os.environ.get('STICKMAN_MODELS',Path(__file__).resolve().parent/'models')); SR=48000
import sherpa_onnx
m=str(M/'sherpa-onnx-zipformer-small-en-2023-06-26')+'/'
rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=m+'encoder-epoch-99-avg-1.onnx',decoder=m+'decoder-epoch-99-avg-1.onnx',joiner=m+'joiner-epoch-99-avg-1.onnx',tokens=m+'tokens.txt')
def heard(a,sr):
    s=rec.create_stream(); s.accept_waveform(sr,a); rec.decode_stream(s)
    out=[]
    for t,ts in zip(s.result.tokens,s.result.timestamps):
        if t.startswith(' ') or t.startswith('▁') or not out: out.append([t.strip(' ▁').lower(),ts])
        else: out[-1][0]+=t.lower()
    return out
def align(words,h,dur):
    import difflib
    n=[re.sub(r"[^a-z0-9']",'',w.lower()) for w in words]; hh=[x[0] for x in h]
    st=[None]*len(n)
    for b in difflib.SequenceMatcher(None,n,hh,autojunk=False).get_matching_blocks():
        for i in range(b.size): st[b.a+i]=h[b.b+i][1]
    if st[0] is None: st[0]=0.
    i=0
    while i<len(st):
        if st[i] is None:
            j=i
            while j<len(st) and st[j] is None: j+=1
            e=st[j] if j<len(st) else dur-.1
            L=[len(x) for x in n[i-1:j]]; c=np.cumsum(L)/sum(L)
            for k in range(i,j): st[k]=st[i-1]+(e-st[i-1])*c[k-i]
            i=j
        i+=1
    return st, sum(1 for x in n if x in hh)/len(n)
def main(names):
    takes=os.environ.get('STICKMAN_TAKES')   # folder with one ready recording per line (0.wav, 1.wav ...) from the voice-lab workflow
    if not takes and os.environ.get('TTS_BACKEND')!='edge_tts':
        from kokoro_onnx import Kokoro
        K=Kokoro(str(M/'kokoro-v1.0.onnx'),str(M/'voices-v1.0.bin'))
    def say(l,c,d):
        if os.environ.get('TTS_BACKEND')=='edge_tts':   # Andrew, same voice as the daily pipeline
            import asyncio,edge_tts
            mp3=d/'line.mp3'; asyncio.run(edge_tts.Communicate(l,os.environ.get('EDGE_TTS_VOICE','en-US-AndrewMultilingualNeural'),rate='+10%').save(str(mp3)))
            subprocess.run(['ffmpeg','-v','error','-y','-i',mp3,'-ac','1','-ar','24000',d/'line.wav'],check=True); return sf.read(d/'line.wav',dtype='float32')
        return K.create(l,voice=c['voice'],speed=c['speed'],lang='en-gb' if c['voice'][0]=='b' else 'en-us')
    for f in names:
        c=json.loads(Path(f).read_text()); name=c['name']; d=OUT/name; d.mkdir(parents=True,exist_ok=True)
        t=.12; buf=[np.zeros(int(t*SR),'float32')]; words=[];lines=[];mouth=[]
        for i,l in enumerate(c['lines']):
            if takes:
                a,sr=sf.read(Path(takes)/f'{i}.wav',dtype='float32'); a=a*min(.085/np.sqrt(np.mean(a[np.abs(a)>.01]**2)),.95/np.abs(a).max())   # every line equally loud
            else: a,sr=say(l,c,d)
            nz=np.where(np.abs(a)>.01)[0]; a=a[max(0,nz[0]-int(.03*sr)):nz[-1]+int(.08*sr)]
            r=d/f'{i}.wav'; sf.write(r,a,sr)
            f=f"aresample={SR}" if c['pitch']==1 else f"asetrate={int(sr*c['pitch'])},aresample={SR},atempo={1/c['pitch']**.75:.4f}"
            o=d/f'{i}p.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',r,'-af',f,o],check=True)
            a,_=sf.read(o,dtype='float32'); dur=len(a)/SR
            (d/'l.txt').write_text(l)
            q=json.loads(subprocess.run([M/'Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb','-q','-f','json','-d',d/'l.txt',o],capture_output=True,text=True,check=True).stdout)
            W=l.split(); st,ok=align(W,heard(a,SR),dur)
            if ok<.8: print(name,i,'match',round(ok,2),' '.join(x[0] for x in heard(a,SR)))
            for k,w in enumerate(W): words.append(dict(w=w,s=round(t+st[k],3),e=round(t+(st[k+1] if k+1<len(W) else dur),3),line=i))
            mouth+=[[round(t+x['start'],3),x['value']] for x in q['mouthCues']]
            lines.append([round(t,3),round(t+dur,3)])
            buf+=[a,np.zeros(int(c['gap']*SR),'float32')]; t+=dur+c['gap']; mouth.append([round(t-c['gap'],3),'X'])
        buf.append(np.zeros(int(c.get('tail',.75)*SR),'float32'))   # a breath after the last word, so the ending does not feel cut
        a=np.concatenate(buf); sf.write(d/'voice.wav',a,SR)
        json.dump(dict(shots=c.get('shots'),music=c.get('music',name),dur=len(a)/SR,lines=lines,words=words,mouth=mouth),open(d/'t.json','w'))
        print(name,round(len(a)/SR,2),lines)
if __name__=='__main__': main(sys.argv[1:])
