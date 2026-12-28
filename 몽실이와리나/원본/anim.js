const J=JSON.parse(require('fs').readFileSync('t.json')),T=J.T,DUR=J.DUR,E=J.E;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lp=(a,b,u)=>a+(b-a)*u,es=u=>{u=cl(u);return u*u*(3-2*u)},bk=u=>{u=cl(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)},hop=u=>u>0&&u<1?4*u*(1-u):0;
const D0=dog.replace('translate(335,690)','translate(0,0)'),L0=lina.replace('translate(740,665)','translate(0,0)');
const must=(s,a,b)=>{if(!s.includes(a))throw Error('missing '+a.slice(0,60));return s.replace(a,b)};
const shut=(x,y)=>`<path d="M${x-22} ${y+2} Q${x} ${y+22} ${x+22} ${y+2}" fill="none" ${S}/>`;
const wA=L0.indexOf('<g transform="translate(166,134)'),wB=L0.indexOf('<ellipse rx="150" ry="128"');if(wA<0||wB<0)throw Error('wand');
function D(x,y,o={}){let s=D0;if(o.blink)s=must(must(s,eye(-50,0,'#3b2a35'),shut(-50,0)),eye(50,0,'#3b2a35'),shut(50,0));
 const m=`<path d="M-30 52 Q0 100 30 52 Q0 62 -30 52z" fill="#ff8fa3" ${S}/>`,k=o.talk||0;s=must(s,m,`<path d="M-30 52 Q0 ${78+k*78} 30 52 Q0 ${62-k*8} -30 52z" fill="#ff8fa3" ${S}/>`);
 s=must(s,'<circle cx="125" cy="190" r="36"/>',`<circle cx="${125+(o.wag||0)*12}" cy="${190-Math.abs(o.wag||0)*8}" r="36"/>`);
 return `<g transform="translate(${x},${y+325}) rotate(${o.rot||0}) scale(${(o.k||1)*(o.sx||1)},${(o.k||1)*(o.sy||1)}) translate(0,-325)">${s}</g>`}
function C(x,y,o={}){let s=L0.slice(0,wA)+`<g transform="rotate(${o.arm||0} 85 190)">${L0.slice(wA,wB)}</g>`+L0.slice(wB);if(o.blink)s=must(must(s,eye(-58,4,'#3f7fc4'),shut(-58,4)),eye(58,4,'#3f7fc4'),shut(58,4));
 const k=o.talk||0;s=must(s,'<path d="M-14 66 Q0 94 14 66 Q0 62 -14 66z"',`<path d="M${-14-k*8} 66 Q0 ${86+k*62} ${14+k*8} 66 Q0 62 ${-14-k*8} 66z"`);
 if(o.tongue)s=must(s,'<g stroke="#6b4a5e" stroke-width="5" stroke-linecap="round"><path d="M-112 34',`<path d="M-17 66 V${98+k*22} a17 17 0 0 0 34 0 V66z" fill="#ff5f86" stroke="#6b4a5e" stroke-width="5"/><path d="M0 72 v24" stroke="#d93f6b" stroke-width="4"/><g stroke="#6b4a5e" stroke-width="5" stroke-linecap="round"><path d="M-112 34`);
 return `<g transform="translate(${x},${y+350}) rotate(${o.rot||0}) scale(${(o.k||1)*(o.sx||1)},${(o.k||1)*(o.sy||1)}) translate(0,-350)">${s}</g>`}
