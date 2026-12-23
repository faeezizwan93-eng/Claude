import json,subprocess,os,base64,wave,re,concurrent.futures as cf
import numpy as np
sr=44100;D='/home/user/Claude/'
body=[(8.15,"Jaga makan dulu, okay?"),(10.25,"Usus kita ni ada bakteria baik tau, kena jaga."),(13.15,"Infinity Probiotics Plus ni, ada enam strain probiotik, campur inulin."),(18.1,"Sehari sebiji je, lepas makan."),(21.2,"Satu botol tiga puluh biji, cukup sebulan."),(25.15,"Nak tengok harga hari ni? Tekan je beg kuning tu.")]
ina=[(3.35,"[sighs] Kak Ina pun sama. Makan lewat, sayur kurang, air pun... tak cukup.")]
V={'1':(29,'a.wav','video-probiotics-perut-penuh',[(.1,"[curious] Baru makan sikit je... tapi perut dah rasa penuh?")]+ina+body),
'2':(29,'a.wav','video-probiotics-hook2-baju-ketat',[(.1,"[curious] Pagi baju muat je... malam dah rasa ketat?"),(3.35,"[sighs] Kak Ina pun sama. Makan lewat, kurang sayur, kurang air.")]+body),
'3':(29,'a.wav','video-probiotics-hook3-tengok-label',[(.1,"[curious] Nak beli probiotik? Kejap, tengok tiga benda ni dulu."),(3.45,"Baca label. Strain dia apa, cara makan macam mana, nombor MAL ada tak.")]+body),
'4':(28.5,'a2.wav','video-semak-label-suplemen',[(.1,"[curious] Selalu beli suplemen online? Kejap, semak tiga benda ni dulu."),(3.6,"Satu, nombor MAL. Cari kat laman N.P.R.A., nama dia mesti sama."),(8.8,"Dua, scan hologram tu, guna app rasmi K.K.M."),(14,"Tiga, tengok ejaan kat label. Nama syarikat pun salah eja? Haa, hati-hati."),(19.8,"Kalau rasa ragu, jangan makan dulu. Tanya jenama, atau ahli farmasi."),(24.25,"[warmly] Simpan video ni sebelum beli. Share dengan mak ayah sekali.")])}
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
def go(k):
    dur,mus,name,segs=V[k];segs=[(t,s.replace('biotik','byiotic')) for t,s in segs];f=f'n/{k}.json';text='\n\n'.join(s for _,s in segs)
    if not os.path.exists(f):
        c=subprocess.run(['curl','-s','-m','90','-o',f,'-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/text-to-speech/3jxi1CZwNEucz07D3nOw/with-timestamps?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps({'text':text,'model_id':'eleven_v3','language_code':'ms','voice_settings':{'stability':0.5,'similarity_boost':0.75}})],capture_output=True,text=True).stdout
        if c!='200': e=open(f).read()[:300];os.remove(f);return k,c,e
    d=json.load(open(f));open(f'n/{k}.mp3','wb').write(base64.b64decode(d['audio_base64']))
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'n/{k}.mp3','-ac','1','-ar',str(sr),f'n/{k}.wav']);x=rd(f'n/{k}.wav')
    A=d['alignment'];ch=''.join(A['characters'])
    if ch!=text: return k,'align mismatch',ch[:80]
    out=np.zeros(int((dur+.5)*sr));end=0;log=[];pos=0;b=[]
    for _,s in segs:
        i=pos+re.match(r'(\[.*?\] )?',s).end();j=pos+len(s)-1
        b.append((A['character_start_times_seconds'][i],A['character_end_times_seconds'][j]));pos+=len(s)+2
    n=len(segs)
    for q,((t,s),(a,z)) in enumerate(zip(segs,b)):
        lo=max(0,a-.12,(b[q-1][1]+a)/2 if q else 0);hi=min(len(x)/sr,z+.3,(z+b[q+1][0])/2 if q<n-1 else 99)
        p=x[int(lo*sr):int(hi*sr)].copy()
        on=np.where(np.abs(p)>.012)[0];p=p[max(0,on[0]-1200):on[-1]+3000]
        st=max(t,end+.1);lim=(segs[q+1][0]+.25 if q<n-1 else dur-.15)-st;r=1
        if len(p)/sr>lim:
            r=min(1.15,len(p)/sr/lim);w=wave.open(f'n/{k}t.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((p*32767).astype('<i2').tobytes());w.close()
            subprocess.run(['ffmpeg','-v','error','-y','-i',f'n/{k}t.wav','-af',f'atempo={r}',f'n/{k}u.wav']);p=rd(f'n/{k}u.wav')
        F=300;p[:F]*=np.linspace(0,1,F);p[-F:]*=np.linspace(1,0,F)
        i=int(st*sr);p=p[:len(out)-i];out[i:i+len(p)]+=p;end=st+len(p)/sr;log.append(f'{st:.2f}-{end:.2f}'+(f' x{r:.2f}' if r>1 else ''))
    N=int(dur*sr);out=out[:N];m=rd('../vid/'+mus)[:N];env=(np.abs(out)>.02).astype(float);K=int(.35*sr)
    c=np.cumsum(np.r_[np.zeros(K),env,np.zeros(K)]);act=np.minimum(1,(c[2*K:]-c[:-2*K])[:N]/(2*K)*5);act=np.r_[act,np.zeros(N-len(act))]
    v=out/np.sqrt((out[env>0]**2).mean())*.13;y=v+m*(.55-.40*act);y=np.tanh(y*1.1)
    w=wave.open(f'n/{k}m.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((y/abs(y).max()*.9*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}{name}.mp4','-i',f'n/{k}m.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','44100','-c:a','aac','-b:a','192k','-t',str(dur),'-movflags','+faststart',f'{D}{name}-suara.mp4'])
    return k,f'raw {len(x)/sr:.1f}s',log
with cf.ThreadPoolExecutor(3) as e:
    for r in e.map(go,V): print(*r)
