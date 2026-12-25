import numpy as np,json,wave,sys
from vids import V
R=44100
def go(k,vi):
    J=json.load(open(f's5/{k}s.json'));st,D=J['st'],J['D'];N=round(D*R);o=np.zeros(N);fx=np.zeros(N);g=np.random.default_rng(vi)
    sq=lambda f,n,d=.5:np.where((np.arange(n)*f/R)%1<d,1.,-1.)
    tr=lambda f,n:2*np.abs(2*((np.arange(n)*f/R)%1)-1)-1
    def add(b,s,a,v):
        i=int(s*R);a=a[:max(0,N-i)];b[i:i+len(a)]+=a*v
    nt=lambda m:440*2**((m-69)/12);sc=V[k][1];tr0=[0,-2,3,2,5][vi];b=60/[112,96,118,122,108][vi]/2
    at=lambda s:max(i for i,x in enumerate(st[:-1]) if x<=s+1e-6)
    for q in range(int(D/b)):
        s=q*b;hot=max(sc[at(s)][2:4])>.55 and vi<3;root=[45,45,41,43][(q//16)%4]+tr0+(0 if hot else 3);n=int(b*R*.9);e=np.exp(-np.arange(n)/R*7)
        add(o,s,tr(nt(root+(12 if q%4==3 else 0)),n)*e,.16)
        a=([0,7,12,15,12,7,10,7] if hot else [0,4,7,12,7,4,9,7])[q%8]
        if q%2==0 or q%8==5:add(o,s,sq(nt(root+24+a),n,.25)*np.exp(-np.arange(n)/R*12),.035)
        if q%4==2:add(o,s,g.normal(size=2600)*np.exp(-np.arange(2600)/500),.04)
        if q%4==0:x=np.arange(5000)/R;add(o,s,np.sin(2*np.pi*(45*x+6*(1-np.exp(-x*30))))*np.exp(-x*24),.18)
    def growl(s,f0=62,L=1.1):
        n=int(L*R);x=np.arange(n)/R;f=f0+.35*f0*np.sin(2*np.pi*1.7*x+1)+.22*f0*np.sin(2*np.pi*5.3*x);ph=np.cumsum(f)/R;s0=np.sin(2*np.pi*ph)+.6*np.sin(4*np.pi*ph+1)+.45*np.sin(6*np.pi*ph)+.3*np.sin(10*np.pi*ph);add(fx,s,np.tanh(1.6*s0*(.45+.55*abs(np.sin(2*np.pi*9*x)))*np.sin(np.pi*x/L)**.6),.17)
    def burp(s):
        n=int(.75*R);x=np.arange(n)/R;ph=np.cumsum(105-55*x/.75+8*np.sin(2*np.pi*23*x))/R;w=2*(ph%1)-1;c=np.convolve(w,np.ones(60)/60,'same');add(fx,s,c*np.minimum(1,x*30)*(1-x/.75)**.6,.42)
    def snore(s):
        n=int(1.1*R);x=np.arange(n)/R;c=np.convolve(g.normal(size=n),np.ones(90)/90,'same')*(.4+.6*(np.sin(2*np.pi*38*x)>0));add(fx,s,c*np.sin(np.pi*x/1.1)**2,1.0)
    def pop_(s,f=900):n=1800;add(fx,s,np.sin(2*np.pi*np.cumsum(np.linspace(f*.5,f,n))/R)*np.linspace(1,0,n),.12)
    for i,(c,*_) in enumerate(sc):
        s=st[i];n=int(.18*R)
        if i:add(fx,s,sq(np.linspace(300,900,n),n)*np.linspace(1,0,n),.035)
        if c in('p1','p4','p5','p8'):growl(s+(.1 if c in('p1','p8') else 1.6 if c=='p5' else st[i+1]-s-1.3))
        if c=='p3':growl(s+1.2,52)
        if c in('n4','n7'):snore(s+.2);snore(s+1.6)
        if c=='s5':burp(st[i+1]-1.35)
        if c=='s8':burp(s+.1)
        if c in('s2','s3','s4','p6'):[pop_(s+.4+j*.4,600+j*110) for j in range(5)]
        if c=='k3':[pop_(w[1]-.08,600+j*90) for j,w in enumerate(J['W'][i][:6])]
        if c in('k2','i2','i4','i6','k4'):[pop_(s+.5+j*.35,700+j*120) for j in range(4)]
    v=np.load(f's5/{k}.npy')[:N];v=np.r_[v,np.zeros(N-len(v))];act=(abs(v)>.015).astype(float);K=int(.4*R);c=np.cumsum(np.r_[np.zeros(K+1),act,np.zeros(K)]);a=np.minimum(1,(c[2*K:]-c[:-2*K])[:N]/(2*K)*6);a=np.r_[a,np.zeros(N-len(a))]
    y=v/np.sqrt((v[act>0]**2).mean())*.14+o*(.42-.26*a)+fx*(.8-.35*a);y[-R//4:]*=np.linspace(1,0,R//4);y=np.tanh(y*1.05);y*=.9/abs(y).max();w=wave.open(f's5/{k}.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((y*32767).astype('<i2').tobytes())
for i,k in enumerate(V):go(k,i)
