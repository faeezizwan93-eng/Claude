import sys,json,subprocess,os,base64,re,numpy as np,concurrent.futures as cf
sys.path.insert(0,'.');from vids import V
sr=44100
def go(k):
    segs=[s[4].replace('suplemen','supplement') for s in V[k][1]];text='\n\n'.join(segs);f=f's5/{k}.json'
    if not os.path.exists(f):
        c=subprocess.run(['curl','-s','-m','100','-D',f+'.h','-o',f+'.t','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/text-to-speech/3jxi1CZwNEucz07D3nOw/with-timestamps?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps({'text':text,'model_id':'eleven_v4','language_code':'ms','voice_settings':{'stability':.5,'similarity_boost':.75}})],capture_output=True,text=True).stdout
        if c!='200':return k,c,open(f+'.t').read()[:200] if os.path.exists(f+'.t') else ''
        os.rename(f+'.t',f)
    d=json.load(open(f));A=d['alignment'];S,E=A['character_start_times_seconds'],A['character_end_times_seconds']
    if ''.join(A['characters'])!=text:return k,'mismatch'
    open(f's5/{k}.mp3','wb').write(base64.b64decode(d['audio_base64']));raw=subprocess.run(['ffmpeg','-v','error','-i',f's5/{k}.mp3','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(raw,'<i2')/32768;on=np.where(abs(x)>.01)[0];off=on[0]/sr-.1;end=on[-1]/sr
    y=np.r_[np.zeros(max(0,int(-off*sr))),x[max(0,int(off*sr)):on[-1]+4000]];np.save(f's5/{k}.npy',y)
    D=round((end-off+1.1)*30)/30;st=[0.];W=[];p=0
    for n,s in enumerate(segs):
        ws=[(m.group().replace('supplement','suplemen'),S[p+m.start()]-off) for m in re.finditer(r'\S+',re.sub(r'\[.*?\]',lambda m:' '*len(m.group()),s))]
        if n:st.append(ws[0][1]-.2)
        W.append(ws);p+=len(s)+2
    st.append(D);json.dump(dict(st=st,W=W,D=D),open(f's5/{k}s.json','w'));h=re.search(r'character-cost: *(\S+)',open(f+'.h').read(),re.I)
    return k,round(D,1),[round(b-a,1) for a,b in zip(st,st[1:])],h and h[1]
if __name__=='__main__':
    with cf.ThreadPoolExecutor(3) as e:
        for r in e.map(go,V):print(*r)
