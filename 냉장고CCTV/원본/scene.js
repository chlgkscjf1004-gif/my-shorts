const K='#1d1a1a';const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const ez=t=>{t=cl(t);return t*t*(3-2*t)};const seg=(t,a,b)=>cl((t-a)/(b-a));
const hop=(t,a,b,n,h)=>t<a||t>b?0:-Math.abs(Math.sin((t-a)/(b-a)*Math.PI*n))*h;
const pop=t=>{t=cl(t/.22);return 1+2.7*(t-1)**3+1.7*(t-1)**2};
function face(x,y,s,o){const{open=0,lx=0,ly=0,m='flat',big=1}=o;const e=dx=>open<.08?`<path d="M${dx-17} 0 q17 11 34 0" fill="none" stroke="${K}" stroke-width="6" stroke-linecap="round" opacity="${o.hide?0:1}"/>`:`<g transform="translate(${dx},0) scale(${big},${big*open})"><circle r="21" fill="#fff" stroke="${K}" stroke-width="5"/><circle cx="${lx*9}" cy="${ly*9}" r="9.5" fill="${K}"/></g>`;
const M={flat:`<path d="M-13 38 h26" stroke="${K}" stroke-width="6" stroke-linecap="round"/>`,o:`<ellipse cy="42" rx="12" ry="15" fill="${K}"/>`,sad:`<path d="M-17 46 q17 -18 34 0" fill="none" stroke="${K}" stroke-width="6" stroke-linecap="round"/>`,talk:`<ellipse cy="40" rx="17" ry="${4+12*Math.abs(Math.sin(o.t*17))}" fill="${K}"/>`,none:''}[open<.08?'none':m];
return `<g transform="translate(${x},${y}) scale(${s})">${e(-31)}${e(31)}${M}</g>`}
const legs=(w,on)=>on?`<path d="M${-w} -4 v22 h-16 M${w} -4 v22 h16" fill="none" stroke="${K}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>`:'';
const at=(x,y,r,b,k=1)=>`<g transform="translate(${x},${y}) rotate(${r}) scale(${k})">${b}</g>`;
const st=`stroke="${K}" stroke-width="8" stroke-linejoin="round"`;
const egg=f=>`${legs(20,f.open>.1)}<path d="M0 -150 C44 -150 66 -86 66 -56 C66 -18 36 0 0 0 C-36 0 -66 -18 -66 -56 C-66 -86 -44 -150 0 -150Z" fill="#f3cfa4" ${st}/>${face(0,-78,.82,f)}`;
const milk=f=>`${legs(42,f.open>.1)}<path d="M-88 0 V-215 L-58 -275 H58 L88 -215 V0Z" fill="#fdfdfd" ${st}/><path d="M-88 -215 H88" ${st}/><rect x="-60" y="-306" width="120" height="34" fill="#4a9be0" ${st}/><rect x="-84" y="-74" width="168" height="70" fill="#4a9be0"/><text y="-24" text-anchor="middle" font-size="50" fill="#fff">우유</text>${face(0,-160,1.05,f)}`;
const ketchup=f=>`${legs(28,f.open>.1)}<path d="M-20 -262 h40 l12 48 q34 22 34 66 V-14 q0 14 -14 14 H-52 q-14 0 -14 -14 V-148 q0 -44 34 -66Z" fill="#dd3a2c" ${st}/><rect x="-34" y="-222" width="68" height="26" fill="#fff" ${st}/>${face(0,-128,.95,f)}`;
const beans=f=>`${legs(40,f.open>.1)}<g>${[-62,-34,-6,22,50,-48,-20,8,36].map((x,i)=>`<circle cx="${x+4}" cy="${-116-(i>4?22:0)}" r="19" fill="#33241f" stroke="#120c0a" stroke-width="4"/>`).join('')}</g><path d="M-104 -114 H104 Q98 0 48 0 H-48 Q-98 0 -104 -114Z" fill="#8fd0c0" ${st}/>${face(0,-74,.88,f)}`;
const old=f=>`${legs(56,f.open>.1)}<rect x="-122" y="-160" width="244" height="160" rx="16" fill="#8d9572" ${st}/><rect x="-134" y="-194" width="268" height="44" rx="12" fill="#6d755a" ${st}/><g fill="#5c7a45" opacity=".9"><circle cx="-92" cy="-28" r="16"/><circle cx="-70" cy="-14" r="10"/><circle cx="96" cy="-122" r="15"/><circle cx="84" cy="-136" r="9"/><circle cx="66" cy="-202" r="14"/><circle cx="90" cy="-206" r="10"/></g><path d="M-134 -194 L-190 -270 M-134 -194 L-120 -282 M-134 -194 L-205 -212 M-184 -252 Q-150 -248 -124 -262 M-196 -224 Q-160 -222 -148 -240" stroke="#e8e8e8" stroke-width="3" fill="none" opacity=".8"/>${face(0,-100,1.05,f)}<path d="M-30 -56 q30 26 60 0 q-6 44 -30 44 q-24 0 -30 -44Z" fill="#e9e9e0" stroke="${K}" stroke-width="4" opacity="${f.open>.1?1:0}"/>`;
const kimchi=f=>`${legs(100,f.open>.1)}<rect x="-215" y="-250" width="430" height="250" rx="26" fill="#d8493a" ${st}/><rect x="-232" y="-296" width="464" height="60" rx="18" fill="#a8281f" ${st}/><rect x="-46" y="-322" width="92" height="30" rx="8" fill="#a8281f" ${st}/><rect x="-120" y="-74" width="240" height="58" rx="8" fill="#fff"/><text y="-28" text-anchor="middle" font-size="50" fill="#a8281f">김치</text>${face(0,-172,1.45,f)}`;
function bub(x,y,s,t0,t1,t,tail,o={}){if(t<t0||t>t1)return'';const L=s.split('|'),z=o.z||62,w=Math.max(...L.map(l=>[...l].reduce((a,c)=>a+(/[ .!?,]/.test(c)?.36:.93),0)))*z+70,h=L.length*z*1.22+42;const sh=o.shake?Math.sin(t*70)*5:0;
return `<g transform="translate(${x+sh},${y}) scale(${pop(t-t0)})"><path d="M${tail-22} ${h/2-6} L${tail*1.25} ${h/2+44} L${tail+24} ${h/2-6}Z" fill="#fff" stroke="${K}" stroke-width="7"/><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="30" fill="#fff" stroke="${K}" stroke-width="7"/><path d="M${tail-17} ${h/2-7} h36 v7 h-36Z" fill="#fff"/>${L.map((l,i)=>`<text text-anchor="middle" y="${-h/2+21+z*(.93+i*1.22)}" font-size="${z}" fill="${o.c||K}">${l}</text>`).join('')}</g>`}
function draw(t){
 const awake=t>1.9&&t<13.35, shock=t>5&&t<6.2, sil=t>9.9&&t<11, scare=t>12.3&&t<13.35;
 const op=(a)=>t<a?0:t<13.35?ez(seg(t,a,a+.12)):0; const blink=(Math.floor(t*10)%37===5)?.1:1;
 const f=(a,o)=>({t,open:op(a)*blink,big:shock||scare?1.3:1,m:shock||scare?'o':'flat',...o});
 const H=hop(t,5,5.6,1,46), q=t>12.3&&t<13.3?Math.sin(t*55)*5:0;
 // 시선
 const L=t<2.2?[0,0]:t<6.2?null:t<8.1?'milk':t<12.3?'old':[0,-.2];
 const lk=(x,y)=>{let p=L===null?[540,1400]:L==='milk'?[225,1000]:L==='old'?[860,1050]:null;if(!p)return{lx:scare?Math.sin(t*22):0,ly:0};const d=Math.hypot(p[0]-x,p[1]-y)||1;return{lx:(p[0]-x)/d,ly:(p[1]-y)/d}};
 const bow=t>11.05&&t<12.25?Math.sin(seg(t,11.05,12.25)*Math.PI):0;
 let s='';
 // 선반 배경
 s+=`<rect width="1080" height="1920" fill="#dfe9ee"/><rect x="40" y="330" width="1000" height="1360" rx="40" fill="#eef5f8" stroke="#aebfc8" stroke-width="10"/><g stroke="#cbd8df" stroke-width="5"><path d="M120 330V1690M960 330V1690"/></g><rect x="390" y="350" width="300" height="34" rx="17" fill="#fff" stroke="#c5d3da" stroke-width="5"/>`;
 for(const y of[790,1150,1570])s+=`<rect x="44" y="${y}" width="992" height="26" fill="#b9d3df" stroke="#7f99a6" stroke-width="5"/>`;
 [215,350,485].forEach((x,i)=>{const m=t>11.05&&t<12.2?'talk':undefined;s+=at(x+q,790+H*(1+i*.15)-(awake?14:0),bow*(24),egg(f(1.95+i*.08,{...lk(x,700),...(m?{m}:{})})))});
 s+=at(830-q,790+H-(awake?14:0),-bow*20,ketchup(f(2.1,{...lk(830,660)})));
 const mm=t<2?(t<1.4?'talk':'flat'):t>6.25&&t<8?(t<7.7?'talk':'sad'):undefined;
 s+=at(215+q,1150+H-(awake||(t>.45&&t<13.35)?14:0),bow*16,milk({...f(.5,{...(t<1.9?{lx:Math.sin(t*5)*1,ly:0}:lk(225,1000))}),...(mm?{m:mm}:{}),...(t>6.25&&t<8?{lx:0,ly:.7}:{})}));
 s+=at(872,1150-(t>8.1&&t<13.35?14:0)+hop(t,12.3,13.2,3,14),0,old({t,open:t>8.15&&t<13.35?ez(seg(t,8.15,8.9))*.55:0,lx:-.5,ly:.2,m:'none'}));
 // 콩자반
 {let x=530,y=1150-(awake?14:0)+H,r=bow*14,ff=f(2.05,lk(530,1060));if(t>12.3){const a=seg(t,12.3,12.95);x=530+a*30+q;if(t>12.95){const b=seg(t,12.95,13.45);x=560+b*318;y=1140+430*b*b-Math.sin(b*Math.PI)*70-(b>=1?hop(t,13.45,13.7,1,-22)*-1:0);r=b*180;if(b>=1){y=1570-138;}ff={t,open:t<13.45?1:0,big:1.4,m:'o',lx:0,ly:0}}}
 if(t>13.45)s+=[-150,-128,-104,120,140,-170].map((d,i)=>`<circle cx="${878+d*(.35+.65*ez(seg(t,13.45,13.8)))}" cy="${1553}" r="17" fill="#33241f"/>`).join('');
 window._b=at(x,y,r,beans(ff));}
 const km=(t>1.2&&t<1.9)||(t>2.35&&t<4.9)||(t>17.35&&t<18.9)?'talk':undefined;
 const kf=f(1.15,{...(t<2.2||scare?{lx:scare?Math.sin(t*22):-.8,ly:-.6}:t<6.2?{lx:Math.sin(t*2.2)*.8,ly:-.7}:lk(490,1400)),...(km?{m:km}:{})}); if(t>17.1){kf.open=ez(seg(t,17.1,17.3));kf.big=1;kf.lx=-.6;kf.ly=-.2}
 s+=at(430+q*.6,1570-(t>1.2&&awake?14:0)+hop(t,2.3,2.8,1,40)+(t>17.1?-14:0),0,kimchi(kf),.98); s+=window._b;
 return s}
