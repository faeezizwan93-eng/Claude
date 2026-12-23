const TEAL='#12908E';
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
function bottle(){const hx=(x,y,r)=>`<path d="${[0,1,2,3,4,5].map(k=>(k?'L':'M')+(x+r*Math.cos(k*Math.PI/3)).toFixed(1)+' '+(y+r*Math.sin(k*Math.PI/3)).toFixed(1)).join('')}Z" fill="none" stroke="#9CCFD2" stroke-width="3"/>`;
  return el(0,6,160,20,'#0002')
  +pa('M-108-400H108V-368Q150-345 150-300V-40Q150 0 108 0H-108Q-150 0-150-40V-300Q-150-345-108-368Z','#5A2A0E')
  +pa('M-92-392H-60V-362Q-112-338-122-300H-138Q-134-342-92-364Z','#A8642C')+pa('M60-372Q120-348 126-306H104Q96-340 52-360Z','#7E4419')
  +rc(-128,-486,256,92,14,'#F4F6F8')+rc(-128,-412,256,18,8,'#D5DBE1')+Array.from({length:17},(_,k)=>rc(-116+k*14,-474,5,58,2,'#DDE2E8')).join('')
  +rc(-150,-290,300,238,0,'#fff')+rc(-150,-290,300,16,0,TEAL)+rc(-150,-68,300,16,0,TEAL)
  +el(-62,-104,28,28,'#D9DEF3')+el(38,-122,34,34,'#D3DBF2')+el(4,-124,20,20,'#E6D6EE')+hx(48,-120,18)+hx(98,-150,10)+hx(-112,-232,12)+hx(112,-236,10)+hx(88,-92,9)
  +ln('M0-232C-16-256-52-256-52-232S-16-208 0-232','#1E78B4',11)+ln('M0-232C16-256 52-256 52-232S16-208 0-232','#3E9A4A',11)+rc(-62,-243,124,22,4,'#fff')+tx('INFINITY',0,-224,26,'#1D2530',600)
  +tx('Probiotics Plus',0,-168,39,TEAL)+tx('30 vegetable capsules',0,-77,21,C.ink,600)}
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

