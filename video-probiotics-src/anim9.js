const W=1080,H=1920,DUR=29;
const C={ink:'#2B2140',cream:'#FFF4DF',coral:'#F26B4E',leaf:'#2F9E6E',mint:'#BFE8D2',yel:'#FFC93C',plum:'#8E3B63',plumD:'#6F2A4C',sage:'#5FA8A0',sageD:'#478780',skin:'#D99A6C',skinD:'#C5835A',white:'#fff'};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),P=(t,s,d)=>cl((t-s)/d);
const out=x=>1-Math.pow(1-x,3),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>x<=0?0:x>=1?1:1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2);
const lerp=(a,b,x)=>a+(b-a)*x;
const g=(x,y,s,r,c,o=1)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" opacity="${o}">${c}</g>`;
const pop=(t,s,x,y,c,r=0,d=.45)=>t<s?'':g(x,y,Math.max(.001,back(P(t,s,d))),r,c);
const el=(x,y,a,b,f,e='')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" ${e}/>`;
const rc=(x,y,w,h,r,f,e='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${e}/>`;
const pa=(d,f,e='')=>`<path d="${d}" fill="${f}" ${e}/>`;
const ln=(d,c,w)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const tx=(s,x,y,z,f,w=800,a='middle')=>`<text x="${x}" y="${y}" font-size="${z}" font-weight="${w}" fill="${f}" text-anchor="${a}">${s}</text>`;
const cv=document.createElement('canvas').getContext('2d');
const mw=(s,z)=>{cv.font=`800 ${z}px "Baloo 2"`;return cv.measureText(s).width};
// headline: lines of words, *word* = highlighted
function head(t,s,e,lines,o={}){ if(t<s||t>=e)return'';
  const z=o.z||100,y0=o.y||270,col=o.col||C.ink;let r='',n=0;
  lines.forEach((l,i)=>{const ws=l.split(' ').map(w=>({h:w.includes('*'),w:w.replace(/\*/g,'').replace(/_/g,' ')}));
    const sp=z*.25,wd=ws.map(w=>mw(w.w,z)),tot=wd.reduce((a,b)=>a+b)+sp*(ws.length-1);let x=W/2+(o.dx||0)-tot/2,y=y0+i*z*1.16;
    ws.forEach((w,k)=>{const p=o.instant?1:back(P(t,s+n*.09,.3));n++;
      if(p>0)r+=g(x+wd[k]/2,y-z*.33,p,0,(w.h?rc(-wd[k]/2-18,-z*.56,wd[k]+36,z*1.08,22,C.yel):'')+tx(w.w,0,z*.33,z,w.h?C.ink:col));
      x+=wd[k]+sp})});return r}
function ina(o){const{t,mood='ok',puff=0,L=[-150,300,-60,370],R=[150,300,60,370],hold=''}=o;
  const br=Math.sin(t*3)*4,bl=(t%2.7)>2.58,tilt=o.tilt||0;
  const arm=(sx,a)=>ln(`M${sx} 185Q${a[0]} ${a[1]} ${a[2]} ${a[3]}`,C.sageD,58)+el(a[2],a[3],31,31,C.skin);
  let b=el(0,760,190,24,'#0002')+rc(-75,715,62,38,18,C.ink)+rc(13,715,62,38,18,C.ink)+pa('M-120 480L120 480L138 725Q0 748-138 725Z',C.plumD);
  b+=pa(`M-95 130Q0 90 95 130Q135 160 ${140+puff*22} 340L165 560Q0 595-165 560L${-140-puff*22} 340Q-135 160-95 130Z`,C.sage);
  if(puff)b+=el(0,385,128+puff*24,115+puff*20,'#6DB6AE');
  for(const[x,y]of[[-90,500],[0,525],[90,500],[-60,280],[62,285]])b+=g(x,y,1,0,[0,72,144,216,288].map(a=>`<circle cx="${10*Math.cos(a/57.3)}" cy="${10*Math.sin(a/57.3)}" r="7" fill="#D9F0E6"/>`).join('')+`<circle r="5" fill="${C.yel}"/>`);
  let f=pa('M-128 10C-135-150 135-150 128 10C130 90 160 150 128 205Q60 262 0 268Q-60 262-128 205C-160 150-130 90-128 10Z',C.plum)+pa('M-95 105Q0 190 100 100Q80 200-40 245Q-10 180-95 105Z',C.plumD)+el(0,8,87,96,C.plumD)+el(0,12,80,88,C.skin);
  const ey=2;f+=bl?ln(`M-46 ${ey}h28M18 ${ey}h28`,C.ink,7):el(-32,ey,10,13,C.ink)+el(32,ey,10,13,C.ink)+el(-29,ey-4,3.5,4,'#fff')+el(35,ey-4,3.5,4,'#fff');
  f+=el(-50,36,15,9,'#F26B4E66')+el(50,36,15,9,'#F26B4E66')+ln('M-4 20q5 8 9 0',C.skinD,5);
  if(mood=='sad')f+=ln('M-50-28L-20-38M50-28L20-38',C.ink,7)+ln('M-20 60Q0 42 20 60',C.ink,7);
  else if(mood=='happy')f+=ln('M-48-32Q-33-42-18-33M48-32Q33-42 18-33',C.ink,7)+pa('M-26 44Q0 52 26 44Q18 76 0 76Q-18 76-26 44Z','#7A2230');
  else f+=ln('M-48-30Q-33-37-18-30M48-30Q33-37 18-30',C.ink,7)+ln('M-18 52Q0 62 18 52',C.ink,7);
  return b+arm(-108,L)+arm(108,R)+hold+`<g transform="translate(0 ${br}) rotate(${tilt})">${f}</g>`}
function bottle(){return el(0,6,165,20,'#0002')+rc(-95,-478,190,92,20,C.leaf)+[-70,-42,-14,14,42,70].map(x=>rc(x-4,-466,8,68,4,'#24835A')).join('')
  +pa('M-95-386H95Q150-372 150-318V-34Q150 0 116 0H-116Q-150 0-150-34V-318Q-150-372-95-386Z','#fff')+pa('M112-380Q150-366 150-318V-34Q150 0 116 0H84Q112-10 112-40Z','#E4EAF0')
  +rc(-150,-305,300,235,0,C.leaf)+pa('M-150-120Q-60-170 20-120T150-130V-70H-150Z',C.yel)
  +tx('INFINITY',0,-240,56,'#fff')+tx('Probiotics',0,-190,46,'#fff',600)+tx('PLUS',0,-145,42,C.yel)+tx('30 kapsul',0,-84,32,C.ink)}
const caps=(f=C.leaf)=>rc(-80,-34,160,68,34,'#fff')+pa('M0-34H46A34 34 0 0 1 46 34H0Z',f)+rc(-52,-22,100,11,6,'#ffffff99');
function bug(c,t,ph){const w=Math.sin(t*5+ph);return `<g transform="rotate(${w*9}) translate(0 ${w*10})">`+ln('M-48 42q-14 22-4 40M0 50q-8 22 2 40M48 42q14 22 4 40',c,9)+rc(-78,-52,156,104,52,c)+rc(-58,-40,80,14,7,'#fff6')+el(-24,-2,9,12,C.ink)+el(24,-2,9,12,C.ink)+pa('M-14 14Q0 20 14 14Q8 34 0 34Q-8 34-14 14Z','#7A2230')+el(-44,16,9,6,'#fff7')+el(44,16,9,6,'#fff7')+'</g>'}
const leafy=()=>pa('M0 60C-90 40-90-60 0-90C90-60 90 40 0 60Z',C.leaf)+ln('M0 95V-60M0 20L-36-10M0 20L36-10M0-15L-26-40M0-15L26-40','#8FD9B2',7);
const glass=(l=.35)=>pa('M-58-90H58L44 90H-44Z','#ffffffcc',`stroke="#8CC5E8" stroke-width="8"`)+pa(`M${-lerp(44,56,l)} ${lerp(84,-84,l)}H${lerp(44,56,l)}L41 85H-41Z`,'#58B4EA');
const clock=t=>el(0,0,92,92,'#fff',`stroke="${C.coral}" stroke-width="14"`)+[0,90,180,270].map(a=>`<rect x="-4" y="-74" width="8" height="16" fill="${C.ink}" transform="rotate(${a})"/>`).join('')+`<path d="M0 0V-42" stroke="${C.ink}" stroke-width="12" stroke-linecap="round" transform="rotate(${lerp(-150,-30,io(P(t,4.7,.8)))})"/><path d="M0 0V-60" stroke="${C.coral}" stroke-width="8" stroke-linecap="round" transform="rotate(${lerp(-1440,0,io(P(t,4.7,.8)))})"/>`+el(0,0,9,9,C.ink);
function plate(veg){let r=el(0,30,190,42,'#0002')+el(0,10,190,58,'#fff')+el(0,4,150,40,'#E9EDF2');
  if(veg)r+=g(-70,-30,.62,-22,leafy())+g(72,-28,.6,24,leafy())+g(0,-48,.72,0,leafy())+pa('M-95 8Q-60-50-5 8Z','#fff')+el(55,-2,30,20,C.coral)+el(98,4,22,15,C.yel);
  else r+=pa('M-125 8Q-95-120 0-120Q95-120 125 8Q0 40-125 8Z','#FFFDF6')+[[-60,-40],[-20,-85],[25,-55],[60,-25],[-15,-25]].map(p=>rc(p[0],p[1],20,8,4,'#E8DFC8')).join('')+g(92,-22,1,-18,rc(-52,-24,104,48,24,'#A9562B')+ln('M-30-8h40','#C97A48',7))+el(-104,0,34,22,C.coral);return r}
const rays=(cx,cy,c,t)=>`<g transform="translate(${cx} ${cy}) rotate(${t*7})">`+Array.from({length:12},(_,i)=>`<path d="M0 0L-150-1600H150Z" fill="${c}" transform="rotate(${i*30})"/>`).join('')+'</g>';
const bg=c=>rc(0,0,W,H,0,c);
const note=()=>tx('Suplemen kesihatan, bukan ubat. Kesan setiap individu berbeza.',W/2,1500,30,C.ink,600)+tx('Gambar botol ialah ilustrasi.',W/2,1540,28,C.ink,600);

const RED='#E0483B',BLU='#3E8EDE';
const tick=(r=44)=>el(0,0,r,r,C.leaf)+g(0,0,r/44,0,ln('M-19 1L-5 16L21-14','#fff',11));
const cross=(r=44)=>el(0,0,r,r,RED)+g(0,0,r/44,0,ln('M-15-15L15 15M15-15L-15 15','#fff',11));
const jar=()=>el(0,6,150,18,'#0002')+rc(-90,-420,180,84,18,'#fff')+rc(-90,-352,180,16,6,'#DDE3EA')+pa('M-85-336H85Q140-322 140-270V-34Q140 0 106 0H-106Q-140 0-140-34V-270Q-140-322-85-336Z',C.sageD)+rc(-140,-255,280,190,0,'#fff')+tx('SUPLEMEN',0,-170,46,C.ink)+rc(-90,-145,180,14,7,'#D5DCE4')+rc(-65,-117,130,14,7,'#D5DCE4');
const num=(n,t,s)=>pop(t,s,120,205,el(0,0,68,68,C.coral)+tx(n,0,30,88,'#fff'));
const phone=c=>rc(-190,-330,380,660,52,C.ink)+rc(-170,-300,340,600,34,'#fff')+c+rc(-45,-318,90,10,5,'#ffffff55');
const mag=()=>ln('M62 62L130 130','#8A5330',34)+el(0,0,88,88,'#ffffff22',`stroke="${C.ink}" stroke-width="18"`);
const holo=t=>rc(-170,-75,340,150,26,'#DCE3EA',`stroke="#A9B4C2" stroke-width="5"`)+`<g opacity=".85">`+['#8EE3C8','#A8C8FF','#E3B1F2','#FFE08A'].map((c,i)=>pa(`M${-150+i*32+Math.sin(t*3)*8} -60h26l-18 120h-26Z`,c)).join('')+'</g>'+rc(10,-55,110,110,10,'#fff')+Array.from({length:36},(_,i)=>((i*7+(i*i)%5)%3?rc(16+(i%6)*17,-49+(i/6|0)*17,14,14,2,C.ink):'')).join('')+el(145,0,10,40,C.yel);
const foot=(t,s,a)=>t<s?'':g(W/2,1440,back(P(t,s,.4)),0,rc(-430,-58,860,116,58,C.ink)+tx(a,0,17,50,'#fff'));

const banana=()=>ln('M-70-30Q-20 60 75 10','#F2B91E',50)+ln('M-66-34Q-16 40 70 4','#FFD95A',18)+ln('M-74-40l-8-16','#7A5A1E',14);
const onion=()=>pa('M0-80Q14-50 55-22Q95 30 45 66Q0 84-45 66Q-95 30-55-22Q-14-50 0-80Z','#C77BA6')+ln('M0-60Q-50 0-20 66M0-60Q50 0 20 66','#E3AFCB',7);
const oat=()=>pa('M-85-15H85Q80 70 0 72Q-80 70-85-15Z','#4FA3DE')+el(0,-15,85,24,'#F3E2BE')+[[-40,-18],[-10,-10],[20,-20],[48,-12]].map(p=>el(p[0],p[1],13,7,'#D9B878')).join('');
const yog=()=>pa('M-60-50H60L46 72H-46Z','#D3E9FA')+rc(-70,-70,140,28,10,'#4FA3DE')+tx('YOGURT',0,24,28,'#4FA3DE');
const kim=()=>rc(-55,-50,110,122,20,'#F3B0A0')+rc(-48,-10,96,74,14,'#D9503F')+rc(-60,-74,120,30,10,'#fff')+tx('KIMCHI',0,38,28,'#fff');
const food=(ic,s)=>rc(-145,-150,290,300,40,'#fff')+g(0,-28,1.05,0,ic)+tx(s,0,122,44,C.ink);

const T=[0,4,9,14,19.2,24.4],circ=c=>el(540,880,440,440,c||'#ffffff66');
const step=(i,b,h,ft,art,z)=>({s:T[i],c:t=>bg(b)+circ()+art(t,t-T[i])+num(i,t,T[i]+.2)+head(t,T[i]+.2,T[i+1]+.4,h,{dx:75,z:z||108,y:240})+foot(t,T[i]+1.8,ft)});
const rows=(h,L)=>({s:T[4],c:t=>bg('#35305E')+rays(540,980,'#3D3769',t)+L.map((q,i)=>pop(t,T[4]+1+i*.8,540,700+i*235,rc(-440,-92,880,184,44,C.cream)+g(-345,0,1.2,0,tick())+tx(q,-265,17,50,C.ink,800,'start'))).join('')+head(t,T[4]+.2,T[5]+.4,h,{z:116,y:290,col:'#fff'})});
const cta=(h,ic,ft)=>({s:T[5],c:t=>bg('#FF8F6B')+rays(560,1000,'#FF9E7D',t)+g(700,760,1,0,ina({t,mood:'happy',L:[-230,250,-215,120],R:[210,330,100,400],tilt:Math.sin(t*4)*3}))+pop(t,T[5]+.7,275,900,g(0,-Math.abs(Math.sin(t*5))*18,1.4,0,ic))+pop(t,T[5]+1.4,540,1550,rc(-440,-62,880,124,62,C.ink)+tx(ft,0,18,52,'#fff'))+head(t,T[5]+.2,40,h,{z:116,y:270,col:'#fff'})});
const save=rc(-95,-95,190,190,44,'#fff')+pa('M-42-62H42V58L0 26L-42 58Z',C.yel,`stroke="${C.ink}" stroke-width="10" stroke-linejoin="round"`);
const chat=pa('M-110-85H110Q140-85 140-55V45Q140 75 110 75H-20L-75 130V75H-110Q-140 75-140 45V-55Q-140-85-110-85Z','#fff')+tx('1 2 3',0,24,80,C.coral);

const pie=(t,a,b,c,hl)=>{const q=(d,f,p,k)=>p<=0?'':g(0,0,Math.max(.01,back(p))*(hl==k?1+.03*Math.sin(t*6):1),0,pa(d,f));
 let r=el(0,30,400,390,'#0001')+el(0,0,395,395,'#fff')+el(0,0,350,350,'#EDF1F5')
 +q('M-8-8V-330A330 330 0 0 0-330-8Z','#FFF3D6',a,1)+q('M-8 8H-330A330 330 0 0 0-8 330Z','#F7C3A8',b,2)+q('M8-330A330 330 0 0 1 8 330Z','#BFE8C8',c,3);
 if(a>.6)r+=g(-140,-120,1,0,pa('M-105 45Q-85-65 0-65Q85-65 105 45Q0 75-105 45Z','#fff')+[[-50,0],[0,-35],[40,0],[-10,20]].map(p=>rc(p[0],p[1],20,8,4,'#E8DFC8')).join(''));
 if(b>.6)r+=g(-150,140,1,-10,pa('M-90 0Q-40-60 40-30L85-55V55L40 30Q-40 60-90 0Z','#4FA3DE')+el(-52,-8,8,8,C.ink)+ln('M-10-20q15 20 0 40',"#2F7FB8",7));
 if(c>.6)r+=g(130,-140,1.15,15,leafy())+g(190,60,.95,-20,leafy())+el(95,165,55,52,C.coral)+el(85,150,14,10,'#fff6')+g(205,-30,1,0,'')+ln('M60 0L125 40','#F2792B',34);
 return r};
const tag=(x,y,a,b,c)=>rc(x-190,y-74,380,148,40,c)+tx(a,x,y-4,60,'#fff')+tx(b,x,y+48,40,'#fff',600);
const S=[
{s:0,c:t=>bg('#FFE2B8')+rays(540,1000,'#FFEBCB',t)+rc(0,1300,W,700,0,'#E9A86B')+g(540,1060,1+.02*Math.sin(t*4),0,el(0,40,400,120,'#0002')+g(0,0,2.1,0,plate(0)))+g(540,690+Math.sin(t*3)*14,1,0,tx('Sayur mana?',0,0,84,C.coral))+head(t,0,4.3,['Pinggan korang','*cukup_sayur?*'],{z:120,y:260,instant:1})},
step(1,C.mint,['*Suku* nasi'],'Atau mi, roti, ubi',(t,u)=>g(540,880,1.05,0,pie(t,P(t,T[1]+.8,.5),0,0,1))),
step(2,'#CFE9FA',['*Suku* protein'],'Ikan, ayam, telur, tempe',(t,u)=>g(540,880,1.05,0,pie(t,1,P(t,T[2]+.6,.5),0,2))),
step(3,'#FFD9CF',['*Separuh* sayur'],'Campur dengan buah',(t,u)=>g(540,880,1.05,0,pie(t,1,1,P(t,T[3]+.6,.5),3)),100),
{s:T[4],c:t=>bg('#35305E')+rays(540,980,'#3D3769',t)+pop(t,T[4]+.4,460,900,g(0,0,.95,0,pie(t,1,1,1,0)))+pop(t,T[4]+1.6,920,1120,g(0,0,1.25,0,glass(.85)))+pop(t,T[4]+2.4,540,1410,rc(-440,-62,880,124,62,C.cream)+tx('Dan minum air kosong',0,18,54,C.ink))+head(t,T[4]+.2,T[5]+.4,['Ingat:','*suku_suku_separuh*'],{z:104,y:270,col:'#fff'})},
cta(['Cuba *malam_ni*','satu pinggan je'],save,'Ada penyakit? Ikut doktor')
];
function render(t){let i=S.length-1;while(S[i].s>t)i--;let r='';const p=P(t,S[i].s,.42);
  if(i&&p<1)r+=S[i-1].c(t)+`<defs><clipPath id="c"><circle cx="540" cy="960" r="${io(p)*1120}"/></clipPath></defs><g clip-path="url(#c)">${S[i].c(t)}</g>`;else r=S[i].c(t);
  document.getElementById('v').innerHTML=r}
