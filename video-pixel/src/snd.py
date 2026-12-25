import numpy as np,wave
from pix import C,GRW
R=44100;D=29;N=R*D;t=np.arange(N)/R;o=np.zeros(N);g=np.random.default_rng(3)
sq=lambda f,n,d=.5:np.where((np.arange(n)*f/R)%1<d,1.,-1.)
tr=lambda f,n:2*np.abs(2*((np.arange(n)*f/R)%1)-1)-1
def add(s,a,v):
    i=int(s*R);a=a[:N-i];o[i:i+len(a)]+=a*v
nt=lambda m:440*2**((m-69)/12)
b=60/112/2;prog=[45,45,41,43]
for k in range(int(D/b)):
    s=k*b;calm=3<=s<6.6 or 19.6<=s<26;root=prog[(k//16)%4]+(3 if calm else 0);n=int(b*R*.9);e=np.exp(-np.arange(n)/R*7)
    if k%2==0 or not calm:add(s,tr(nt(root+(12 if k%4==3 else 0)),n)*e,.16)
    a=[0,7,12,15,12,7,10,7][k%8]+(0 if not calm else 0)
    if k%2==0 or k%8==5:add(s,sq(nt(root+24+a),n,.25)*e*np.exp(-np.arange(n)/R*5),.035)
    if not calm and k%4==2:add(s,g.normal(size=2600)*np.exp(-np.arange(2600)/500),.045)
    if k%4==0:m=5000;x=np.arange(m)/R;add(s,np.sin(2*np.pi*(45*x+6*(1-np.exp(-x*30))))*np.exp(-x*24),.2 if not calm else .09)
for s in GRW:   # stomach growl: low, wobbling pulses through a moving resonance
    n=int(1.15*R);x=np.arange(n)/R;f=62+22*np.sin(2*np.pi*1.7*x+1)+14*np.sin(2*np.pi*5.3*x);ph=np.cumsum(f)/R
    s0=np.sin(2*np.pi*ph)+.6*np.sin(4*np.pi*ph+1)+.45*np.sin(6*np.pi*ph)+.3*np.sin(10*np.pi*ph);am=(.45+.55*np.abs(np.sin(2*np.pi*(9+4*np.sin(3*x))*x)))*np.sin(np.pi*x/1.15)**.6
    add(s,np.tanh(1.6*s0*am),.24)
for c in C:
    k=0
    for q in ''.join(c[4]):
        s=c[5]+k/24;k+=1
        if s>=0 and q!=' ' and k%2:add(s,sq(1250+(k*37)%180,500)*np.linspace(1,0,500),.03)
    if c[0]:n=int(.18*R);add(c[0],sq(np.linspace(300,900,n),n)*np.linspace(1,0,n),.04)
for i,m in enumerate([72,76,79,84]):n=9000;add(20.3+i*.09,sq(nt(m),n,.25)*np.exp(-np.arange(n)/2500),.07)
for i in range(4):n=2500;add(18.7+i*.35,np.sin(2*np.pi*np.cumsum(np.linspace(700,250,n))/R)*np.linspace(1,0,n),.12)
o=np.tanh(o*1.5);o*=.85/np.abs(o).max();f=int(.03*R);o[-f:]*=np.linspace(1,0,f)
w=wave.open('a.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
