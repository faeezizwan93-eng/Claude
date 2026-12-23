import numpy as np,wave
sr=44100;D=29;N=sr*D;m=np.zeros(N+sr*3);fx=m.copy();rng=np.random.default_rng(1)
def add(b,t,x,v):
    i=int(t*sr); 
    if i<len(b): x=x[:len(b)-i]; b[i:i+len(x)]+=x*v
def T(d): return np.arange(int(d*sr))/sr
f=lambda n:440*2**((n-69)/12)
def mar(n):
    t=T(.7);w=f(n)*2*np.pi*t;return (np.sin(w)*np.exp(-6*t)+.35*np.sin(3.93*w)*np.exp(-22*t))*np.minimum(1,t*400)
def bass(n):
    t=T(.45);w=f(n)*2*np.pi*t;return (np.sin(w)+.3*np.sin(2*w))*np.exp(-5*t)*np.minimum(1,t*200)
def pad(n,d):
    t=T(d);return np.sin(2*np.pi*f(n)*t)*np.sin(np.pi*t/d)
def kick():
    t=T(.25);return np.sin(2*np.pi*(50*t+9*(1-np.exp(-30*t))))*np.exp(-14*t)
def shk():
    t=T(.06);return np.diff(rng.standard_normal(len(t)+1))*np.exp(-60*t)
q=60/112;ch=[(48,[60,64,67,72]),(45,[57,60,64,69]),(41,[60,65,69,72]),(43,[59,62,67,71])];pat=[0,2,1,3,2,1,3,2]
b=0
while b*q<D-1.2:
    r,c=ch[int(b//4)%4];t=b*q
    if b%4==0:
        for n in c[:3]: add(m,t,pad(n,4*q),.05)
    for k in (0,.5):
        i=int((b%4+k)*2); add(m,t+k*q,mar(c[pat[i]]+12),.2 if i%2==0 else .13)
    if t>3:
        if b%2==0:add(m,t,kick(),.4)
        add(m,t+.5*q,shk(),.045)
        if b%4 in(0,2):add(m,t,bass(r),.26)
    b+=1
for n in(48,60,64,67,72,84):add(m,b*q,mar(n),.2)
def popx(p):
    t=T(.12);return np.sin(2*np.pi*(p*t+p*2*t*t))*np.exp(-28*t)*np.minimum(1,t*600)
def wh():
    t=T(.45);x=np.convolve(rng.standard_normal(len(t)),np.ones(14)/14,'same');return x*np.sin(np.pi*t/.45)**2
for t in(3.4,8.6,13.8,19.6,24.1):add(fx,t-.03,wh(),.5)
for i,t in enumerate([3.6,3.7,5.5,6.7,7.0,8.8,8.9,11.7,14,14.1,14.6,15.4,20.7,21.35,22,24.9,25.7]):add(fx,t+.05,popx(500+40*(i%6)),.3)
for i,n in enumerate((76,83)):add(fx,11.75+i*.09,mar(n+12),.2)
for k in(0,.16):
    t=T(.14);add(fx,16.62+k,np.sign(np.sin(2*np.pi*170*t))*np.exp(-9*t),.1)
x=(m+fx)[:N];x[-sr//2:]*=np.linspace(1,0,sr//2);x=np.tanh(x*1.3);x*=.85/abs(x).max()
w=wave.open('a2.wav','wb');w.setparams((1,2,sr,N,'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes())
