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
    const sp=z*.25,wd=ws.map(w=>mw(w.w,z)),tot=wd.reduce((a,b)=>a+b)+sp*(ws.length-1);let x=W/2-tot/2,y=y0+i*z*1.16;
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
const TEAL='#12908E';
function bottle(){const hx=(x,y,r)=>`<path d="${[0,1,2,3,4,5].map(k=>(k?'L':'M')+(x+r*Math.cos(k*Math.PI/3)).toFixed(1)+' '+(y+r*Math.sin(k*Math.PI/3)).toFixed(1)).join('')}Z" fill="none" stroke="#9CCFD2" stroke-width="3"/>`;
  return el(0,6,160,20,'#0002')
  +pa('M-108-400H108V-368Q150-345 150-300V-40Q150 0 108 0H-108Q-150 0-150-40V-300Q-150-345-108-368Z','#5A2A0E')
  +pa('M-92-392H-60V-362Q-112-338-122-300H-138Q-134-342-92-364Z','#A8642C')+pa('M60-372Q120-348 126-306H104Q96-340 52-360Z','#7E4419')
  +rc(-128,-486,256,92,14,'#F4F6F8')+rc(-128,-412,256,18,8,'#D5DBE1')+Array.from({length:17},(_,k)=>rc(-116+k*14,-474,5,58,2,'#DDE2E8')).join('')
  +rc(-150,-290,300,238,0,'#fff')+rc(-150,-290,300,16,0,TEAL)+rc(-150,-68,300,16,0,TEAL)
  +el(-62,-104,28,28,'#D9DEF3')+el(38,-122,34,34,'#D3DBF2')+el(4,-124,20,20,'#E6D6EE')+hx(48,-120,18)+hx(98,-150,10)+hx(-112,-232,12)+hx(112,-236,10)+hx(88,-92,9)
  +ln('M0-232C-16-256-52-256-52-232S-16-208 0-232','#1E78B4',11)+ln('M0-232C16-256 52-256 52-232S16-208 0-232','#3E9A4A',11)+rc(-62,-243,124,22,4,'#fff')+tx('INFINITY',0,-224,26,'#1D2530',600)
  +tx('Probiotics Plus',0,-168,39,TEAL)+tx('30 vegetable capsules',0,-77,21,C.ink,600)}
