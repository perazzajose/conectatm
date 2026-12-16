# Tema original generado por código para el reel "guia-chuy" (96 bpm, groove de verano con
# acordes a contratiempo tipo reggae, marimba y bajo, 21,6 s). Sin derechos de terceros.
# Uso: python3 generar.py tema.wav
import numpy as np, sys
from scipy.io import wavfile
from scipy.signal import butter, lfilter
sr=44100; bpm=96; beat=60/bpm; dur=21.6
n=int(sr*dur); rng=np.random.default_rng(91)
f=lambda m:440*2**((m-69)/12)
def add(b,t,s,g=1.0):
    i=int(t*sr)
    if 0<=i<n: s=s[:n-i]; b[i:i+len(s)]+=s*g
lp=lambda x,fc: lfilter(*butter(2,fc/(sr/2)),x)
# D  A  Bm  G  (luminoso, de playa)
prog=[(38,[62,66,69]),(33,[61,64,69]),(35,[62,66,71]),(31,[62,67,71])]
bar=4*beat; BASE=2.6; FIN=17.6
skank=np.zeros(n); mar=np.zeros(n); bass=np.zeros(n); kick=np.zeros(n); rim=np.zeros(n); shk=np.zeros(n)
# melodía de marimba (pentatónica de Re), una frase por compás
frases=[[74,76,78,81,78,76],[73,76,81,76,73,71],[74,78,83,81,78,74],[71,74,79,78,76,74]]
for b in range(int(dur/bar)+2):
    root,ch=prog[b%4]; t0=b*bar
    # acordes a contratiempo (en el "y" de cada tiempo), cortos como guitarra rasgueada
    for i in range(4):
        l=0.16; x=np.arange(int(l*sr))/sr
        s=sum(np.sign(np.sin(2*np.pi*f(m)*x))*0.25+np.sin(2*np.pi*f(m)*x) for m in ch)*np.exp(-x/0.05)
        add(skank,t0+i*beat+beat/2,s,0.045 if t0<BASE-1e-6 else 0.06)
    # marimba
    for i,m in enumerate(frases[b%4]):
        l=0.45; x=np.arange(int(l*sr))/sr
        s=(np.sin(2*np.pi*f(m)*x)+0.35*np.sin(2*np.pi*f(m)*4*x)*np.exp(-x/0.02))*np.exp(-x/0.16)
        t=t0+[0,0.75,1.5,2,2.75,3.5][i]*beat
        add(mar,t,s,0.11 if t0>=BASE-1e-6 else 0.07)
    if BASE-1e-6<=t0<FIN-1e-6:
        # bajo: raíz en 1 y 3, quinta en el "y" del 2
        for t,m,g in [(0,root,0.42),(1.5,root+7,0.3),(2,root,0.38),(3.5,root+12,0.25)]:
            x=np.arange(int(0.35*sr))/sr
            s=(np.sin(2*np.pi*f(m-12)*x)+0.3*np.sin(2*np.pi*f(m)*x))*np.exp(-x/0.22)
            add(bass,t0+t*beat,s,g)
        # bombo en 1 y 3 ("one drop" suavizado), rim en 2 y 4
        for i in range(4):
            if i%2==0:
                x=np.arange(int(0.3*sr))/sr
                k=np.sin(2*np.pi*(48*x+70*0.03*(1-np.exp(-x/0.03))))*np.exp(-x/0.13)
                add(kick,t0+i*beat,k,0.55)
            else:
                r=rng.standard_normal(int(0.06*sr))*np.exp(-np.arange(int(0.06*sr))/sr/0.012)
                add(rim,t0+i*beat,r,0.25)
        for i in range(16):
            h=rng.standard_normal(int(0.04*sr))*np.exp(-np.arange(int(0.04*sr))/sr/0.01)
            add(shk,t0+i*beat/4,h,0.05 if i%2 else 0.03)
# golpe final en el cierre
x=np.arange(int(2.5*sr))/sr
add(bass,FIN,np.sin(2*np.pi*f(26)*x)*np.exp(-x/0.9)*0.6+np.sin(2*np.pi*55*x)*np.exp(-x/0.25)*0.5,0.6)
rim=lfilter(*butter(2,[1200/(sr/2),7000/(sr/2)],'band'),rim); shk=lfilter(*butter(2,8000/(sr/2),'high'),shk)
skank=lp(skank,3000); mar=lp(mar,6000)
d=int(0.75*beat*sr); ec=np.zeros(n); ec[d:]=mar[:-d]*0.3
mono=bass+kick+rim
mix=np.stack([mono+skank+mar+0.4*ec+shk*1.1, mono+0.85*skank+0.8*mar+ec+shk*0.8],1)
fade=np.ones(n); fo=int(1.4*sr); fade[-fo:]=np.linspace(1,0,fo)**1.5; fade[:int(.05*sr)]=np.linspace(0,1,int(.05*sr))
mix*=fade[:,None]; mix=np.tanh(mix*1.1); mix/=np.abs(mix).max()/0.89
wavfile.write(sys.argv[1],sr,(mix*32767).astype(np.int16))
