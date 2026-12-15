# Tema original generado por código para el reel "estudiar-2027" (112 bpm, pop luminoso con arpegios, 21,4 s).
# Sin derechos de terceros. Uso: python3 generar.py tema.wav
import numpy as np, sys
from scipy.io import wavfile
from scipy.signal import butter, lfilter
sr=44100; bpm=112; beat=60/bpm; dur=21.4
n=int(sr*dur); rng=np.random.default_rng(27)
f=lambda m:440*2**((m-69)/12)
def add(b,t,s,g=1.0):
    i=int(t*sr)
    if 0<=i<n: s=s[:n-i]; b[i:i+len(s)]+=s*g
lp=lambda x,fc: lfilter(*butter(2,fc/(sr/2)),x)
# C  G  Am  F
prog=[(48,[60,64,67,72]),(43,[59,62,67,71]),(45,[60,64,69,72]),(41,[60,65,69,72])]
bar=4*beat; BASE=2.4; FIN=17.6
pad=np.zeros(n); arp=np.zeros(n); bass=np.zeros(n); kick=np.zeros(n); clap=np.zeros(n); hat=np.zeros(n)
for b in range(int(dur/bar)+2):
    root,ch=prog[b%4]; t0=b*bar
    L=int(bar*sr); x=np.arange(L)/sr; e=np.minimum(x/0.2,1)*np.minimum((bar-x)/0.2,1)
    for m in ch[:3]:
        s=np.sign(np.sin(2*np.pi*f(m)*x))*0.3+np.sin(2*np.pi*f(m)*x)
        add(pad,t0,s*e,0.05)
    # arpegio de corcheas (pluck)
    seq=ch+[ch[2]+12,ch[1]+12,ch[2],ch[1]]
    for i,m in enumerate(seq):
        l=0.3; x2=np.arange(int(l*sr))/sr
        s=(np.sin(2*np.pi*f(m+12)*x2)+0.4*np.sin(2*np.pi*f(m+24)*x2))*np.exp(-x2/0.09)
        add(arp,t0+i*beat/2,s,0.09 if t0>=BASE-1e-6 else 0.06)
    if BASE-1e-6<=t0<FIN-1e-6:
        for i in range(8):
            l=0.25; x3=np.arange(int(l*sr))/sr
            s=(np.sin(2*np.pi*f(root-12)*x3)+0.25*np.sin(2*np.pi*f(root)*x3))*np.exp(-x3/0.18)
            add(bass,t0+i*beat/2,s,0.28 if i%2 else 0.34)
        for i in range(4):
            x4=np.arange(int(0.3*sr))/sr
            k=np.sin(2*np.pi*(45*x4+80*0.035*(1-np.exp(-x4/0.035))))*np.exp(-x4/0.12)
            add(kick,t0+i*beat,k,0.6)
            if i%2:
                c=rng.standard_normal(int(0.12*sr))*np.exp(-np.arange(int(0.12*sr))/sr/0.035)
                add(clap,t0+i*beat,c,0.22)
        for i in range(8):
            h=rng.standard_normal(int(0.05*sr))*np.exp(-np.arange(int(0.05*sr))/sr/0.012)
            add(hat,t0+i*beat/2+beat/4,h,0.06)
x=np.arange(int(2.5*sr))/sr
add(bass,FIN,np.sin(2*np.pi*f(36)*x)*np.exp(-x/0.9)*0.6+np.sin(2*np.pi*55*x)*np.exp(-x/0.25)*0.5,0.6)
clap=lfilter(*butter(2,[900/(sr/2),6000/(sr/2)],'band'),clap); hat=lfilter(*butter(2,7500/(sr/2),'high'),hat)
pad=lp(pad,2200); arp=lp(arp,5000)
d=int(0.75*beat*sr); ec=np.zeros(n); ec[d:]=arp[:-d]*0.3
mono=pad+bass+kick+clap*0.9
mix=np.stack([mono+arp+0.4*ec+hat*1.1, mono+0.8*arp+ec+hat*0.8],1)
fade=np.ones(n); fo=int(1.4*sr); fade[-fo:]=np.linspace(1,0,fo)**1.5; fade[:int(.05*sr)]=np.linspace(0,1,int(.05*sr))
mix*=fade[:,None]; mix=np.tanh(mix*1.1); mix/=np.abs(mix).max()/0.89
wavfile.write(sys.argv[1],sr,(mix*32767).astype(np.int16))