const caps=(f='#E9DFC8')=>rc(-80,-34,160,68,34,'#fff')+pa('M0-34H46A34 34 0 0 1 46 34H0Z',f)+rc(-52,-22,100,11,6,'#ffffff99');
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
const S=[
{s:0,c:t=>{const z=1+t*.012;let r=bg('#FFE2B8')+rc(0,1330,W,600,0,'#E9A86B')+rc(0,1318,W,24,0,'#fff8')
  +rc(70,620,300,360,24,'#fff')+rc(90,640,260,320,12,'#A9DDF3')+el(180,900,90,40,'#fff')+rc(213,640,14,320,0,'#fff')+rc(90,793,260,14,0,'#fff')
  +g(850,700,1,0,rc(-90,-110,180,220,14,C.coral)+rc(-72,-92,144,184,8,C.cream)+g(0,15,.8,0,leafy()));
  const pf=.5+.5*Math.sin(t*4);
  r+=[0,1,2].map(i=>{const q=((t*.8+i/3)%1);return `<circle cx="400" cy="1175" r="${165+q*80}" fill="none" stroke="${C.coral}" stroke-width="9" stroke-dasharray="36 32" opacity="${.75*(1-q)}"/>`}).join('');
  r+=g(400,790,1.0,0,ina({t,mood:'sad',puff:.5+pf*.5,L:[-215,300,-95,400],R:[215,300,95,400],tilt:Math.sin(t*2)*3}));
  r+=el(790,1535,190,24,'#0002')+rc(772,1270,36,260,10,'#8A5330')+rc(690,1515,200,24,12,'#8A5330')+el(790,1262,235,48,'#A9683E')+el(790,1250,235,46,'#C98350')+g(790,1225,1,0,plate(0));
  return `<g transform="translate(540 1000) scale(${z}) translate(-540 -1000)">${r}</g>`+head(t,0,3.7,['Baru makan sikit,','perut dah rasa','*penuh?*'],{z:112,y:225,instant:1})}},
{s:3.2,c:t=>{let r=bg('#35305E')+g(870,560,1,0,el(0,0,70,70,'#FFE9A8')+el(28,-18,60,60,'#35305E'))+[[120,560],[300,480],[660,500],[200,760],[960,760],[90,960]].map((p,i)=>el(p[0],p[1],5+2*Math.sin(t*4+i),5+2*Math.sin(t*4+i),'#fff')).join('')+rc(0,1400,W,520,0,'#262148');
  r+=g(540,760,.95,0,ina({t,mood:'sad',L:[-190,330,-70,390],R:[190,330,70,390],tilt:-4}));
  const card=(ic,s)=>rc(-150,-165,300,330,40,C.cream)+g(0,-40,1,0,ic)+tx(s,0,130,42,C.ink);
  r+=pop(t,4.6,205,770,card(clock(t),'Makan lewat'),-5)+pop(t,5.6,850,870,card(g(0,0,.95,0,leafy())+ln('M-85 75L85-85',C.coral,16),'Kurang sayur'),5)+pop(t,6.6,215,1200,card(glass(lerp(.9,.18,io(P(t,6.8,.7)))),'Kurang air'),-3);
  return r+head(t,3.3,8.5,['Kak_Ina pun','*sama*'],{z:116,y:265,col:'#fff'})}},
{s:8,c:t=>{let r=bg(C.mint)+el(540,1000,430,430,'#ffffff77')+rc(0,1240,W,700,0,'#8CCBA8');
  r+=pop(t,8.3,460,1110,g(0,0,1.7,0,plate(1)))+pop(t,8.7,860,1080,g(0,0,1.35,0,glass(.85)));
  return r+head(t,8.2,10.7,['Jaga makan','*dulu*'],{z:124,y:300})}},
{s:10.2,c:t=>{const z=lerp(.8,1,out(P(t,10.2,.8)));let r=bg('#FFC9BC')+el(540,970,620,620,'#FFB5A5');
  const d='M250 640H780Q900 640 900 750T780 860H320Q200 860 200 970T320 1080H780Q900 1080 900 1190T780 1300H480Q400 1300 400 1400V2000';
  r+=`<g transform="translate(540 970) scale(${z}) translate(-540 -970)">`+ln(d,'#D9604F',196)+ln(d,'#F58E7C',168)+ln(d,'#FFA796',90);
  const c=[C.leaf,C.yel,'#4FA3DE','#A36BD0','#F2792B','#22A6A0'],p=[[360,640],[640,640],[790,860],[410,860],[400,1080],[720,1080]];
  p.forEach((q,i)=>r+=pop(t,10.8+i*.16,q[0]+Math.sin(t*1.5+i)*14,q[1],bug(c[i],t,i*1.3)));
  return r+'</g>'+head(t,10.4,13.5,['Usus ada','*bakteria_baik*','yang perlu dijaga'],{z:98,y:210})}},
{s:13,c:t=>{const m=io(P(t,17.9,.5));let r=bg('#FFF0C9')+rays(540,830,'#FFE3A0',t);
  const by=lerp(980,1010,m),bx=lerp(540,310,m);
  r+=pop(t,13.2,bx,by,g(0,0,1.02,Math.sin(t*2)*1.5,bottle()),0,.6);
  const n=['L. acidophilus','L. casei','L. plantarum','L. rhamnosus','B. longum','S. thermophilus'],c=[C.leaf,C.coral,'#4FA3DE','#A36BD0','#F2792B','#22A6A0'];
  if(m<1)r+=`<g opacity="${1-m}">`+n.map((s,i)=>pop(t,14.9+i*.22,i%2?752:308,1080+(i>>1)*112,rc(-212,-47,424,94,47,'#fff')+el(-164,0,36,36,c[i])+tx(i+1,-164,16,46,'#fff')+tx(s,-114,14,38,C.ink,600,'start'))).join('')+pop(t,16.5,540,1410,rc(-240,-42,480,84,42,C.leaf)+tx('+ Inulin (prebiotik)',0,15,42,'#fff'))+'</g>';
  if(t>18.1)r+=pop(t,18.2,740,700,rc(-215,-175,430,350,44,'#fff')+rc(-185,-150,370,200,30,'#BFE8D2')+g(0,-55+Math.sin(t*4)*6,1.55,-18,caps())+tx('1 kapsul sehari',0,115,50,C.ink))+pop(t,19.1,740,1100,rc(-215,-175,430,350,44,'#fff')+g(0,-35,.9,0,plate(1))+tx('Lepas makan',0,115,50,C.ink));
  return r+note()+head(t,13.2,14.8,['Infinity','*Probiotics_Plus*'],{z:112,y:265})+head(t,14.8,18,['*6_strain* probiotik','+ inulin'],{z:104,y:265})+head(t,18,21.5,['Sehari *sebiji,*','lepas makan'],{z:112,y:265})}},
{s:21,c:t=>{let r=bg('#CFE9FA')+el(540,1000,560,560,'#ffffff66');
  let c=rc(-330,-370,660,800,44,'#fff')+pa('M-330-250V-326Q-330-370-286-370H286Q330-370 330-326V-250Z',C.coral)+tx('30 HARI',0,-285,74,'#fff')+rc(-210,-410,24,80,12,C.ink)+rc(186,-410,24,80,12,C.ink);
  for(let i=0;i<30;i++){const x=-250+(i%5)*125,y=-185+(i/5|0)*108,p=back(P(t,21.7+i*.055,.22));c+=rc(x-46,y-42,92,84,18,'#EEF3F7')+tx(i+1,x,y+13,38,'#A9B4C2',600)+(p>0?g(x,y,p,0,rc(-46,-42,92,84,18,C.leaf)+ln('M-20 0L-5 16L22-15','#fff',11)):'')}
  r+=pop(t,21.15,450,890,c,-2)+pop(t,21.5,830,1410,g(0,0,.82,4,bottle()));
  return r+note()+head(t,21.2,25.5,['30 biji,','cukup *sebulan*'],{z:116,y:250})}},
{s:25,c:t=>{let r=bg('#FF8F6B')+rays(560,1000,'#FF9E7D',t);
  r+=g(690,690,1.0,0,ina({t,mood:'happy',L:[-190,300,-134,350],R:[210,330,110,400],tilt:Math.sin(t*4)*3,hold:g(-208,440,.52,-6,bottle())+el(-134,350,31,31,C.skin)}));
  const b=Math.abs(Math.sin(t*5))*22;
  const bag=pa('M-95-60H95L112 105Q112 125 92 125H-92Q-112 125-112 105Z',C.yel,`stroke="${C.ink}" stroke-width="10" stroke-linejoin="round"`)+ln('M-45-25V-75Q-45-125 0-125T45-75V-25',C.ink,12);
  r+=pop(t,25.9,235,920,g(0,-b*.5,1.25,Math.sin(t*6)*4,bag));
  if(t>26.3)r+=g(235,1130+b,1,0,pa('M-38 0H38V150H92L0 260L-92 150H-38Z','#fff',`stroke="${C.ink}" stroke-width="10" stroke-linejoin="round"`));
  r+=rc(90,1462,900,96,30,'#FFF4DFee')+note();
  return r+head(t,25.2,40,['Nak tengok','harga hari ni?'],{z:104,y:215,col:'#fff'})+head(t,26,40,['Tekan *beg_kuning*'],{z:104,y:480,col:'#fff'})}}
];
function render(t){let i=S.length-1;while(S[i].s>t)i--;let r='';const p=P(t,S[i].s,.42);
  if(i&&p<1)r+=S[i-1].c(t)+`<defs><clipPath id="c"><circle cx="540" cy="960" r="${io(p)*1120}"/></clipPath></defs><g clip-path="url(#c)">${S[i].c(t)}</g>`;else r=S[i].c(t);
  document.getElementById('v').innerHTML=r}
