import asyncio,sys,io,numpy as np,subprocess,os
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
FPS=15;D=29.0;W,H=360,640
TT='vt.ttf'
F=ImageFont.truetype(TT,32);F2=ImageFont.truetype(TT,16)
# start,end,tag,meter(from,to),lines,typing start
C=[(0,3,None,(1,1),['Kenapa perut','berbunyi masa lapar?'],-9),
(3,6.6,'>> SEBELUM TU',(.1,.1),['Perut dah kosong.','Semua senyap...'],3.2),
(6.6,10.4,'!! PERUT BANGUN',(.1,.8),['Otot dia mengecut,','atas sampai bawah'],7.4),
(10.4,15,'ZOOM: DALAM USUS',(.8,1),['Angin dan air','kena tolak. KRUUUK!'],10.9),
(15,18.4,'KENAPA KUAT?',(1,1),['Takde makanan,','bunyi jadi jelas'],15.3),
(18.4,22.6,'> LEPAS MAKAN',(1,0),['Isi sikit,','dia pun tenang'],19.0),
(22.6,26,'> NORMAL JE TU',(0,0),['Tapi kalau sakit kuat,','jumpa doktor'],22.9),
(26,29,'!! ORANG SEBELAH',(1,1),['Eh. Dia pulak?'],26.4)]
GRW=[0.2,1.7,8.0,9.3,11.2,13.0,15.4,16.8,26.1,27.6]
def hud(im,t):
    c=next(x for x in C if x[0]<=t<x[1]);d=ImageDraw.Draw(im);d.fontmode='1';y=64;k=K0=(16,10,26)
    def tx(x,y,s,f,col):
        b=d.textbbox((x,y),s,font=f);d.rectangle((b[0]-5,y+1,b[2]+3,y+f.size-3),fill=k);d.text((x,y),s,font=f,fill=col)
    if c[2]:tx(20,y,c[2],F,(255,208,64))
    y+=33;d.rectangle((15,y,196,y+21),fill=k);d.text((20,y-6),'BUNYI',font=F,fill=(255,255,255))
    u=min(1,max(0,(t-c[0]-.4)/2));v=c[3][0]+(c[3][1]-c[3][0])*u;n=round(v*10);fl=v>.95 and int(t*6)%2
    d.rectangle((92,y+3,190,y+17),outline=(255,255,255),width=2)
    for i in range(10):
        col=(60,52,72) if i>=n else (255,255,255) if fl else [(255,216,72),(255,136,40),(255,40,60)][0 if i<4 else 1 if i<7 else 2]
        d.rectangle((96+i*9,y+7,102+i*9,y+13),fill=col)
    y+=26;m=int((t-c[5])*24)
    for s in c[4]:
        if m>0:tx(20,y,s[:m],F,(255,255,255))
        m-=len(s);y+=28
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
BT=np.tile(B,(H//4,W//4))[...,None]
def lut(ims):
    s=Image.fromarray(np.concatenate(ims,1));q=s.quantize(72,method=Image.Quantize.MEDIANCUT,dither=0).convert('RGB')
    P=np.unique(np.asarray(q).reshape(-1,3),axis=0).astype(np.float32)
    from scipy.spatial import cKDTree
    v=np.arange(64)*4+2;g=np.stack(np.meshgrid(v,v,v,indexing='ij'),-1).reshape(-1,3);return P[cKDTree(P).query(g)[1]].astype(np.uint8).reshape(64,64,64,3)
def fin(a,L,t):
    a=np.clip(a+BT*20,0,255).astype(np.uint8)>>2;im=Image.fromarray(L[a[...,0],a[...,1],a[...,2]]);hud(im,t);return im
async def main(ts,out):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium');R={}
        async def work(k,sel):
            g=await b.new_page(viewport={'width':W,'height':H});await g.goto('file://'+os.path.abspath('p.html'))
            for i,t in sel:
                await g.evaluate(f'render({t})');R[i]=np.asarray(Image.open(io.BytesIO(await g.screenshot())).convert('RGB')).astype(np.float32)
        J=list(enumerate(ts));K=[(-i-1,t) for i,t in enumerate([.5,2,5,9,12,16,20,22,24,27])]
        A=K+J;await asyncio.gather(*[work(k,A[k::4]) for k in range(4)]);await b.close()
    L=lut([R[i].astype(np.uint8) for i,_ in K]);out([fin(R[i],L,t) for i,t in J])
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[.5,1.9,4.6,7.2,9.6,11.4,14.5,17,19.4,22,25,28]
        def o(F_):
            s=Image.new('RGB',(W*6,H*2));[s.paste(f,(i%6*W,i//6*H)) for i,f in enumerate(F_)];s.save('sheet.png')
        asyncio.run(main(ts,o))
    else:
        def o(F_):
            q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','a.wav','-vf','scale=1080:1920:flags=neighbor,fps=30','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-t',str(D),sys.argv[1]],stdin=subprocess.PIPE)
            [q.stdin.write(f.tobytes()) for f in F_];q.stdin.close();q.wait()
        asyncio.run(main([i/FPS for i in range(int(D*FPS))],o))
