import asyncio,sys,io,json,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
from vids import V
from pix import lut,BT,W,H
F=ImageFont.truetype('vt.ttf',32);RG='../k49/rg/';NF=json.load(open(RG+'n.json'))
k=sys.argv[1];LB,SC=V[k];J=json.load(open(f's5/{k}s.json'));st,D=J['st'],J['D'];CH=[]
from functools import lru_cache
def lay(ws):   # wrap into two lines of at most 24 characters, or None
    ls=[[]]
    for w in ws:
        if ls[-1] and len(' '.join(x for x,_ in ls[-1])+' '+w[0])>24:ls.append([])
        ls[-1].append(w)
    return ls if len(ls)<3 else None
for ws in J['W']:   # break the narration at pauses, without leaving a lone word
    @lru_cache(None)
    def best(i):
        if i==len(ws):return 0,()
        r=[]
        for j in range(i+1,len(ws)+1):
            if not lay(ws[i:j]):break
            n=len(' '.join(x for x,_ in ws[i:j]));c,p=best(j);r.append((c+3+(0 if ws[j-1][0][-1] in '.?!' else 2 if ws[j-1][0][-1]==',' else 9)+(12 if n<9 and len(ws)>3 else 0),(j,)+p))
        return min(r)
    i=0;o=[]
    for j in best(0)[1]:o.append(lay(ws[i:j]));i=j
    CH.append(o)
def hud(im,n,t):
    d=ImageDraw.Draw(im);d.fontmode='1';y=64;ink=(16,10,26);_,tag,a,z,_=SC[n];u=t-st[n];L=st[n+1]-st[n]
    def tx(s,y,col):
        b=d.textbbox((20,y),s,font=F);d.rectangle((15,y+1,b[2]+3,y+29),fill=ink);d.text((20,y),s,font=F,fill=col)
    if tag:tx(tag,y,(255,208,64))
    y+=33;lw=int(d.textlength(LB,font=F));x0=20+lw+9;d.rectangle((15,y,x0+104,y+21),fill=ink);d.text((20,y-6),LB,font=F,fill=(255,255,255))
    v=a+(z-a)*min(1,max(0,(u-.3)/max(1,L-1.2)));m=round(v*10);fl=v>.95 and int(t*6)%2;d.rectangle((x0,y+3,x0+98,y+17),outline=(255,255,255),width=2)
    for i in range(10):
        c=(60,52,72) if i>=m else (255,255,255) if fl else [(255,216,72),(255,136,40),(255,40,60)][0 if i<4 else 1 if i<7 else 2];d.rectangle((x0+4+i*9,y+7,x0+10+i*9,y+13),fill=c)
    y+=26;bl=[b for b in CH[n] if b[0][0][1]-.08<=t]
    if bl:
        for ln in bl[-1]:
            s=''
            for w,s0 in ln:
                q=int((t-s0+.08)*30)
                if q>0:s+=(' ' if s else '')+w[:q]
            if s:tx(s,y,(255,255,255));y+=28
def bag(d,t):   # pixel shopping bag and arrow over the closing footage
    b=int(abs(np.sin(t*5))*8);x,y=196,400-b;K=(26,15,34);d.arc((x+16,y-24,x+54,y+26),180,360,fill=K,width=8);d.rectangle((x-3,y-3,x+73,y+75),fill=K);d.rectangle((x,y,x+70,y+72),fill=(255,208,48));d.rectangle((x,y+60,x+70,y+72),fill=(216,152,32));d.rectangle((x+6,y+5,x+12,y+50),fill=(255,240,160))
    for e in(20,46):d.rectangle((x+e,y+24,x+e+5,y+33),fill=K)
    d.arc((x+20,y+24,x+51,y+52),20,160,fill=K,width=4)
    x,y=120,404+int(t*2.5%1*16);d.polygon([(x-10,y),(x+10,y),(x+10,y+36),(x+28,y+36),(x,y+66),(x-28,y+36),(x-10,y+36)],fill=(255,208,48),outline=K,width=4)