// ---- engine: a video is data (spec), drawn from characters, props and backdrops ----
const fit=(s,mx,z)=>{const w=mw(s,z);return w>mx?z*mx/w:z};
const tf=(s,x,y,mx,z,f,w)=>tx(s,x,y,fit(s,mx,z),f,w);
const CH={w1:{h:'#1E8C93',hd:'#156E74',top:'#F3C9B8',td:'#DFA893',low:'#2F5C97'},w2:{h:'#8E3B63',hd:'#6F2A4C',top:'#5FA8A0',td:'#478780',low:'#6F2A4C'},w3:{h:'#E8B23A',hd:'#C08D20',top:'#7C5CBF',td:'#614699',low:'#3B2C66'},
nek:{h:'#C9B6DD',hd:'#A78FC2',top:'#B65C7A',td:'#96465F',low:'#5B3A50',g:1,old:1},m1:{m:1,hair:'#2A1E1A',top:'#F2784B',td:'#D35F35',low:'#33406E'},m2:{m:1,hair:'#2A1E1A',top:'#3E8EDE',td:'#2C70B8',low:'#3A3A4A',g:1},atuk:{m:1,hair:'#C9C9CF',kop:1,top:'#9A6B43',td:'#7D5432',low:'#3F3A36',g:1,old:1}};
Object.assign(CH,{m3:{m:1,hair:'#2A1E1A',top:'#1E9C8E',td:'#157A6F',low:'#4A3B2E',bd:1},m4:{m:1,hair:'#2A1E1A',top:'#7C5CBF',td:'#614699',low:'#2F3A4F',cap:'#F2B91E'}});
const PO={rest:[[-150,300,-110,410],[150,300,110,410]],hold:[[-170,300,-60,360],[170,300,60,360]],wave:[[-150,300,-110,410],[230,250,215,90]],up:[[-230,250,-215,90],[230,250,215,90]],r:[[-150,300,-110,410],[220,290,270,200]],l:[[-220,290,-270,200],[150,300,110,410]],think:[[-170,300,-40,330],[185,330,62,225]],hip:[[-250,280,-125,360],[250,280,125,360]],shrug:[[-210,330,-250,220],[210,330,250,220]]};
function person(k,t,mood,pose,ph=0){const c=CH[k],q=PO[pose]||PO.rest;t+=ph;const L=q[0].slice(),R=q[1].slice(),sw=Math.sin(t*5)*14;
 if(pose=='wave'||pose=='up'){R[2]+=sw*1.4;if(pose=='up')L[2]-=sw*1.4}else if(pose=='r')R[3]+=sw*.6;else if(pose=='l')L[3]+=sw*.6;else if(pose=='shrug'){L[3]+=sw*.5;R[3]+=sw*.5}
 const arm=(sx,a)=>ln(`M${sx} 185Q${a[0]} ${a[1]} ${a[2]} ${a[3]}`,c.td,56)+el(a[2],a[3],31,31,C.skin);
 let b=el(0,760,180,22,'#0002');
 if(c.m)b+=rc(-88,715,82,40,18,C.ink)+rc(6,715,82,40,18,C.ink)+pa('M-112 500H112L92 730H10L0 580L-10 730H-92Z',c.low)+pa('M-95 140Q0 105 95 140Q132 165 134 330L130 540H-130L-134 330Q-132 165-95 140Z',c.top)+ln('M0 150V535',c.td,6)+[210,290,370,450].map(y=>el(0,y,7,7,'#fff')).join('')+rc(-34,100,68,60,20,C.skinD);
 else b+=rc(-75,715,62,38,18,C.ink)+rc(13,715,62,38,18,C.ink)+pa('M-120 480H120L138 725Q0 748-138 725Z',c.low)+pa('M-95 130Q0 90 95 130Q135 160 140 340L160 560Q0 595-160 560L-140 340Q-135 160-95 130Z',c.top)+[[-90,500],[0,525],[90,500],[-70,380],[70,380],[0,430]].map(p=>g(p[0],p[1],1,0,[0,90,180,270].map(a=>el(9*Math.cos(a/57.3),9*Math.sin(a/57.3),6,6,'#ffffffaa')).join(''))).join('');
 let f;
 if(c.m){f=el(-92,14,20,26,C.skinD)+el(92,14,20,26,C.skinD)+pa('M-90-20C-90-110 90-110 90-20C96 70 60 118 0 118C-60 118-96 70-90-20Z',C.skin);
  f+=c.kop?pa('M-94-34L-84-122Q0-140 84-122L94-34Q0-58-94-34Z','#2B2B33')+rc(-98,-34,16,40,8,c.hair)+rc(82,-34,16,40,8,c.hair):pa('M-98-8C-112-130 112-140 98-8Q86-50 48-62Q-20-40-70-60Q-90-40-98-8Z',c.hair)}
 else f=pa('M-128 10C-135-150 135-150 128 10C130 90 160 150 128 205Q60 262 0 268Q-60 262-128 205C-160 150-130 90-128 10Z',c.h)+pa('M-95 105Q0 190 100 100Q80 200-40 245Q-10 180-95 105Z',c.hd)+el(0,8,87,96,c.hd)+el(0,12,80,88,C.skin);
 if(c.cap)f+=pa('M-96-26C-100-130 100-130 96-26Q0-54-96-26Z',c.cap)+pa('M-20-44Q90-56 142-14Q70-34-20-28Z','#D79E18');
 if(c.bd)f+=pa('M-88 20Q-84 112 0 120Q84 112 88 20Q74 84 40 88Q0 36-40 88Q-74 84-88 20Z',C.ink,'opacity=".85"');
 const bl=(t%2.9)>2.78;f+=bl?ln('M-46 2h28M18 2h28',C.ink,7):el(-32,2,10,13,C.ink)+el(32,2,10,13,C.ink)+el(-29,-2,3.5,4,'#fff')+el(35,-2,3.5,4,'#fff');
 if(c.g)f+=[-33,33].map(x=>`<circle cx="${x}" cy="3" r="27" fill="#ffffff22" stroke="${C.ink}" stroke-width="6"/>`).join('')+ln('M-6 0h12',C.ink,6);
 f+=el(-52,38,15,9,'#F26B4E55')+el(52,38,15,9,'#F26B4E55')+ln('M-4 20q5 8 9 0',C.skinD,5);
 const talk=1+.35*Math.sin(t*13);
 if(mood=='sad')f+=ln('M-50-30L-20-42M50-30L20-42',C.ink,7)+ln('M-20 62Q0 44 20 62',C.ink,7);
 else if(mood=='mad')f+=ln('M-52-42L-18-26M52-42L18-26',C.ink,8)+rc(-20,48,40,14*talk+6,9,'#7A2230');
 else if(mood=='wow')f+=ln('M-50-44Q-33-56-18-44M50-44Q33-56 18-44',C.ink,7)+el(0,60,14,17*talk,'#7A2230');
 else if(mood=='happy')f+=ln('M-48-34Q-33-46-18-34M48-34Q33-46 18-34',C.ink,7)+pa(`M-27 44Q0 52 27 44Q18 ${68+10*talk} 0 ${68+10*talk}Q-18 ${68+10*talk}-27 44Z`,'#7A2230');
 else f+=ln('M-48-32Q-33-39-18-32M48-32Q33-39 18-32',C.ink,7)+ln('M-18 54Q0 64 18 54',C.ink,7);
 return b+arm(-105,L)+arm(105,R)+`<g transform="translate(0 ${Math.sin(t*3)*4}) rotate(${mood=='happy'?Math.sin(t*4)*3:Math.sin(t*2)*2})">${f}</g>`}
