import json,subprocess,os,base64,wave,re,sys,shutil,concurrent.futures as cf
import numpy as np
from scripts import R,LEAD
MALE,FEMALE='3jxi1CZwNEucz07D3nOw','OKXs3meiBjKES3o87ubz'
spell=lambda t:t.replace('suplemen','supplement').replace('Suplemen','Supplement')   # said this way, shown as 'suplemen'
show=lambda t:t.replace('supplement','suplemen').replace('Supplement','Suplemen')
sr=44100;OUT=os.environ.get('OUT','/home/user/Claude/video-49/')
os.makedirs('n',exist_ok=True);os.makedirs(OUT,exist_ok=True)
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
def wr(f,y):
    w=wave.open(f,'wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
NF=json.load(open('rg/n.json'));KL=list(NF)   # label, kapsul, seal, kotakd are video; fbotol, fkotak are photos with a slow zoom
def footage(i,sc):   # real product in the product scene (always video) and in the closing scene, never the same shot twice in a video
    p=next(k for k,s in enumerate(sc) if s['g']=='PRODUK' or 'Infinity' in s['say'])
    a='kotakd' if 'otak putih' in sc[p]['say'] else ['label','kapsul','kotakd','label','seal'][i%5]
    box=a=='kotakd';o=[c for c in KL if c!=a and not(box and c=='fkotak') and not(a=='label' and c=='fbotol')]
    b=o[(i//5)%len(o)]
    return {p:[a,NF[a],0,1+.03*(i%4)],len(sc)-1:[b,NF[b],0,1+.03*(i%3)]}
def voice(i):
    slug,sc=R[i-1];segs=[spell(s['say']) for s in sc];vid=MALE if LEAD[i][0] in 'ma' else FEMALE;text='\n\n'.join(segs);f=f'n/{i}.json'
    if not os.path.exists(f):
        c=subprocess.run(['curl','-s','-m','100','-D',f+'.h','-o',f+'.t','-w','%{http_code}','-X','POST',f'https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps({'text':text,'model_id':'eleven_v4','language_code':'ms','voice_settings':{'stability':.5 if vid==MALE else 0.0,'similarity_boost':.75}})],capture_output=True,text=True).stdout
        if c!='200': return i,c,open(f+'.t').read()[:200] if os.path.exists(f+'.t') else ''
        os.rename(f+'.t',f)
    d=json.load(open(f));A=d['alignment'];S,E=A['character_start_times_seconds'],A['character_end_times_seconds']
    if ''.join(A['characters'])!=text: return i,'mismatch'
    open(f'n/{i}.mp3','wb').write(base64.b64decode(d['audio_base64']));subprocess.run(['ffmpeg','-v','error','-y','-i',f'n/{i}.mp3','-ac','1','-ar',str(sr),f'n/{i}r.wav'],check=True)
    x=rd(f'n/{i}r.wav');on=np.where(np.abs(x)>.01)[0];off=on[0]/sr-.1;end=on[-1]/sr
    y=np.r_[np.zeros(max(0,int(-off*sr))),x[max(0,int(off*sr)):on[-1]+4000]];wr(f'n/{i}v.wav',y)
    dur=round((end-off+1.0)*30)/30;st=[0.0];cap=[];p=0
    for k,s in enumerate(segs):
        ws=[(m.group(),p+m.start(),p+m.end()-1) for m in re.finditer(r'\S+',re.sub(r'\[.*?\]',lambda m:' '*len(m.group()),s))]
        if k: st.append(S[ws[0][1]]-off-.2)
        g=[]
        for j,(w,a,b) in enumerate(ws):
            g.append(dict(t=show(w.rstrip('.,')),a=round(S[a]-off,3),e=round(E[b]-off,3)))
            if w not in('Infinity','Probiotics') and (len(g)>=4 or sum(len(q['t']) for q in g)>17 or re.search(r'[.,?!]$',w) and len(g)>1) or j==len(ws)-1:
                cap.append(dict(a=g[0]['a']-.05,b=g[-1]['e']+.12,w=g));g=[]
        p+=len(s)+2
    for q,n in zip(cap,cap[1:]): q['b']=min(max(q['b'],n['a'] if n['a']-q['b']<.5 else q['b']),n['a'])
    st.append(dur);json.dump(dict(id=i,slug=slug,sc=sc,st=st,cap=cap,dur=dur,rl=footage(i,sc)),open(f'n/{i}s.json','w'))
    h=open(f+'.h').read() if os.path.exists(f+'.h') else '';m=re.search(r'character-cost: *(\S+)',h,re.I)
    return i,slug,f'{dur:.1f}s',[float(round(b-a,1)) for a,b in zip(st,st[1:])],'cost',m and m[1]
def build(i):
    J=json.load(open(f'n/{i}s.json'));D=J['dur'];T=J['st'][:-1];N=round(D*30)
    s=open('../vid/a6.py').read();sfx=sorted([.3,.9]+[round(t+k,2) for t in T[1:] for k in(.45,.9)])
    s=re.sub(r'D=29',f'D={int(np.ceil(D))}',s).replace('(4,9.8,15.6,20.4,24.6)',str(tuple(T[1:])));s=re.sub(r'enumerate\(\[4\.5.*?\]\)',f'enumerate({sfx})',s).replace('a6.wav',f'n/{i}a.wav')
    s=s.replace('(n-69)/12',f'(n-69+{[0,2,-2,3,-3,5][i%6]})/12').replace('q=60/112',f'q=60/{[112,104,118,108,122][i%5]}');open(f'n/{i}a.py','w').write(s);subprocess.run(['python3',f'n/{i}a.py'],check=True)
    v=rd(f'n/{i}v.wav');mu=rd(f'n/{i}a.wav');L=round(D*sr);v=np.r_[v,np.zeros(max(0,L-len(v)))][:L];mu=np.r_[mu,np.zeros(max(0,L-len(mu)))][:L]
    act=(np.abs(v)>.015).astype(float);K=int(.4*sr);c=np.cumsum(np.r_[0,np.zeros(K),act,np.zeros(K)]);a=np.minimum(1,(c[2*K:]-c[:-2*K])[:L]/(2*K)*6);a=np.r_[a,np.zeros(L-len(a))]
    y=v/np.sqrt((v[act>0]**2).mean())*.13+mu*(.4-.3*a);y[-sr//2:]*=np.linspace(1,0,sr//2);y=np.tanh(y*1.05);wr(f'n/{i}m.wav',y/abs(y).max()*.9)
    d=f'fr{i}';shutil.rmtree(d,ignore_errors=True)
    subprocess.run(['node','rk.js',str(i),str(N),d],check=True)
    o=f"{OUT}{i:02d}-{J['slug']}.mp4"
    subprocess.run(f'ffmpeg -v error -y -threads 2 -framerate 30 -i {d}/%04d.jpg -i n/{i}m.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 23 -preset fast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 160k -t {D} -movflags +faststart {o}',shell=True,check=True)
    shutil.rmtree(d);return i,J['slug'],N,f'{os.path.getsize(o)/1e6:.1f}MB'
if __name__=='__main__':
    ids=[int(x) for x in sys.argv[2].split(',')] if ',' in sys.argv[2] or '-' not in sys.argv[2] else list(range(int(sys.argv[2].split('-')[0]),int(sys.argv[2].split('-')[1])+1))
    with cf.ThreadPoolExecutor(3 if sys.argv[1]=="voice" else 2) as e:
        for r in e.map({'voice':voice,'build':build}[sys.argv[1]],ids): print(*r,flush=True)