function over(t){let s='';
 s+=bub(330,770,'갔냐?',.55,1.25,t,-60,{z:72});s+=bub(470,1165,'갔다.',1.2,1.95,t,-10,{z:78});
 s+=bub(500,1160,'긴급회의.|또 치킨 시켰대.',2.45,4.95,t,-40,{z:66});s+=bub(560,520,'또?!',5.05,6.15,t,-60,{z:120,c:'#d6281b',shake:1});
 s+=bub(390,745,'나 내일까지인데...',6.3,8.05,t,-140,{z:64});s+=bub(690,850,'난... 작년 추석에|왔어...',8.75,10.9,t,150,{z:66});
 s+=bub(500,500,'형님!!!',11.05,12.2,t,-100,{z:120,c:'#d6281b'});s+=bub(520,1140,'온다!!',12.35,13.1,t,-40,{z:96,c:'#d6281b',shake:1});
 s+=bub(480,1150,'...치킨 시키겠네.',17.4,19,t,-30,{z:66});return s}
function human(t){if(t<14.1||t>16.75)return'';const u=ez(seg(t,14.1,14.5))*(1-ez(seg(t,16.35,16.75)));const y=1980-u*560,sw=Math.sin(t*2.4)*26;
 return `<g transform="translate(${400+sw},${y})"><path d="M-420 640 Q-400 300 -130 270 L130 270 Q400 300 420 640Z" fill="#20242b"/><path d="M-165 130 Q-200 -40 -130 -90 L-150 -150 L-86 -122 L-70 -190 L-22 -132 L30 -196 L52 -124 L120 -160 L112 -96 Q196 -40 165 130 Q150 280 0 290 Q-150 280 -165 130Z" fill="#16181d"/></g>${t>14.75&&t<16.4?`<g transform="translate(540,1010) scale(${pop(t-14.75)})"><text text-anchor="middle" font-size="150" fill="#fff" stroke="${K}" stroke-width="30" paint-order="stroke" stroke-linejoin="round">먹을 게 없네.</text></g>`:''}`}
