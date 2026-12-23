import json,base64,subprocess,wave,numpy as np
exec(open('sp2.py').read().split("d,x=load")[0])
_,a=load('lama4/6.json','id/A');d,b=load('lama4/6_B_asal.json','id/B')
W=a[int(10.585*sr):int(11.262*sr)].copy();A=d['alignment'];rms=lambda q:np.sqrt((q[np.abs(q)>.02]**2).mean())
F=int(.006*sr)
for s,e in ((10.385,11.085),(1.545,2.31)):
    i,j=int(s*sr),int(e*sr);w=W*rms(b[i:j])/rms(W);w[:F]*=np.linspace(0,1,F);w[-F:]*=np.linspace(1,0,F)
    L=b[:i].copy();R=b[j:].copy();L[-F:]*=np.linspace(1,0,F);R[:F]*=np.linspace(0,1,F);b=np.r_[L,w,R];dl=(len(w)-(j-i))/sr
    for k in('character_start_times_seconds','character_end_times_seconds'): A[k]=[t+dl if t>=e else min(t,s+len(w)/sr) for t in A[k]]
    print('shift',round(dl,3))
w=wave.open('id/new.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(b,-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i id/new.wav -b:a 192k id/new.mp3',shell=True)
d['audio_base64']=base64.b64encode(open('id/new.mp3','rb').read()).decode();json.dump(d,open('n/6.json','w'))
subprocess.run("ffmpeg -v error -y -i id/new.wav -af \"aselect='between(t,0,3.2)+between(t,9.9,12.6)',asetpts=N/SR/TB\" -b:a 128k ../sebutan-prebiotik-baru.mp3",shell=True)