const bowl=(x,y,food,rot=0,k=1)=>`<g transform="translate(${x},${y}) rotate(${rot}) scale(${k})">${food>0?`<g transform="translate(0,-30) scale(${food}) translate(0,30)" fill="#b9794a" stroke="#6b4a5e" stroke-width="5"><circle cx="-52" cy="-40" r="21"/><circle cx="52" cy="-40" r="21"/><circle cx="-18" cy="-56" r="23"/><circle cx="22" cy="-58" r="23"/><circle cx="0" cy="-36" r="23"/></g>`:''}<path d="M-96 -34 H96 L78 34 Q0 50 -78 34z" fill="#5bb8f0" ${S}/>${heart(0,4,.62,'#fff')}</g>`;
const txt=(s,x,y,z,f,w=20,k=1)=>`<g transform="translate(${x},${y}) scale(${k})"><text text-anchor="middle" font-family="B" font-size="${z}" fill="${f}" stroke="#fff" stroke-width="${w}" stroke-linejoin="round" paint-order="stroke">${s}</text></g>`;
const bg=t=>`<rect width="1080" height="1920" fill="url(#s)"/><g fill="none" stroke-width="32" opacity=".75">${['#ff9aa8','#ffc98a','#fff09a','#a9e8b0','#a5d2ff','#cdb5ff'].map((c,i)=>`<circle cx="540" cy="1300" r="${650-i*32}" stroke="${c}"/>`).join('')}</g>${cloud(40+t*7,360,1)}${cloud(800-t*6,250,.95)}${cloud(420+t*4,520,.6)}<path d="M0 1350 Q270 1270 540 1330 T1080 1310 V1920 H0z" fill="#a8e0a0"/><path d="M0 1500 Q300 1430 620 1490 T1080 1470 V1920 H0z" fill="#8fd38c"/>${[[90,1560,'#ff9ec4'],[960,1570,'#fff'],[1010,1840,'#ff9ec4'],[70,1850,'#c7a5ff'],[540,1870,'#fff'],[300,1540,'#fff']].map(a=>flw(...a)).join('')}`;
const sh=(x,k)=>`<ellipse cx="${x}" cy="1440" rx="${150*k}" ry="${22*k}" fill="#5a9a5c" opacity=".35"/>`;
const burst=(x,y,u,R=230)=>u<=0||u>=1?'':Array.from({length:14},(_,i)=>{const a=i/14*6.283+.3,r=R*(1-Math.pow(1-u,2)),X=x+r*Math.cos(a),Y=y+r*Math.sin(a),q=(1-u);return i%3==0?heart(X,Y,.75*q,'#ff6fa3'):i%3==1?sp(X,Y,34*q,'#fff'):star(X,Y,20*q,'#ffd24a')}).join('');
const CAP=['','하얀 강아지 몽실이는 배가 아주 고팠어요','밥 줘요! 밥 줘요!|멍멍!','그때, 분홍 고양이가 짠! 나타났어요','안녕? 나는 리나야!|내가 마법으로 도와줄게!','메롱메롱메롱!','그런데 밥그릇이|하늘로 둥둥 떠올랐어요','앗! 내 밥! 어디 가요!','둘은 힘을 모아서|하나, 둘, 셋! 폴짝!','와! 잡았다!','몽실이와 리나는|제일 친한 친구가 되었답니다',''];
function wrap(s){if(s.includes('|'))return s.split('|');if(s.length<15)return[s];const w=s.split(' ');let a='';while(a.length<s.length/2-1)a+=(a?' ':'')+w.shift();return[a,w.join(' ')]}
function render(t){const i=n=>T[n][0],e=n=>T[n][1],en=cl((E[Math.floor(t*24)]||0)*5.5),who=T.find(q=>t>=q[0]&&t<q[1]),dt=who&&who[2]=='M'?en:0,ct=who&&who[2]=='L'?en:0;
 const br=Math.sin(t*5)*.012,Y=1112,YC=1090,bl=(t%3.1)<.12,bl2=((t+1.4)%3.7)<.12,wag=Math.sin(t*14);let g=bg(t);
 const oD={talk:dt,blink:bl,wag,sy:1+br,sx:1-br},oC={talk:ct,blink:bl2,sy:1-br,sx:1+br,arm:Math.sin(t*2.4)*5};
 if(t<i(1)-.25){const k=bk((t-.1)/.5),j=hop((t*1.6)%1)*34;g+=sh(320,1)+sh(760,1)+D(320,Y-j,oD)+C(760,YC-hop((t*1.6+.5)%1)*34,oC)+txt('몽실이와 리나',540,350,142,'#ff5f97',28,k)+burst(540,320,(t-.35)/.9,470)}
 else if(t>=i(11)-.25){const u=t-i(11)+.25,j=hop((t*1.6)%1)*34;g+=sh(320,1)+sh(760,1)+D(320,Y-j,{...oD,blink:1,talk:.3})+C(760,YC-hop((t*1.6+.5)%1)*34,{...oC,blink:1})+txt('끝!',540,390,230,'#ff5f97',34,bk(u/.45))+txt('꼬마 작가님이 만든 이야기',540,1600,60,'#8a5ad6',18,bk((u-.35)/.4))+(u>1?txt('다음 이야기: 구름 솜사탕 마법!',540,1740,62,'#ff5f97',18,bk((u-1)/.4))+`<g transform="translate(540,${690+Math.sin(t*3)*10}) scale(${1.15*bk((u-1)/.45)})"><path d="M-22 70 L22 70 L0 190z" fill="#fff3d9" ${S}/><g fill="#ffc3dc" ${S}><circle cx="-62" cy="30" r="50"/><circle cx="62" cy="30" r="50"/><circle cx="-34" cy="-28" r="54"/><circle cx="36" cy="-30" r="54"/><circle cx="0" cy="46" r="50"/></g><ellipse cx="0" cy="14" rx="82" ry="56" fill="#ffc3dc"/><circle cx="-26" cy="8" r="8" fill="#5b4256"/><circle cx="26" cy="8" r="8" fill="#5b4256"/><path d="M-13 24 Q0 38 13 24" fill="none" ${S}/></g>`:'')+burst(540,320,(u-.2)/1,470)}
 else{const m=es((t-i(3)+.3)/.6),dx=lp(540,290,m),pop=(t-i(3)-1.0)/.45,mag=e(5)-.1,fd=bk((t-mag-.5)/.4)*(t>mag+.5?1:0);
  const s8=i(8),d8=e(8)-s8,h=[.40,.52,.64].map(q=>s8+d8*q),J0=s8+d8*.80,J1=J0+1.5,ju=(t-J0)/(J1-J0),big=hop(ju)*430;
  const small=h.reduce((a,q)=>a+hop((t-q)/.3)*45,0),j7=t>i(7)&&t<e(7)+.2?hop(((t-i(7))*2.4)%1)*80:0;
  const sing=t>i(2)&&t<e(2)?hop(((t-i(2))*2.3)%1)*26:0;
  let bx=540+(m>0?0:0),by=1425,br_=0;bx=lp(790,540,m);const up=es((t-i(6)-.7)/1.6);by=lp(1425,700,up)+(up>0?Math.sin(t*3)*16*up:0);br_=Math.sin(t*2.6)*9*up;
  const pk=J0+.75;if(t>pk){const u=cl((t-pk)/.75);by=lp(700,1425,u*u);br_*=1-u}
  if(t>i(10)-.3)by=1425;
  const yd=Y-sing-j7-small-big,yc=YC-small-big,look=(up>.1&&t<pk)?-7:0,near=es((t-J0+.2)/.5)*(1),x2=lp(790,770,near);
  g+=sh(dx,1-big/700)+(pop>0?sh(790,1-big/700):'');
  g+=D(dx+near*20,yd,{...oD,rot:look*-1*(t<pk?-.6:0)+(sing?Math.sin(t*9)*4:0),k:lp(1.12,1,m),talk:Math.max(dt,t>J0&&t<J1?.6:0)});
  if(pop>0){const cast=es((t-i(5))/.35)*(1-es((t-mag-.5)/.5)),wv=t>i(4)&&t<i(4)+1.2?Math.sin(t*13)*14:0;g+=C(x2,yc,{...oC,k:bk(pop),arm:oC.arm+wv+cast*Math.sin(t*15)*16,talk:Math.max(ct,t>J0&&t<J1?.6:0),tongue:t>i(5)-.1&&t<mag+.6?1:0})}
  g+=bowl(bx,by,fd,br_,1);g+=burst(790,1100,(t-i(3)-1.0)/.8,300);
  const mu=(t-mag)/.55;if(mu>0&&mu<1)for(let q=0;q<9;q++){const v=cl(mu*1.35-q*.045);if(v>0&&v<1)g+=q%2?heart(lp(1000,540,v),lp(1120,1390,v)-Math.sin(v*3.14)*420+q*4,.6,'#ff4f86'):sp(lp(1000,540,v),lp(1120,1390,v)-Math.sin(v*3.14)*420-q*4,30,'#fff')}
  g+=burst(540,1390,(t-mag-.48)/.8,260);g+=burst(540,700,(t-pk)/.8,330);
  if(t>i(2)-.1&&t<e(2)+.3)for(let q=0;q<4;q++){const v=((t-i(2))*.55+q*.25)%1;g+=`<g opacity="${cl(4*v*(1-v)*1.5)}">${note(dx+190+q*26+Math.sin(v*6+q)*22,Y-60-v*400,['#ff7fa5','#7a6cf0','#ff9a3d','#4db07a'][q],Math.sin(t*4+q)*14,1.35)}</g>`}
  if(t>i(1)+.8&&t<i(2)-.05){const v=bk((t-i(1)-.8)/.35);g+=`<g transform="translate(830,740) scale(${v})"><circle cx="-105" cy="150" r="16" fill="#fff"/><circle cx="-72" cy="112" r="24" fill="#fff"/><ellipse rx="170" ry="112" fill="#fff"/>${bowl(0,28,1,0,.95)}</g>`+txt('꼬르륵~',300,1500,66,'#ff9a3d',16,1+Math.sin(t*18)*.04)}
  if(t>i(10)-.2)for(let q=0;q<9;q++){const v=((t-i(10))*.34+q*.111)%1;g+=`<g opacity="${cl(4*v*(1-v)*1.6)}">${heart(130+q*103+Math.sin(v*5+q)*24,1300-v*800,.7+.25*(q%3),['#ff6fa3','#ff9cc4','#ffd24a'][q%3])}</g>`}
 }
 const n=T.findIndex((q,k)=>t>=q[0]-.05&&t<(T[k+1]?Math.min(T[k+1][0]-.05,q[1]+.5):q[1]));if(n>0&&CAP[n]){const a=wrap(CAP[n]),f=T[n][2]=='M'?'#3f8fd6':T[n][2]=='L'?'#ff5f97':'#5b4256';a.forEach((s,k)=>g+=txt(s,540,1680+k*98-(a.length-1)*20,a.some(z=>z.length>15)?66:76,f,20,1))}
 return `<svg width="1080" height="1920" viewBox="0 0 1080 1920"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9dcff"/><stop offset=".8" stop-color="#ffe6f3"/></linearGradient></defs>${g}</svg>`}
