const {chromium}=require('playwright'),fs=require('fs');
const F='#a88c6e',D='#7d644b',C='#f0dfc2',P='#5b4534',K='#2c211a';
// 얼굴: 중심 0,0 / lid 0~1(감김) / look 눈동자 x / mouth
function head({lid=.55,look=0,mouth='smile',helmet=true,extra=''}={}){
 const eye=(x,s)=>`<g transform="translate(${x},-8)"><ellipse cx="${s*14}" cy="8" rx="66" ry="40" transform="rotate(${s*24})" fill="${P}"/>
 <clipPath id="e${x}${lid}${look}${mouth}"><circle r="30"/></clipPath><circle r="30" fill="#fff"/><g clip-path="url(#e${x}${lid}${look}${mouth})"><circle cx="${look}" cy="5" r="19" fill="${K}"/><circle cx="${look-6}" cy="-1" r="6" fill="#fff"/><rect x="-34" y="-34" width="68" height="${68*lid}" fill="#8a6f55"/><rect x="-34" y="${-36+68*lid}" width="68" height="5" fill="${K}"/></g>${lid>.9?`<path d="M-31 4 Q0 30 31 4" fill="none" stroke="${K}" stroke-width="8" stroke-linecap="round"/>`:''}</g>`;
 const m={smile:`<path d="M-58 66 Q0 112 58 66" fill="none" stroke="${K}" stroke-width="8" stroke-linecap="round"/>`,
 flat:`<path d="M-34 82 H34" stroke="${K}" stroke-width="8" stroke-linecap="round"/>`,
 yawn:`<ellipse cx="0" cy="92" rx="36" ry="38" fill="#5a1f24"/><ellipse cx="0" cy="112" rx="24" ry="15" fill="#ee8792"/>`,
 grin:`<path d="M-64 62 Q0 78 64 62 Q46 126 0 126 Q-46 126 -64 62Z" fill="#5a1f24"/><path d="M-56 66 Q0 80 56 66 L50 82 Q0 94 -50 82Z" fill="#fff"/><ellipse cx="0" cy="114" rx="26" ry="11" fill="#ee8792"/>`,
 wobble:`<path d="M-40 84 q13 -14 26 0 t26 0 t26 0" fill="none" stroke="${K}" stroke-width="8" stroke-linecap="round"/>`}[mouth];
 return `<g><path d="M-178 10 Q-182 -140 0 -150 Q182 -140 178 10 Q176 142 0 150 Q-176 142 -178 10Z" fill="${F}" stroke="${K}" stroke-width="8"/>
 <path d="M-176 40 l-22 18 28 4 -16 22 32 -4 M176 40 l22 18 -28 4 16 22 -32 -4" fill="${F}" stroke="${K}" stroke-width="8" stroke-linejoin="round"/>
 <path d="M-138 12 Q-132 -92 0 -72 Q132 -92 138 12 Q130 130 0 132 Q-130 130 -138 12Z" fill="${C}"/>
 ${eye(-72,-1)}${eye(72,1)}
 <ellipse cx="0" cy="34" rx="34" ry="23" fill="${K}"/><ellipse cx="-10" cy="27" rx="10" ry="5" fill="#8b786a"/>
 <ellipse cx="-104" cy="66" rx="22" ry="13" fill="#f2a48f" opacity=".75"/><ellipse cx="104" cy="66" rx="22" ry="13" fill="#f2a48f" opacity=".75"/>${m}
 ${helmet?`<path d="M-172 -52 Q-176 -214 0 -218 Q176 -214 172 -52 Q90 -86 0 -86 Q-90 -86 -172 -52Z" fill="#e8402f" stroke="${K}" stroke-width="8" stroke-linejoin="round"/><path d="M-120 -120 Q-104 -182 -40 -194" fill="none" stroke="#ff9a86" stroke-width="13" stroke-linecap="round"/><path d="M12 -200 L-30 -140 H-4 L-16 -98 L32 -160 H6 Z" fill="#ffd83d" stroke="${K}" stroke-width="6" stroke-linejoin="round"/>
 <path d="M-186 -46 Q0 -108 186 -46 Q190 -30 172 -30 Q0 -84 -172 -30 Q-190 -30 -186 -46Z" fill="#b92c1e" stroke="${K}" stroke-width="7"/>`:''}${extra}</g>`}
