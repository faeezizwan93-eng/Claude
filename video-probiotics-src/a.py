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
for t in(3.2,8,10.2,13,21,25):add(fx,t-.03,wh(),.5)
for i,t in enumerate([4.6,5.6,6.6,8.3,8.7]+[10.8+i*.16 for i in range(6)]+[14.9+i*.22 for i in range(6)]+[16.5,18.2,19.1,25.9,26.3]):add(fx,t+.05,popx(500+40*(i%6)),.3)
for i in range(0,30,2):add(fx,21.75+i*.055,popx(700+18*i),.13)
for i,n in enumerate((72,76,79,84)):add(fx,13.25+i*.07,mar(n+12),.16)
x=(m+fx)[:N];x[-sr//2:]*=np.linspace(1,0,sr//2);x=np.tanh(x*1.3);x*=.85/abs(x).max()
w=wave.open('a.wav','wb');w.setparams((1,2,sr,N,'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes())
