import re,json,subprocess,numpy as np
from natural import rd,wr,sr,VID,OUT
J=json.load(open('w/10t.json'));T=J['starts'];D=J['dur'];sfx=[.05,.3,2.0]+[T[1]+.25,T[1]+2.6,T[2]+.1,T[2]+1.3,T[2]+3.1,T[3]+1.3,T[3]+2.8,T[4]+.4,T[4]+1.1,T[5]+.6,T[5]+1,T[5]+3.6]
s=open(VID+'a6.py').read();s=re.sub(r'D=29',f'D={int(np.ceil(D))}',s).replace('(4,9.8,15.6,20.4,24.6)',str(tuple(T[1:])));s=re.sub(r'enumerate\(\[4\.5.*?\]\)',f'enumerate({[round(x,2) for x in sfx]})',s).replace('a6.wav','aw10.wav')
open(VID+'aw10.py','w').write(s);subprocess.run(['python3','aw10.py'],cwd=VID,check=True)
v=rd('w/10v.wav');L=round(D*sr);v=np.r_[v,np.zeros(max(0,L-len(v)))][:L];mu=rd(VID+'aw10.wav');mu=np.r_[mu,np.zeros(max(0,L-len(mu)))][:L]
act=(np.abs(v)>.015).astype(float);K=int(.4*sr);c=np.cumsum(np.r_[0,np.zeros(K),act,np.zeros(K)]);a=np.minimum(1,(c[2*K:]-c[:-2*K])[:L]/(2*K)*6);a=np.r_[a,np.zeros(L-len(a))]
y=v/np.sqrt((v[act>0]**2).mean())*.13+mu*(.38-.28*a);y[-sr//2:]*=np.linspace(1,0,sr//2);y=np.tanh(y*1.05);wr('w/10m.wav',y/abs(y).max()*.9)
subprocess.run(f'ffmpeg -v error -y -i ../real/bg.mp4 -framerate 30 -i {VID}q10/%04d.png -i w/10m.wav -filter_complex "[0][1]overlay,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -crf 18 -preset fast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 192k -t {D} -movflags +faststart {OUT}video-infinity-jangan-beli-dulu-suara.mp4',shell=True,check=True)
