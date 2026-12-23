import json,subprocess,os,base64,wave,re,concurrent.futures as cf
import numpy as np
sr=44100;D='/home/user/Claude/'
V={'7':(28.5,'a7.wav','video-3-tabiat-perut-kembung',[(.1,"[curious] Perut selalu kembung? Cuba cek tiga tabiat ni."),(4.3,"Satu, makan laju sangat. Angin pun boleh tertelan sekali."),(9.3,"Dua, minuman bergas. Memang la tambah gas dalam perut."),(14.3,"Tiga, lepas makan terus baring. Bagi la jarak dua, tiga jam dulu."),(19.4,"Jadi, kunyah perlahan, pilih air kosong, lepas tu jalan-jalan sikit."),(24.6,"[cheerful] Korang selalu buat yang mana? Komen satu, dua, atau tiga!")]),
'8':(28.5,'a8.wav','video-salah-simpan-suplemen',[(.1,"[curious] Korang simpan suplemen kat mana? Jangan kat sini tau."),(4.3,"Satu, dalam kereta. Panas tu boleh rosakkan isi dia."),(9.3,"Dua, dalam bilik air. Tempat lembap, isi pun cepat rosak."),(14.3,"Tiga, tukar bekas lain. Nanti tarikh luput dengan arahan pun hilang."),(19.4,"Simpan kat tempat kering, redup, jauh dari anak-anak. Ikut label dia."),(24.6,"[warmly] Cuba cek kat rumah korang sekarang. Simpan video ni!")]),
'9':(28.5,'a9.wav','video-suku-suku-separuh',[(.1,"[curious] Tengok pinggan korang. Nasi banyak... sayur mana?"),(4.3,"Senang je. Suku pinggan untuk nasi. Atau mi, roti, ubi pun boleh."),(9.3,"Suku lagi, protein. Ikan, ayam, telur, tempe, pilih je."),(14.3,"Separuh lagi, sayur dengan buah. Haa, yang ni ramai selalu lupa."),(19.4,"Ingat, suku, suku, separuh. Lepas tu, minum air kosong."),(24.6,"[cheerful] Cuba malam ni, satu pinggan je dulu. Simpan video ni!")])}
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
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'../vid/s{k}.mp4','-i',f'n/{k}m.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','44100','-c:a','aac','-b:a','192k','-t',str(dur),'-movflags','+faststart',f'{D}{name}-suara.mp4'])
    return k,f'raw {len(x)/sr:.1f}s',log
with cf.ThreadPoolExecutor(3) as e:
    for r in e.map(go,V): print(*r)