const box=()=>el(0,6,130,16,'#0002')+rc(-105,-330,210,330,8,'#fff','stroke="#DCE3EA" stroke-width="4"')+rc(-105,-330,210,22,6,'#1D9AA6')+rc(-105,-20,210,20,6,'#1D9AA6')+tx('INFINITY',0,-245,38,'#1D9AA6')+tx('Probiotics Plus',0,-195,28,'#168C95')+el(-40,-100,34,34,'#C9C7F0')+el(30,-120,44,44,'#D9D8F6')+tx('30 kapsul',0,-38,24,C.ink,600);
const card=(c,w=220,h=220)=>rc(-w/2,-h/2,w,h,36,'#fff')+c;
const bagY=()=>pa('M-95-60H95L112 110Q112 130 90 130H-90Q-112 130-112 110Z',C.yel,`stroke="${C.ink}" stroke-width="12" stroke-linejoin="round"`)+ln('M-45-30V-75Q-45-125 0-125Q45-125 45-75V-30',C.ink,14)+ln('M-40 40Q0 85 40 40',C.ink,12);
const PR={plate:()=>plate(0),veg:()=>plate(1),glass:()=>glass(.85),clock:()=>clock(99),jar:()=>g(0,190,.9,0,jar()),mag,banana,onion,oat,yog,caps:()=>caps('#E9A24A'),leaf:leafy,tick:()=>tick(70),cross:()=>cross(70),box:()=>g(0,160,1,0,box()),
q:()=>tx('?',0,70,230,C.coral),
laci:()=>rc(-150,-110,300,230,16,'#A9683E')+rc(-130,-90,260,90,10,'#8A5330')+rc(-130,14,260,90,10,'#C98A5A')+rc(-30,50,60,14,7,C.yel)+[-80,-20,45,95].map((x,i)=>rc(x-22,-150+i%2*14,44,84,10,['#fff','#3E8EDE','#F26B4E','#2F9E6E'][i])).join(''),
serbuk:()=>pa('M-60-90H60L48 110H-48Z','#ffffffcc','stroke="#8CC5E8" stroke-width="8"')+pa('M-55-20H55L46 104H-46Z','#E9C79A')+rc(-70,-120,140,36,12,C.coral)+[[-20,20],[15,50],[-5,75]].map(p=>el(p[0],p[1],9,9,'#C79A62')).join(''),
luggage:()=>rc(-110,-70,220,190,24,C.coral)+ln('M-45-70V-115H45V-70',C.ink,14)+rc(-70,-70,18,190,0,'#D3573C')+rc(52,-70,18,190,0,'#D3573C')+el(-70,130,16,16,C.ink)+el(70,130,16,16,C.ink),
cal:()=>rc(-120,-110,240,230,22,'#fff')+rc(-120,-110,240,62,22,C.coral)+Array.from({length:15},(_,i)=>rc(-98+(i%5)*42,-30+(i/5|0)*46,30,32,7,i<9?C.leaf:'#E3E8EE')).join(''),
parcel:()=>rc(-130,-80,260,190,12,'#C99763')+rc(-24,-80,48,190,0,'#E8C99A')+rc(40,30,70,50,6,'#fff')+ln('M50 46h50M50 62h34',C.ink,5),
coin:()=>[0,1,2].map(i=>g(-60+i*60,30-i*30,1,0,el(0,0,62,62,C.yel,'stroke="#D79E18" stroke-width="9"')+tx('RM',0,17,46,'#9A6A00'))).join(''),
kopi:()=>pa('M-80-50H60V50Q60 90 20 90H-40Q-80 90-80 50Z','#fff')+ln('M60-25Q110-25 105 15Q100 50 60 48','#fff',18)+el(-10,-50,70,16,'#6B3E22')+ln('M-35-85q14-20 0-42M10-85q14-20 0-42','#ffffffbb',9),
maggi:()=>pa('M-110-10H110Q100 100 0 105Q-100 100-110-10Z',C.coral)+el(0,-10,110,34,'#F7D774')+ln('M-80-12q20-18 40 0t40 0t40 0t40 0','#D79E18',7)+ln('M40-120L10 0M70-118L36 0','#8A5330',10),
laptop:()=>rc(-120,-100,240,160,14,C.ink)+rc(-104,-86,208,132,6,'#CFE9FA')+rc(-150,60,300,24,12,'#9AA4B2')+ln('M-70-40h90M-70-10h130M-70 20h60','#3E8EDE',10),
dumb:()=>rc(-110,-14,220,28,8,'#8792A2')+[-120,84].map(x=>rc(x,-70,40,140,12,C.ink)).join('')+[-150,120].map(x=>rc(x,-46,30,92,10,'#4B5568')).join(''),
cas:()=>g(0,0,.5,0,phone(rc(-90,-110,180,300,30,'#fff',`stroke="${C.ink}" stroke-width="16"`)+rc(-40,-146,80,36,10,C.ink)+rc(-70,30,140,140,16,C.leaf))),
rakam:()=>g(0,0,.5,0,phone(PR.parcel()+el(-110,-235,18,18,RED)+tx('REC',-30,-218,48,RED)+el(0,220,46,46,RED,'stroke="#E9EDF2" stroke-width="14"'))),
alarm:()=>el(-62,-88,34,28,C.coral)+el(62,-88,34,28,C.coral)+clock(99),
label:()=>rc(-120,-140,240,280,18,'#fff')+rc(-120,-140,240,46,18,'#1D9AA6')+ln('M-90-60h120M-90-25h150M-90 10h100M-90 45h140M-90 80h80','#C3CCD6',12),
seal:()=>el(0,20,130,110,'#8A4B14')+el(0,-20,130,80,'#F4F4F2')+tx('SEAL',0,-4,50,'#9AA4B2'),
rak:()=>rc(-170,-150,340,310,14,'#A9683E')+[0,1].map(r=>rc(-150,-130+r*145,300,125,8,'#8A5330')+[0,1,2,3].map(i=>rc(-132+i*70,-100+r*145,50,92,10,['#fff','#3E8EDE','#F2784B','#2F9E6E','#FFC93C','#7C5CBF','#fff','#F3B0C4'][i+r*4])).join('')).join(''),
car:()=>g(0,20,.55,0,el(0,130,330,26,'#0002')+pa('M-310 90V10Q-300-30-240-35L-150-140Q-135-160-105-160H95Q125-160 145-138L225-35Q300-28 310 20V90Z','#2F9E6E')+pa('M-200-35L-125-125H-15V-35Z','#CFE9FA')+pa('M15-35V-125H95Q108-125 120-110L180-35Z','#CFE9FA')+[-180,180].map(x=>el(x,95,62,62,C.ink)+el(x,95,28,28,'#DDE3EA')).join('')),
steto:()=>rc(-110,-120,220,250,28,'#fff')+rc(-50,-146,100,46,14,C.ink)+ln('M-70-60h140M-70-20h140M-70 20h90','#C3CCD6',14)+el(48,72,34,34,BLU)+ln('M34 72l10 12l20-24','#fff',9),
kira:()=>rc(-100,-140,200,280,24,C.ink)+rc(-78,-118,156,62,10,'#BFE8D2')+tx('÷ 30',0,-70,50,C.ink)+Array.from({length:9},(_,i)=>rc(-76+(i%3)*54,-34+(i/3|0)*54,42,42,10,i==8?C.yel:'#fff')).join(''),
gift:()=>rc(-110,-50,220,170,14,C.coral)+rc(-125,-80,250,50,12,'#D3573C')+rc(-20,-80,40,200,0,C.yel)+pa('M0-80Q-90-170-80-90ZM0-80Q90-170 80-90Z',C.yel),
star:()=>g(0,0,1,0,[-110,-55,0,55,110].map((x,i)=>g(x,0,.34,0,pa('M0-90L26-30L90-26L40 16L56 80L0 44L-56 80L-40 16L-90-26L-26-30Z',C.yel,'stroke="#D79E18" stroke-width="8"'))).join('')),
toy:()=>el(-62,-70,34,34,'#C98A5A')+el(62,-70,34,34,'#C98A5A')+el(0,0,100,90,'#C98A5A')+el(0,24,46,34,'#F1D3AE')+el(-34,-14,10,12,C.ink)+el(34,-14,10,12,C.ink)+el(0,10,13,9,C.ink),
hp:()=>g(0,0,.5,0,phone(rc(-140,-240,280,250,24,'#E6F4F5')+g(0,-20,.42,0,bottle())+rc(-140,60,280,30,12,'#D5DCE4')+rc(-140,170,280,80,40,C.yel)+tx('BELI',0,226,54,C.ink))),
bell:()=>g(0,0,.5,0,phone(rc(-145,-160,290,150,28,C.yel)+tx('Suplemen!',0,-95,50,C.ink)+tx('Lepas makan',0,-45,40,C.ink,600))),
nasi:()=>plate(0),bug:()=>bug('#2F9E6E',0,0),bugr:()=>bug('#E0483B',0,0),bag:bagY,
cari:()=>g(0,0,.5,0,phone(rc(-145,-210,290,70,20,'#E9EDF2')+tx('Nombor MAL',0,-162,40,C.ink)+[0,1,2].map(i=>rc(-145,-100+i*100,290,76,16,'#F4F7F9')+ln(`M-120 ${-62+i*100}h${[150,190,120][i]}`,'#C3CCD6',16)).join('')))};
const wall=(a,b,f)=>rc(0,0,W,1330,0,a)+rc(0,1330,W,590,0,f)+rc(0,1318,W,24,0,b);
const win=(x,y,n)=>rc(x,y,230,280,14,'#fff')+rc(x+16,y+16,198,248,6,n?'#26336B':'#BFE4F7')+(n?el(x+150,y+80,30,30,'#FFE9A8'):el(x+80,y+90,44,20,'#fff')+el(x+110,y+80,34,22,'#fff'))+rc(x+107,y+16,16,248,0,'#fff');
const BG={ruang:t=>wall('#FFE0BF','#C98A5A','#D9A06B')+win(60,520)+rc(740,560,250,170,10,'#8A5330')+rc(756,576,218,138,4,'#BFE8D2')+pa('M760 700L830 620L890 680L930 640L970 706V712H760Z','#5FA8A0')+rc(560,1130,560,230,50,'#7FB8C9')+rc(590,1050,500,150,46,'#93C9D8')+rc(520,1140,90,220,40,'#6CA6B8'),
dapur:t=>wall('#D5EFE8','#8A5330','#B9764A')+Array.from({length:7},(_,i)=>rc(0,500+i*118,W,4,0,'#C2E2DA')).join('')+Array.from({length:9},(_,i)=>rc(60+i*118,500,4,820,0,'#C2E2DA')).join('')+rc(0,470,330,250,0,'#C98A5A')+rc(20,490,140,210,8,'#DDA377')+rc(172,490,140,210,8,'#DDA377')+rc(800,480,240,700,24,'#F4F7F9')+rc(800,760,240,8,0,'#D5DCE4')+rc(826,560,14,140,7,'#A9B4C2')+rc(0,1180,W,60,0,'#8A5330')+rc(0,1240,W,680,0,'#A9683E')+[40,390,740].map(x=>rc(x,1290,300,230,14,'#C98A5A')+rc(x+120,1320,60,14,7,C.yel)).join(''),
malam:t=>rc(0,0,W,H,0,'#1F2A5E')+Array.from({length:26},(_,i)=>el((i*197)%1080,460+(i*131)%560,3+i%3,3+i%3,'#fff',`opacity="${.4+.5*Math.abs(Math.sin(t*1.5+i))}"`)).join('')+el(850,600,80,80,'#FFE9A8')+el(884,578,70,70,'#1F2A5E')+[0,1,2,3,4,5].map(i=>rc(i*190-20,930+(i*67)%160,170,600,0,'#2B3875')+[0,1,2,3].map(j=>rc(i*190+10+(j%2)*70,970+(i*67)%160+(j/2|0)*90,40,46,4,(i+j)%3?'#FFD971':'#3B4A8F')).join('')).join('')+rc(0,1380,W,540,0,'#3A3F7D'),
ofis:t=>wall('#DCE6F5','#9AA4B2','#8FA3BF')+win(80,500)+win(400,500)+rc(760,520,230,300,12,'#fff')+ln('M790 580h160M790 630h120M790 680h150','#C3CCD6',14)+rc(600,1180,520,40,10,'#8A5330')+rc(640,1220,30,220,0,'#6E4024')+rc(1010,1220,30,220,0,'#6E4024'),
kedai:t=>wall('#FFF1D6','#1D9AA6','#D9C3A0')+rc(0,440,W,60,0,'#1D9AA6')+[0,1,2].map(r=>rc(40,700+r*200,1000,20,4,'#C98A5A')+Array.from({length:12},(_,i)=>rc(62+i*82,600+r*200+(i%3)*12,54,100-(i%3)*12,10,['#3E8EDE','#F2784B','#2F9E6E','#FFC93C','#7C5CBF','#F3B0C4','#5FA8A0'][(i*3+r*2)%7])).join('')).join(''),
taman:t=>rc(0,0,W,H,0,'#BFE7F8')+[[180,560],[760,500],[960,640]].map((p,i)=>{const x=(p[0]+t*12)%1200;return el(x,p[1],80,32,'#fff')+el(x+50,p[1]-22,52,34,'#fff')}).join('')+pa('M0 1150Q270 1000 540 1130T1080 1090V1920H0Z','#8FD08A')+rc(0,1330,W,590,0,'#74BE78')+[[110,1180],[960,1160]].map(p=>rc(p[0]-18,p[1],36,190,8,'#8A5330')+el(p[0],p[1]-60,120,130,C.leaf)).join(''),
bilik:t=>wall('#DCD6F7','#8E7CC3','#B7A7DE')+win(90,500,1)+rc(620,1080,520,280,30,'#fff')+rc(600,1180,560,220,30,'#F3B0C4')+rc(650,1040,190,100,40,'#FFF4DF')+rc(1010,900,60,300,16,'#8A5330'),
jalan:t=>rc(0,0,W,H,0,'#FFD9B0')+el(820,620,90,90,'#FFC93C')+[0,1,2,3].map(i=>rc(i*290-30,720+(i*83)%170,250,700,0,['#F2A07B','#E88D6D','#F5B08D','#E07F62'][i])+[0,1,2,3,4,5].map(j=>rc(i*290+10+(j%2)*100,770+(i*83)%170+(j/2|0)*110,56,64,6,'#FFE9C4')).join('')).join('')+rc(0,1330,W,590,0,'#5B6478')+[0,1,2,3].map(i=>rc(((i*330-t*160)%1320+1320)%1320-160,1600,170,20,6,'#fff')).join('')};
for(const[k,a,b]of[['kuning','#FFD45E','#FFDD80'],['coral','#FF8F6B','#FF9E7D'],['biru','#8CCBF0','#A0D6F5'],['hijau','#9BDDB8','#AFE6C7'],['ungu','#4A3F8C','#554A9B'],['teal','#5FBFC4','#74CBCF']])BG[k]=t=>bg(a)+rays(540,1000,b,t);
const bub=(s,x,y,t0,t,ins)=>{const ws=s.split(' ');let L=[''];ws.forEach(w=>{const q=(L[L.length-1]+' '+w).trim();if(q.length>13&&L[L.length-1])L.push(w);else L[L.length-1]=q});const w=Math.max(...L.map(l=>mw(l,50)))+70,h=L.length*58+44,cx=cl(x,w/2+30,W-w/2-30);
 const c=pa(`M${x-cx-26} ${h/2-8}L${x-cx+4} ${h/2+44}L${x-cx+30} ${h/2-8}Z`,'#fff')+rc(-w/2,-h/2,w,h,38,'#fff')+L.map((l,i)=>tx(l,0,-h/2+66+i*58,50,C.ink)).join('');return ins?g(cx,y-h/2,1,0,c):pop(t,t0,cx,y-h/2,c)};
