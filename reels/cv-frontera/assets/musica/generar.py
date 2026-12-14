# Tema original generado por código para el reel "cv-frontera" (100 bpm, aire de bossa, 22,8 s).
# Sin derechos de terceros. Uso: python3 generar.py tema.wav
import numpy as np, sys
from scipy.io import wavfile
from scipy.signal import butter, lfilter
sr=44100; bpm=100; beat=60/bpm; dur=22.8
n=int(sr*dur); rng=np.random.default_rng(11)
def f(m): return 440*2**((m-69)/12)
def env(l,a=0.005,d=0.25):
    x=np.arange(int(l*sr))/sr; return np.minimum(x/a,1)*np.exp(-x/d)
def add(buf,st,sig,g=1.0):
    i=int(st*sr)
    if i>=n or i<0: return
    sig=sig[:n-i]; buf[i:i+len(sig)]+=sig*g
lp=lambda x,fc: lfilter(*butter(2,fc/(sr/2)),x)
# Am7  D7  Gmaj7  Cmaj7 (bajo, acorde)
prog=[(45,[60,64,67,69]),(50,[60,62,66,69]),(43,[59,62,66,67]),(48,[59,60,64,67])]
bar=4*beat; BASE=2.4; FIN=19.2
pad=np.zeros(n); keys=np.zeros(n); bass=np.zeros(n); kick=np.zeros(n); rim=np.zeros(n); shk=np.zeros(n)
for b in range(int(np.ceil(dur/bar))+1):
    root,ch=prog[b%4]; t0=b*bar
    L=int(bar*sr); x=np.arange(L)/sr; e=np.minimum(x/0.3,1)*np.minimum((bar-x)/0.3,1)
    for m in ch:
        s=sum(np.sin(2*np.pi*f(m)*k*x+rng.uniform(0,6))/k**1.8 for k in (1,2,3))
        add(pad,t0,s*e,0.07)
    # comping de piano eléctrico sincopado (bossa)
    for off in (0, 1.5*beat, 2.5*beat, 3.5*beat):
        l=0.35; x2=np.arange(int(l*sr))/sr
        s=sum(np.sin(2*np.pi*f(m+12)*x2)*(1+0.3*np.sin(2*np.pi*5*x2)) for m in ch)*env(l,0.004,0.14)
        add(keys,t0+off,s,0.07)
    if t0+1e-6>=BASE and t0<FIN-1e-6:
        # bajo bossa: raíz en 1, quinta en el "y" del 2, raíz en 3, quinta en el "y" del 4
        for off,m in [(0,root),(1.5*beat,root+7),(2*beat,root),(3.5*beat,root+7)]:
            l=0.45; x4=np.arange(int(l*sr))/sr
            s=(np.sin(2*np.pi*f(m-12)*x4)+0.3*np.sin(2*np.pi*f(m)*x4))*env(l,0.008,0.3)
            add(bass,t0+off,s,0.32)
        for i in range(4):
            x3=np.arange(int(0.28*sr))/sr
            k=np.sin(2*np.pi*(48*x3+62*0.03*(1-np.exp(-x3/0.03))))*np.exp(-x3/0.1)
            add(kick,t0+i*beat,k,0.55 if i%2==0 else 0.35)
        # rim con clave de bossa
        for off in (0,0.75,1.5,2.5,3.25):
            c=rng.standard_normal(int(0.04*sr))*np.exp(-np.arange(int(0.04*sr))/sr/0.006)
            add(rim,t0+off*beat,c,0.16)
        for i in range(8):
            s=rng.standard_normal(int(0.07*sr))*np.exp(-np.arange(int(0.07*sr))/sr/0.02)
            add(shk,t0+i*beat/2,s,0.05 if i%2 else 0.03)
# golpe final cuando entra el cierre
x=np.arange(int(2.5*sr))/sr
hit=np.sin(2*np.pi*f(45-12)*x)*np.exp(-x/0.9)*0.5+np.sin(2*np.pi*(55*x))*np.exp(-x/0.25)*0.5
add(bass,FIN,hit,0.6)
rim=lfilter(*butter(2,[1500/(sr/2),7000/(sr/2)],'band'),rim)
shk=lfilter(*butter(2,7000/(sr/2),'high'),shk)
pad=lp(pad,1800); keys=lp(keys,3500)
d=int(0.75*beat*sr); echo=np.zeros(n); echo[d:]=keys[:-d]*0.35
mono=pad+bass+kick
Lc=mono+keys+0.5*echo+rim*0.9+shk*1.1; Rc=mono+0.85*keys+echo+rim*0.7+shk*0.8
mix=np.stack([Lc,Rc],1)
fade=np.ones(n); fo=int(1.4*sr); fade[-fo:]=np.linspace(1,0,fo)**1.5; fi=int(0.05*sr); fade[:fi]=np.linspace(0,1,fi)
mix*=fade[:,None]; mix=np.tanh(mix*1.1); mix/=np.abs(mix).max()/0.89
wavfile.write(sys.argv[1], sr, (mix*32767).astype(np.int16))