def idx(t):return max(i for i,s in enumerate(st[:-1]) if s<=t+1e-6)
def foot(n,t):
    s=SC[n][0][5:];end=s.endswith('*');s=s.rstrip('*');q=int((t-st[n])*30)%(2*NF[s]-2);q=q if q<NF[s] else 2*NF[s]-2-q
    im=Image.open(f'{RG}{s}/{q+1:04d}.jpg').convert('RGB').resize((1080,1920),Image.LANCZOS)
    o=Image.new('RGB',(W,H),(1,2,3));hud(o,n,t);d=ImageDraw.Draw(o);d.rectangle((0,0,W-1,H-1),outline=(255,208,48),width=6)
    if end:bag(d,t)
    o=o.resize((1080,1920),0);a=np.asarray(o);m=(a!=(1,2,3)).any(-1);r=np.asarray(im).copy();r[m]=a[m];return r
def art(a,L,n,t):
    a=np.clip(a+BT*20,0,255).astype(np.uint8)>>2;im=Image.fromarray(L[a[...,0],a[...,1],a[...,2]]);hud(im,n,t);return im
async def shots(ts,wk):
    R={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        async def w(sel):
            g=await b.new_page(viewport={'width':W,'height':H});await g.goto('file://'+os.path.abspath('s.html'))
            for i,t in sel:
                n=idx(t);wt=[x[1]-st[n]-.1 for x in J['W'][n]][:6];await g.evaluate(f'render("{SC[n][0]}",{t-st[n]},{t},{json.dumps(wt)})');R[i]=np.asarray(Image.open(io.BytesIO(await g.screenshot())).convert('RGB')).astype(np.float32)
        A=[(i,t) for i,t in ts if not SC[idx(t)][0].startswith('FOOT')];await asyncio.gather(*[w(A[q::wk]) for q in range(wk)]);await b.close()
    return R
K=[(-1-i,st[i]+(st[i+1]-st[i])*.6) for i in range(len(SC))]
if len(sys.argv)>2:   # preview: two moments per scene
    ts=[(2*i+j,st[i]+(st[i+1]-st[i])*f) for i in range(len(SC)) for j,f in enumerate((.35,.93))];R=asyncio.run(shots(K+ts,2));L=lut([R[i].astype(np.uint8) for i,_ in K if i in R])
    s=Image.new('RGB',(180*len(ts),320))
    for i,t in ts:
        n=idx(t);im=art(R[i],L,n,t) if i in R else Image.fromarray(foot(n,t));s.paste(im.resize((180,320),Image.LANCZOS),(i*180,0))
    s.save(f's5/{k}.png');sys.exit()
N=round(D*30);ts=[(i,i/15) for i in range((N+1)//2)];R=asyncio.run(shots(K+ts,2));L=lut([R[i].astype(np.uint8) for i,_ in K if i in R])
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',f's5/{k}.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','20','-preset','veryfast','-threads','2','-af','loudnorm=I=-15:TP=-1.5','-ar','44100','-c:a','aac','-b:a','160k','-t',str(D),'-movflags','+faststart',f'out/{sys.argv[1]}.mp4'],stdin=subprocess.PIPE)
last=None
for f in range(N):
    n=idx(f/30);i=f//2
    if SC[n][0].startswith('FOOT'):b=foot(n,f/30).tobytes()
    elif i in R and (f%2==0 or last!=i):b=np.asarray(art(R[i],L,idx(i/15),i/15)).repeat(3,0).repeat(3,1).tobytes()
    elif i not in R:b=np.asarray(art(R[i+1],L,n,(i+1)/15)).repeat(3,0).repeat(3,1).tobytes()
    last=i;q.stdin.write(b)
q.stdin.close();q.wait();print(k,N,q.returncode)