function frame(t){
 const o=ez(seg(t,13.95,14.12))*(1-ez(seg(t,16.8,16.95))); // 문 열림
 const g=document.getElementById('g');g.innerHTML=draw(t)+human(t);
 const jit=(Math.floor(t*24)%53===7)?6:0; g.parentNode.style.filter=o>.5?`saturate(1.05) brightness(${1+.9*(1-seg(t,14.0,14.35))})`:`grayscale(1) sepia(.35) hue-rotate(75deg) saturate(1.5) brightness(.74) contrast(1.25)`;
 g.parentNode.style.transform=`translateX(${jit}px)`;
 document.getElementById('v').style.opacity=o>.5?.18:1; document.getElementById('n').style.opacity=o>.5?.04:.17;
 const n=Math.floor(t*24);document.getElementById('n').style.backgroundPosition=`${(n*137)%300}px ${(n*211)%300}px`;
 const S=(3*3600-1+Math.floor(t))|0,p=v=>String(v).padStart(2,'0');
 document.getElementById('o').innerHTML=over(t)+`<g><text x="540" y="150" text-anchor="middle" font-size="92" fill="#fff" stroke="#000" stroke-width="18" paint-order="stroke">새벽 3시</text><text x="540" y="262" text-anchor="middle" font-size="104" fill="#ffe14a" stroke="#000" stroke-width="20" paint-order="stroke">냉장고 CCTV</text></g>
 <g style="font-family:'DejaVu Sans Mono',monospace;font-weight:700" fill="#fff" stroke="#000" stroke-width="7" paint-order="stroke" font-size="38"><text x="80" y="1650" >CAM 02  ${p(S/3600|0)}:${p((S/60|0)%60)}:${p(S%60)}</text>${t%1<.6?`<circle cx="860" cy="1637" r="13" fill="#ff3b30" stroke="none"/>`:''}<text x="884" y="1650">REC</text></g>`}