const FL=1665;
function draw(v,t,s,e,ins){let r='',n=0;const at=k=>ins?s-9:s+.35+k;
 for(const q of v){const m=q.match(/^(\w+)(?:@([\d.,-]+))?(?:[: ](.*))?$/),k=m[1],p=(m[2]||'').split(',').map(Number),a=m[3]||'';const u=t-s;
  if(CH[k]){const[md,ps]=a.split(' ');const S=p[1]||1.08;const d=ins?0:(1-out(P(t,s+.1,.4)))*(p[0]<540?-500:500);r+=g(p[0]+d,FL-760*S,S,0,person(k,t,md,ps,p[0]/100))}
  else if(k=='say')r+=bub(a,p[0],p[1]||712,at(.35+.75*n++),t,ins&&n==1);
  else if(k=='mikir'){const pr=PR[a]||PR.q;r+=pop(t,at(.3),p[0]-130,p[1]+190,el(0,0,20,20,'#fff'))+pop(t,at(.4),p[0]-80,p[1]+150,el(0,0,32,32,'#fff'))+pop(t,at(.5),p[0],p[1],el(0,0,210,150,'#fff')+g(0,0,.95,0,pr()))}
  else if(k=='bottle'){const S=p[2]||1.35;r+=pop(t,at(0),p[0],p[1]||1420,g(0,0,S,Math.sin(t*2.2)*2,bottle()),0,.6)}
  else if(k=='kotak'){const S=p[2]||1.4;r+=pop(t,at(.25),p[0],p[1]||1420,g(0,0,S,0,box()),0,.5)}
  else if(k=='list')a.split('|').forEach((x,i)=>r+=pop(t,s+.6+i*(e-s-1.4)/3.2,540,(p[1]||680)+30+i*185,rc(-430,-70,860,140,42,C.cream)+g(-350,0,1.1,0,/^!/.test(x)?cross():/^#/.test(x)?el(0,0,44,44,C.coral)+tx(i+1,0,20,56,'#fff'):tick())+tx(x.replace(/^[!#]/,''),-280,20,fit(x.replace(/^[!#]/,''),640,58),C.ink,800,'start')));
  else if(k=='vs'){const[A,la,B,lb]=a.split('|');r+=pop(t,at(0),285,860,rc(-225,-270,450,560,44,'#FFD9CF')+g(0,-40,1.45,0,PR[A]())+tf(la,0,215,400,54,C.ink)+(p[0]?'':g(170,-220,1,0,cross(48))),-2)+pop(t,at((e-s)*.42),795,860,rc(-225,-270,450,560,44,'#D5F5E2')+g(0,-40,1.45,0,PR[B]())+tf(lb,0,215,400,54,C.ink)+(p[0]?'':g(170,-220,1,0,tick(48))),2)}
  else if(k=='grid'){const N=30,pr=cl((u-.5)/(e-s-1.6))*N;r+=rc(130,580,820,790,50,'#CDEBEA')+Array.from({length:N},(_,i)=>{const x=205+(i%6)*134,y=655+(i/6|0)*158;return i<pr?g(x,y,.68*back(cl(pr-i)),-35,caps('#E9A24A')):el(x,y,15,15,'#A9D6D6')}).join('')}
  else if(k=='bugs')['#7C5CBF','#2F9E6E','#3E8EDE','#F2784B','#1D9AA6','#D65C8F'].forEach((c,i)=>r+=pop(t,at(i*.22),240+(i%3)*300,740+(i/3|0)*270+Math.sin(t*2+i)*14,g(0,0,1.35,0,bug(c,t,i*1.2))+(p[0]?tx(i+1,0,-78,64,C.ink):'')));
  else if(k=='big'){const[x,y]=a.split('|');r+=pop(t,at(0),p[0]||540,p[1]||880,el(0,0,250,250,'#fff')+tf(x,0,60,420,250,C.coral)+tf(y,0,150,360,68,C.ink))}
  else if(k=='beg')r+=pop(t,at(.5),p[0]||800,(p[1]||1090)+Math.abs(Math.sin(t*4.5))*-34,g(0,0,p[2]||1.35,Math.sin(t*4.5)*4,bagY()))+pop(t,at(1.1),175,1500+Math.abs(Math.sin(t*5))*30-60,pa('M-34-130H34V-10H88L0 88L-88-10H-34Z',C.yel,`stroke="${C.ink}" stroke-width="12" stroke-linejoin="round"`));
  else if(PR[k])r+=pop(t,at(.25*n++),p[0],p[1]+Math.sin(t*2.4+p[0])*7,g(0,0,p[2]||1.5,0,PR[k]()));
  else throw Error('unknown element '+q)}
 return r}
function titleCard(sc,i,n,t,s,ins){const p=ins?1:back(P(t,s+.12,.4));return g(540,300,Math.max(.001,p),0,rc(-450,-100,900,212,34,'#0002')+rc(-450,-108,900,212,34,'#fff')+rc(-190,-142,380,62,31,C.yel)+tf(sc.g,0,-98,340,38,C.ink)+tf(sc.t,0,0,830,82,C.ink)+tf(sc.s,0,68,830,50,'#D9432B'))+Array.from({length:n},(_,k)=>el(900-(n-1-k)*34,130,k==i?12:8,k==i?12:8,k==i?C.yel:'#ffffffaa')).join('')}
function caption(t){const q=SP.cap.find(c=>t>=c.a&&t<c.b);if(!q)return'';const z=56,w=q.w.map(x=>mw(x.t,z)),sp=15,tot=w.reduce((a,b)=>a+b)+sp*(w.length-1),k=Math.min(1,900/tot);let x=-tot/2,r=rc(-tot/2-36,-50,tot+72,96,48,'#1B1436ee');q.w.forEach((o,i)=>{r+=tx(o.t,x+w[i]/2,17,z,t>=o.a-.03&&t<(q.w[i+1]?q.w[i+1].a-.03:q.b)?C.yel:'#fff');x+=w[i]+sp});return g(540,1455,k,0,r)}
let SP;const setSpec=s=>{SP=s};
// real product footage: rl[scene]=[clip, frames, first frame, zoom]; plays forward then back so it never runs out
const real=(q,u)=>{const[c,n,o,z]=q,m=2*n-2;let k=(o+Math.max(0,Math.round(u*30)))%m;if(k>=n)k=m-k;return `<image href="rg/${c}/${String(k+1).padStart(4,'0')}.jpg" x="${W/2-W*z/2}" y="${H/2-H*z/2}" width="${W*z}" height="${H*z}" preserveAspectRatio="xMidYMid slice"/>`};
function scene(i,t){const sc=SP.sc[i],s=SP.st[i],e=SP.st[i+1];if(SP.rl&&SP.rl[i])return real(SP.rl[i],t-s)+(i==SP.sc.length-1?draw(['beg@850,1160,1.1'],t,s,e,false):'')+titleCard(sc,i,SP.sc.length,t,s,i==0);return BG[sc.b](t)+draw(sc.v,t,s,e,i==0)+titleCard(sc,i,SP.sc.length,t,s,i==0)}
function render(t){let i=SP.sc.length-1;while(SP.st[i]>t)i--;const p=P(t,SP.st[i],.34);let r;
 if(i&&p<1){const d=io(p)*W;r=`<g transform="translate(${-d} 0)">${scene(i-1,t)}</g><g transform="translate(${W-d} 0)"><svg width="${W}" height="${H}">${scene(i,t)}</svg></g>`}else r=scene(i,t);
 document.getElementById('v').innerHTML=r+caption(t)}
