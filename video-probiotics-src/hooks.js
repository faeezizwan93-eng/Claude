// Alternative openings: replaces scenes 1-2, rest of the video is unchanged
if(HOOK==2){S[0]={s:0,c:t=>{const pf=.5+.5*Math.sin(t*4);
 let r=rc(0,0,540,H,0,'#FFE2B8')+rc(540,0,540,H,0,'#3B3568')+rc(0,1480,540,440,0,'#E9A86B')+rc(540,1480,540,440,0,'#262148');
 r+=el(120,690,62,62,C.yel)+[0,45,90,135,180,225,270,315].map(a=>`<path d="M120 610v-26" stroke="${C.yel}" stroke-width="12" stroke-linecap="round" transform="rotate(${a+t*15} 120 690)"/>`).join('');
 r+=el(960,690,58,58,'#FFE9A8')+el(984,674,50,50,'#3B3568')+[[600,640],[760,620],[610,860],[1030,860]].map((p,i)=>el(p[0],p[1],5+2*Math.sin(t*4+i),5+2*Math.sin(t*4+i),'#fff')).join('');
 r+=g(270,880,.86,0,ina({t,mood:'happy',L:[-200,290,-125,380],R:[200,290,125,380],tilt:3}));
 r+=[0,1,2].map(i=>{const q=((t*.8+i/3)%1);return `<circle cx="810" cy="1210" r="${150+q*80}" fill="none" stroke="${C.coral}" stroke-width="9" stroke-dasharray="36 32" opacity="${.8*(1-q)}"/>`}).join('');
 r+=g(810,880,.86,0,ina({t:t+1,mood:'sad',puff:.7+pf*.5,L:[-220,300,-100,400],R:[220,300,100,400],tilt:-4}));
 r+=rc(536,560,8,1360,4,'#fff')+g(270,1600,1,0,rc(-150,-52,300,104,52,C.ink)+tx('7 pagi',0,19,56,'#fff'))+g(810,1600,1,0,rc(-150,-52,300,104,52,C.coral)+tx('9 malam',0,19,56,'#fff'));
 r=r+rc(0,0,W,540,0,C.cream);
 return r+head(t,0,3.7,['Pagi baju muat,','malam rasa *ketat?*'],{z:116,y:240,instant:1})}}}
if(HOOK==3){
 const tag=t=>rc(-230,-300,460,600,28,'#fff')+rc(-230,-300,460,66,28,TEAL)+tx('PROBIOTIK',0,-150,66,C.ink)+[0,1,2].map(i=>rc(-170,-95+i*110,340,84,18,Math.floor(t*2.2)%3==i?C.yel:'#EEF3F7')+tx(['?','?','?'][i],0,-33+i*110,62,C.ink)).join('');
 S[0]={s:0,c:t=>{let r=bg(C.mint)+rays(540,1000,'#CDEFDD',t)+rc(0,1480,W,500,0,'#8CCBA8');
  r+=g(330,790,1,0,ina({t,mood:'ok',L:[-190,330,-70,400],R:[230,300,240,210],tilt:Math.sin(t*2)*4}));
  r+=g(800,1090,1,3+Math.sin(t*2),tag(t))+g(860+Math.sin(t*2.2)*60,1130+Math.cos(t*2.2)*90,1.15,0,mag2());
  return r+head(t,0,3.7,['Nak beli probiotik?','Tengok *3_benda* ni'],{z:104,y:250,instant:1})}};
 const mag2=()=>ln('M62 62L130 130','#8A5330',34)+el(0,0,88,88,'#ffffff22',`stroke="${C.ink}" stroke-width="18"`);
 S[1]={s:3.2,c:t=>{let r=bg('#35305E')+rays(540,1000,'#3D3769',t);
  const row=(n,a,b,c)=>rc(-440,-120,880,240,48,C.cream)+el(-325,0,76,76,c)+tx(n,-325,33,96,'#fff')+tx(a,-215,-8,64,C.ink,800,'start')+tx(b,-215,62,40,'#5E5670',600,'start');
  r+=pop(t,4.6,540,680,row(1,'Strain','Ditulis jelas pada label?',C.leaf))+pop(t,5.6,540,960,row(2,'Cara makan','Berapa biji, bila?','#4FA3DE'))+pop(t,6.6,540,1240,row(3,'Nombor MAL','Semak di laman NPRA',C.coral));
  return r+head(t,3.3,8.5,['Baca *label* dulu'],{z:120,y:300,col:'#fff'})}};}