const claws=(x,y,r)=>`<g transform="translate(${x},${y}) rotate(${r})">${[-24,0,24].map(c=>`<path d="M${c-9} 0 Q${c-6} 48 ${c+8} 58 Q${c+12} 30 ${c+9} 0Z" fill="#f7eedc" stroke="${K}" stroke-width="6" stroke-linejoin="round"/>`).join('')}</g>`;
const body=`<g><ellipse cx="0" cy="622" rx="250" ry="26" fill="#000" opacity=".22"/>
 <path d="M-90 520 Q-118 590 -92 604 H-14 V520Z M90 520 Q118 590 92 604 H14 V520Z" fill="${D}" stroke="${K}" stroke-width="8"/>${claws(-62,592,0)}${claws(62,592,0)}
 <path d="M-122 130 Q-190 330 -142 480 Q-110 570 0 570 Q110 570 142 480 Q190 330 122 130Z" fill="${F}" stroke="${K}" stroke-width="8"/>
 <path d="M-126 150 Q-176 300 -152 400 Q0 440 152 400 Q176 300 126 150 Q60 200 0 200 Q-60 200 -126 150Z" fill="#ffcf33" stroke="${K}" stroke-width="8"/><path d="M0 200 V424" stroke="${K}" stroke-width="6"/><path d="M-162 318 Q0 356 162 318 L160 350 Q0 388 -160 350Z" fill="#f4f4f4"/>
 <path d="M-128 176 Q-258 270 -240 440 Q-236 474 -200 472 Q-164 468 -168 430 Q-172 330 -96 262Z" fill="${D}" stroke="${K}" stroke-width="8"/>${claws(-204,462,6)}
 <g transform="translate(120,250)"><rect x="-10" y="10" width="200" height="222" rx="10" fill="#c98f4e" stroke="${K}" stroke-width="8"/><rect x="72" y="14" width="38" height="214" fill="#e5bd84"/><g transform="translate(5,82) rotate(-4 85 110)"><rect x="4" y="82" width="162" height="50" rx="6" fill="#e8402f" stroke="${K}" stroke-width="5"/><text x="85" y="119" text-anchor="middle" font-size="34" fill="#fff">총알배송</text></g><path d="M20 10 q18 -34 40 -6 q-6 -30 26 -30" stroke="#5fa34a" stroke-width="7" fill="none"/><ellipse cx="90" cy="-26" rx="16" ry="9" fill="#76bd5d" transform="rotate(-20 90 -26)"/><ellipse cx="34" cy="-12" rx="14" ry="8" fill="#76bd5d"/></g>
 <path d="M124 176 Q236 232 262 316 Q270 350 238 360 Q206 366 192 336 Q170 296 98 268Z" fill="${D}" stroke="${K}" stroke-width="8"/>${claws(236,344,18)}</g>`;
const zz=`<text x="118" y="-196" font-size="74" fill="#fff" stroke="${K}" stroke-width="12" paint-order="stroke">Z</text><text x="172" y="-246" font-size="50" fill="#fff" stroke="${K}" stroke-width="10" paint-order="stroke">z</text>`;
const snail=`<g transform="translate(128,-196) scale(.8)"><path d="M-60 24 Q0 34 66 24 Q84 8 76 -22" fill="none" stroke="#e9c98f" stroke-width="24" stroke-linecap="round"/><circle cx="-6" cy="-14" r="38" fill="#d9763f" stroke="${K}" stroke-width="7"/><path d="M-6 -14 q12 -14 16 4 q-2 22 -24 12 q-18 -20 6 -36" fill="none" stroke="${K}" stroke-width="6"/><circle cx="70" cy="-30" r="5"/></g>`;
const sweat=`<path d="M176 -30 q26 40 0 50 q-26 -10 0 -50Z" fill="#7fd0f5" stroke="${K}" stroke-width="6"/>`;
const ex=[['기본','도착... 예정',{}],['졸림','5분만...',{lid:.97,mouth:'yawn',extra:zz}],['급함','서두르는 중',{lid:.2,look:9,mouth:'wobble',extra:sweat}],['뿌듯','3년 만에 완료',{lid:.62,mouth:'grin',extra:snail}]];
const css=`<style>@font-face{font-family:B;src:url(data:font/ttf;base64,${fs.readFileSync('../../글꼴/BlackHanSans-Regular.ttf').toString('base64')})}*{margin:0}text{font-family:B}</style>`;
const sheet=`${css}<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1700" viewBox="0 0 1600 1700"><rect width="1600" height="1700" fill="#14505a"/><circle cx="395" cy="880" r="365" fill="#1d6873"/>
<text x="80" y="170" font-size="140" fill="#ffd83d">나중이</text><text x="500" y="165" font-size="56" fill="#fff">세상에서 제일 느린 총알배송 기사</text>
<g transform="translate(375,700) scale(1.1)">${body}${head()}</g>
<g transform="translate(400,1530)"><rect x="-300" y="-52" width="600" height="104" rx="52" fill="#fff"/><text text-anchor="middle" y="21" font-size="58" fill="${K}">“지금... 가는... 중...”</text></g>
${ex.map((e,i)=>{const x=990+(i%2)*380,y=530+Math.floor(i/2)*650;return `<g transform="translate(${x},${y})"><rect x="-175" y="-255" width="350" height="590" rx="30" fill="#0f3f48"/><g transform="scale(.74)">${head(e[2])}</g><text y="205" text-anchor="middle" font-size="58" fill="#ffd83d">${e[0]}</text><text y="278" text-anchor="middle" font-size="42" fill="#fff">${e[1]}</text></g>`}).join('')}</svg>`;
const solo=`${css}<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1500" viewBox="-400 -260 800 1000">${body}${head()}</svg>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1600,height:1700}});const O='../';
await p.setContent(sheet);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:O+'나중이_캐릭터시트.png'});
await p.setViewportSize({width:1080,height:1500});await p.setContent(solo);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:O+'나중이_투명배경.png',omitBackground:true});await b.close()})()
