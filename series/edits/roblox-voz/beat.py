# Base lofi original (sintetizada) para fondo: Am–F–C–G, 85 BPM.
import numpy as np, wave
SR=44100; DUR=43; N=SR*DUR; rng=np.random.default_rng(3)
L=np.zeros(N); bpm=85; b=60/bpm
def put(x,t,g=1.):
    i=int(t*SR); x=x[:max(0,N-i)]; L[i:i+len(x)]+=x*g
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def kick(): n=int(.35*SR); t=np.arange(n)/SR; f=50+90*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.12)
def snare(): n=int(.25*SR); return (rng.standard_normal(n)*.6+np.sin(2*np.pi*190*np.arange(n)/SR)*.4)*env(n,.001,.07)
def hat(): n=int(.06*SR); x=rng.standard_normal(n); x=np.diff(x,prepend=0); return x*env(n,.001,.015)
def hz(m): return 440*2**((m-69)/12)
def pad(ms,dur):
    n=int(dur*SR); t=np.arange(n)/SR; x=sum(np.sin(2*np.pi*hz(m)*t+np.sin(2*np.pi*hz(m)*1.001*t)*.3) for m in ms)/len(ms)
    e=np.minimum(t/.3,1)*np.minimum((dur-t)/.4,1).clip(0,1); return x*e
def keys(m,dur):
    n=int(dur*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*hz(m)*t)+.3*np.sin(4*np.pi*hz(m)*t))*env(n,.005,.5)
ch=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
bar=4*b; t=0; k=0
while t<DUR:
    c=ch[k%4]; put(pad(c,bar),t,.12); put(keys(c[0]-12,bar*.9),t,.18)
    for j,m in enumerate([c[2]+12,c[1]+12,c[0]+12,c[1]+12,c[2]+12,c[0]+24,c[1]+12,c[2]+12]): put(keys(m,b*.6),t+j*b/2,.07)
    for s in range(4):
        if s in (0,2): put(kick(),t+s*b,.8)
        if s==2: put(kick(),t+s*b+b*.75,.45)
        if s in (1,3): put(snare(),t+s*b,.35)
        for h in range(2): put(hat(),t+s*b+h*b/2+(0.02 if h else 0),.12)
    t+=bar; k+=1
L=np.convolve(L,np.ones(8)/8,'same')  # suaviza (lofi)
L*=np.minimum(1,(DUR-np.arange(N)/SR)/2).clip(0,1)
L/=np.abs(L).max()*1.12
w=wave.open('beat.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((L*32767).astype(np.int16).tobytes()); w.close()
