# Tema original generado por código para el reel "glosario-vecino" (108 bpm, pop liviano con
# pizzicato, campanitas y palmas, 21,6 s). Sin derechos de terceros.
# Uso: python3 generar.py tema.wav
import numpy as np, sys
from scipy.io import wavfile
from scipy.signal import butter, lfilter
sr=44100; bpm=108; beat=60/bpm; dur=21.6
n=int(sr*dur); rng=np.random.default_rng(27)
f=lambda m:440*2**((m-69)/12)
def add(b,t,s,g=1.0):
    i=int(t*sr)
    if 0<=i<n: s=s[:n-i]; b[i:i+len(s)]+=s*g
lp=lambda x,fc: lfilter(*butter(2,fc/(sr/2)),x)
# F  C  Dm  Bb (curioso y amable)
prog=[(41,[65,69,72]),(36,[64,67,72]),(38,[62,65,69]),(34,[62,65,70])]
bar=4*beat; BASE=2.6; FIN=17.4
piz=np.zeros(n); bell=np.zeros(n); bass=np.zeros(n); kick=np.zeros(n); clap=np.zeros(n); hat=np.zeros(n)
frases=[[77,76,72,74],[76,72,79,76],[74,77,81,77],[74,70,72,74]]
for b in range(int(dur/bar)+2):
    root,ch=prog[b%4]; t0=b*bar
    # pizzicato: acorde partido en corcheas
    for i in range(8):
        m=ch[[0,1,2,1][i%4]]; x=np.arange(int(0.2*sr))/sr
        s=(np.sin(2*np.pi*f(m)*x)+0.4*np.sin(2*np.pi*f(m)*2*x))*np.exp(-x/0.045)
        add(piz,t0+i*beat/2,s,0.05 if t0<BASE-1e-6 else 0.075)
    # campanitas: una pregunta por compás
    for i,m in enumerate(frases[b%4]):
        x=np.arange(int(0.6*sr))/sr
        s=(np.sin(2*np.pi*f(m+12)*x)+0.3*np.sin(2*np.pi*f(m+12)*3.01*x)*np.exp(-x/0.05))*np.exp(-x/0.22)
        add(bell,t0+[0,1,1.5,2.5][i]*beat,s,0.05 if t0<BASE-1e-6 else 0.07)
    if BASE-1e-6<=t0<FIN-1e-6:
        for t,m,g in [(0,root,0.42),(1.5,root,0.25),(2,root+7,0.32),(3,root+12,0.22)]:
            x=np.arange(int(0.32*sr))/sr
            s=(np.sin(2*np.pi*f(m-12)*x)+0.25*np.sin(2*np.pi*f(m)*x))*np.exp(-x/0.2)
            add(bass,t0+t*beat,s,g)
        for i in range(4):
            x=np.arange(int(0.3*sr))/sr
            if i in (0,2):
                k=np.sin(2*np.pi*(50*x+80*0.03*(1-np.exp(-x/0.03))))*np.exp(-x/0.12)
                add(kick,t0+i*beat,k,0.55)
            else:
                c=rng.standard_normal(int(0.09*sr))*np.exp(-np.arange(int(0.09*sr))/sr/0.02)
                add(clap,t0+i*beat,c,0.22)
        for i in range(8):
            h=rng.standard_normal(int(0.035*sr))*np.exp(-np.arange(int(0.035*sr))/sr/0.008)
            add(hat,t0+i*beat/2,h,0.045 if i%2 else 0.025)
x=np.arange(int(2.5*sr))/sr
add(bass,FIN,np.sin(2*np.pi*f(29)*x)*np.exp(-x/0.9)*0.6+np.sin(2*np.pi*58*x)*np.exp(-x/0.25)*0.5,0.6)
clap=lfilter(*butter(2,[900/(sr/2),6000/(sr/2)],'band'),clap); hat=lfilter(*butter(2,8000/(sr/2),'high'),hat)
piz=lp(piz,4000); bell=lp(bell,7000)
d=int(0.75*beat*sr); ec=np.zeros(n); ec[d:]=bell[:-d]*0.3
mono=bass+kick+clap
mix=np.stack([mono+piz+bell+0.4*ec+hat*1.1, mono+0.85*piz+0.8*bell+ec+hat*0.8],1)
fade=np.ones(n); fo=int(1.4*sr); fade[-fo:]=np.linspace(1,0,fo)**1.5; fade[:int(.05*sr)]=np.linspace(0,1,int(.05*sr))
mix*=fade[:,None]; mix=np.tanh(mix*1.1); mix/=np.abs(mix).max()/0.89
wavfile.write(sys.argv[1],sr,(mix*32767).astype(np.int16))
