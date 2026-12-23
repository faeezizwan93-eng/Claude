# One continuous take per video; the animation is time-warped to follow the voice
import json,subprocess,os,base64,wave,re,sys,concurrent.futures as cf
import numpy as np
sr=44100;VID='../vid/';OUT='/home/user/Claude/'
T7=[0,4,9,14,19.2,24.4,28.5]
V={'4':('i2.html','video-semak-label-suplemen',[0,3.4,8.6,13.8,19.6,24.1,28.5],[3.6,3.7,5.5,6.7,7,8.8,8.9,11.7,14,14.1,14.6,15.4,16.6,20.7,21.35,22,24.9,25.7],
["[curious] Eh, korang selalu beli suplemen online? Kejap, semak tiga benda ni dulu.","Satu, nombor MAL dia. Cari kat laman N.P.R.A. Nama produk tu... mesti sama.","Dua, hologram. Scan je, guna app rasmi K.K.M.","Tiga, baca ejaan kat label. Nama syarikat sendiri pun salah eja? [chuckles] Haa, hati-hati.","Kalau rasa ragu, jangan makan dulu. Tanya jenama, atau ahli farmasi.","[warmly] Simpan la video ni sebelum beli. Share dengan mak ayah sekali, okay?"]),
'5':('i5.html','video-cara-semak-mal',[0,3.8,8.6,13.8,19.8,24.2,28.5],[4,5,6,8.8,8.9,12.6,14,14.1,15,15.3,16,16.3,17,17.3,17.8,20.3,21.2,22,24.9,25.9],
["[curious] Okay, nombor MAL memang ada. Tapi... betul ke nombor tu?","Mula-mula, cari nombor tu dulu. Biasanya ada kat kotak, atau kat botol.","Lepas tu, buka laman N.P.R.A., pergi carian produk. Taip nombor tadi, tekan cari.","Haa, sekarang bandingkan. Nama produk, pemegang, status. Satu ejaan beza pun, semak balik.","Tak sama? [sighs] Jangan beli dulu la. Tanya jenama, atau ahli farmasi.","[warmly] Simpan je video ni. Nanti nak beli, terus semak."]),
'7':('i7.html','video-3-tabiat-perut-kembung',T7,[4.2,4.3,5.8,9.2,9.3,10.8,14.2,14.3,15.8,20.2,21,21.8,25.1,25.8],
["[curious] Eh, korang punya perut selalu kembung tak? Haa, cuba cek tiga tabiat ni.","Satu... makan laju sangat. Kita tak perasan, angin pun tertelan sekali.","Dua, air bergas. [chuckles] Sedap tu memang la sedap, tapi gas tu masuk perut kita jugak.","Tiga, ni ramai buat... lepas makan, terus baring. [sighs] Tunggu la dua, tiga jam dulu.","Jadi, cuba kunyah perlahan sikit, pilih air kosong, lepas tu jalan-jalan kejap.","Korang selalu buat yang mana? Komen satu, dua, atau tiga. [chuckles] Jujur tau."]),
'8':('i8.html','video-salah-simpan-suplemen',T7,[4.2,4.3,5.2,6.4,9.2,9.3,10.8,11.4,14.2,14.3,15.4,16.2,20.2,21,21.8,25.1,25.8],
["[curious] Korang simpan suplemen kat mana eh? Harap-harap, bukan kat tiga tempat ni.","Satu, dalam kereta. Tengah hari kan panas gila, isi dia boleh rosak.","Dua, dalam bilik air. Tempat tu lembap, jadi isi dia pun cepat rosak.","Tiga, suka tukar bekas. [sighs] Nanti tarikh luput dia, arahan dia, semua dah hilang.","Senang je, simpan kat tempat kering, redup, jauh dari anak-anak. Ikut je label dia.","[warmly] Cuba cek kat rumah sekarang. Share dengan family korang sekali."]),
'9':('i9.html','video-suku-suku-separuh',T7,[4.2,4.8,5.8,9.2,9.6,10.8,14.2,14.6,15.8,19.6,20.8,21.6,25.1,25.8],
["[curious] Cuba tengok pinggan korang. Nasi, banyak... [chuckles] sayur mana?","Senang je nak ingat. Suku pinggan, nasi. Mi, roti, ubi pun boleh.","Suku lagi, protein. Ikan ke, ayam ke, telur, tempe, pilih je.","Separuh lagi, sayur dengan buah. Haa, yang ni la, ramai selalu lupa.","Jadi ingat eh. Suku, suku, separuh. Lepas tu, minum air kosong.","[warmly] Cuba malam ni, satu pinggan je dulu. Simpan video ni, okay?"])}
V['10']=(None,'video-infinity-jangan-beli-dulu',None,None,
["[curious] Eh, jangan tekan beg kuning tu dulu. Tengok ni sampai habis.","Ni Infinity Probiotics Plus. Satu botol, ada tiga puluh kapsul.","Cuba tengok label dia. Enam jenis bakteria baik, campur sekali dengan inulin, sejenis serat.","Cara makan pun senang. Orang dewasa, sebiji je sehari, lepas makan.","Maksudnya, satu botol cukup untuk sebulan. [chuckles] Tak payah nak bancuh-bancuh.","[warmly] Haa, sekarang baru boleh tekan beg kuning. Tengok harga dia, baca label dulu, okay?"])
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768
def wr(f,y):
    w=wave.open(f,'wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
def voice(k):
    segs=V[k][4];text='\n\n'.join(segs);f=f'w/{k}.json'
    if not os.path.exists(f):
        c=subprocess.run(['curl','-s','-m','100','-o',f,'-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/text-to-speech/3jxi1CZwNEucz07D3nOw/with-timestamps?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps({'text':text,'model_id':'eleven_v4','language_code':'ms','voice_settings':{'stability':.5,'similarity_boost':.75}})],capture_output=True,text=True).stdout
        if c!='200': e=open(f).read()[:300];os.remove(f);return k,c,e
    d=json.load(open(f));open(f'w/{k}.mp3','wb').write(base64.b64decode(d['audio_base64']));subprocess.run(['ffmpeg','-v','error','-y','-i',f'w/{k}.mp3','-ac','1','-ar',str(sr),f'w/{k}r.wav'])
    x=rd(f'w/{k}r.wav');A=d['alignment'];n=441;q=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1))<.006
    if ''.join(A['characters'])!=text: return k,'mismatch',''.join(A['characters'])[:200]
    on=np.where(~q)[0];cut=[];pos=0
    for s in segs[:-1]:
        pos+=len(s);e=A['character_end_times_seconds'][pos-1];b=A['character_start_times_seconds'][pos+2];pos+=2
        t=segs[len(cut)+1];tg=re.match(r'\[.*?\] ',t);nx=A['character_start_times_seconds'][pos+(tg.end() if tg else 0)]
        runs=[];i=max(0,int((e-.6)*100));hi=min(len(q),int((nx+.4)*100))
        while i<hi:
            if q[i]:
                j=i
                while j<len(q) and q[j]: j+=1
                if j-i>=4 and (b-.3)*100<=j<=(nx+.15)*100: runs.append((j-i,i))
                i=j
            else: i+=1
        if runs: L,i=max(runs);cut.append((i/100,(i+L)/100))
        else:   # words run together: split at the quietest 30 ms beside the reported start
            c=min(range(int((nx-.25)*100),int((nx+.1)*100)),key=lambda i:(x[i*n:(i+3)*n]**2).mean());cut.append((c/100+.015,c/100+.015))
    if k=='9': cut[2]=(16.33,16.33)   # checked by spectrum: the pause before the breath and the 's' of 'Separuh'
    out=[x[max(0,on[0]*n-2000):int(cut[0][0]*sr)]];st=[0]   # keep natural pauses, cap them at 0.55s
    for i,(a,b) in enumerate(cut):
        g=min(b-a,.55);out.append(np.zeros(int(max(g,.3)*sr)));st.append(sum(map(len,out))/sr)
        out.append(x[int((b-.01)*sr):(int(cut[i+1][0]*sr) if i<len(cut)-1 else on[-1]*n+4000)])
    y=np.concatenate([np.zeros(int(.1*sr))]+out);wr(f'w/{k}v.wav',y);starts=[0]+[s+.1-.2 for s in st[1:]];dur=round((len(y)/sr+.9)*30)/30
    json.dump({'starts':starts,'dur':dur},open(f'w/{k}t.json','w'));print('cuts',k,[(round(a,2),round(b,2)) for a,b in cut]);return k,f'{dur:.1f}s',[round(s,2) for s in starts],'gaps',[round(b-a,2) for a,b in cut]
def build(k):
    page,name,tin,sfx,_=V[k];J=json.load(open(f'w/{k}t.json'));to=J['starts']+[J['dur']];N=round(J['dur']*30)
    ts=np.interp(np.arange(N)/30,to,tin);d=f'fw{k}'
    s=open(VID+'a6.py').read();m=lambda t:round(float(np.interp(t,tin,to)),3)
    s=re.sub(r'D=29',f"D={int(np.ceil(J['dur']))}",s);s=s.replace('(4,9.8,15.6,20.4,24.6)',str(tuple(to[1:-1])));s=re.sub(r'enumerate\(\[4\.5.*?\]\)',f'enumerate({[m(t) for t in sfx]})',s).replace('a6.wav',f'aw{k}.wav')
    open(VID+f'aw{k}.py','w').write(s);subprocess.run(['python3',f'aw{k}.py'],cwd=VID,check=True)
    subprocess.run(f'rm -rf {d}; PORT={8200+int(k)} PAGE={page} node r.js {d} '+','.join(f'{t:.4f}' for t in ts),shell=True,cwd=VID,check=True)
    v=rd(f'w/{k}v.wav');L=round(J['dur']*sr);v=np.r_[v,np.zeros(max(0,L-len(v)))][:L];mu=rd(VID+f'aw{k}.wav');mu=np.r_[mu,np.zeros(max(0,L-len(mu)))][:L]
    act=(np.abs(v)>.015).astype(float);K=int(.4*sr);c=np.cumsum(np.r_[0,np.zeros(K),act,np.zeros(K)]);a=np.minimum(1,(c[2*K:]-c[:-2*K])[:L]/(2*K)*6);a=np.r_[a,np.zeros(L-len(a))]
    y=v/np.sqrt((v[act>0]**2).mean())*.13+mu*(.42-.31*a);y[-sr//2:]*=np.linspace(1,0,sr//2);y=np.tanh(y*1.05);wr(f'w/{k}m.wav',y/abs(y).max()*.9)
    subprocess.run(f'ffmpeg -v error -y -threads 2 -framerate 30 -i {VID}{d}/%04d.jpg -i w/{k}m.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 17 -preset fast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 192k -t {J["dur"]} -movflags +faststart {OUT}{name}-suara.mp4',shell=True,check=True)
    return k,name,N
if __name__=='__main__':
    ks=sys.argv[2].split(',');f={'voice':voice,'build':build}[sys.argv[1]]
    with cf.ThreadPoolExecutor(2) as e:
        for r in e.map(f,ks): print(*r,flush=True)
