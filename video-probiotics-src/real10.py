import subprocess
R='../real/'
# (clip, start, seconds on screen, speed)
E=[('kotak',14.55,1.9,1),('botol',11.2,1.78,1),('botol',30.3,2.52,1),('kotak',2.3,2.54,.5),('kotak',7.3,2.46,.5),('botol',1.5,2.89,.5),('botol',21.2,2.31,1),('botol',23.4,1.99,1),('botol',9.5,2.61,.5),('kotak',4.0,2.58,.5),('kotak',13.5,3.4,1),('botol',30.3,3.02,.5)]
f=[];n=0;t=0
for i,(c,a,d,v) in enumerate(E):
    t+=d;k=round(t*30)-n;n+=k
    f.append(f"[{0 if c=='botol' else 1}:v]trim={a}:{a+d*v+.2},setpts=(PTS-STARTPTS)/{v},fps=30,trim=end_frame={k},setpts=PTS-STARTPTS,scale=1080:1938:flags=lanczos,crop=1080:1920,eq=contrast=1.04:saturation=1.08:brightness=0.02,unsharp=5:5:.6[c{i}]")
f=';'.join(f)+';'+''.join(f'[c{i}]' for i in range(len(E)))+f'concat=n={len(E)},format=yuv420p[v]'
subprocess.run(['ffmpeg','-v','error','-y','-i',R+'botol.mp4','-i',R+'kotak.mp4','-filter_complex',f,'-map','[v]','-c:v','libx264','-crf','12','-preset','fast',R+'bg.mp4'],check=True);print(n)
