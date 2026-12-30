// node story.js veri.json cikti.png|cikti.mp4  (mp4: 10 sn hareketli, müzikli) -> 1080x1920 hava durumu hikâyesi. Gökyüzü, deniz ve palmiye veriye göre değişir.
const {chromium}=require('playwright'),fs=require('fs');const D=__dirname+'/',F=D+'../haber/font/';
const o=JSON.parse(fs.readFileSync(process.argv[2])),b64=p=>fs.readFileSync(p).toString('base64');
const ff=fs.readdirSync(F).filter(f=>f.startsWith('poppins')&&f.endsWith('.woff2')).map(f=>`@font-face{font-family:P;font-weight:${f.match(/-(\d00)-/)[1]};src:url(data:font/woff2;base64,${b64(F+f)});unicode-range:${f.includes('-ext-')?'U+0100-0130,U+0132-02AF,U+1E00-1EFF,U+20A0-20CF':'U+0000-00FF,U+0131,U+2000-206F'}}`).join('');
let sd=7;const R=()=>(sd=(sd*16807)%2147483647)/2147483647;
// durum: [ad, gök üst, gök alt, deniz uzak, deniz yakın, dağ uzak, dağ yakın, kart vurgu]
const K={acik:['Güneşli','#0f7fdc','#a9e2ff','#1c93d6','#0a5fae','#7db7dc','#3f8f86'],parcali:['Parçalı bulutlu','#2b86cf','#bfe3f6','#2b8cc6','#12609f','#86b3cf','#47867f'],
bulutlu:['Bulutlu','#5d7f9e','#cfdce6','#5387a8','#2c5f82','#93aabb','#4f7478'],yagmur:['Yağmurlu','#33506f','#93abbf','#436f8e','#234a69','#6f8799','#3b5a62'],
firtina:['Gök gürültülü sağanak','#1c2a47','#6d7e9b','#33557a','#182f50','#4f6079','#2b414f'],sis:['Sisli','#8a9cab','#dde4e8','#86a0b0','#5f7e92','#b3c0c9','#8399a0'],kar:['Karlı','#6c8fb3','#e3edf5','#5d8cb0','#376890','#dbe6ef','#a5bccb']}[o.durum];
if(!K){console.log('DURDU: durum '+o.durum);process.exit(1)}
const v=o.ruzgar.hiz,yn=[['Yıldız','Kuzeyden'],['Poyraz','Kuzeydoğudan'],['Gündoğusu','Doğudan'],['Keşişleme','Güneydoğudan'],['Kıble','Güneyden'],['Lodos','Güneybatıdan'],['Günbatısı','Batıdan'],['Karayel','Kuzeybatıdan']][Math.round(o.ruzgar.yon/45)%8];
const sv=v<12?0:v<20?1:v<29?2:v<39?3:v<62?4:5,guc=['Çok hafif','Hafif','Orta','Canlı','Kuvvetli','Fırtına'][sv];
const iyi=/^\d{4}-(\d\d)-(\d\d)$/.exec(o.gun),dt=new Date(o.gun+'T12:00:00Z');
const tarih=+iyi[2]+' '+'Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split(' ')[iyi[1]-1]+' '+'Pazar Pazartesi Salı Çarşamba Perşembe Cuma Cumartesi'.split(' ')[dt.getUTCDay()];
const VID=/\.mp4$/.test(process.argv[3]);let bn=0;
const bulut=(x,y,s,c,a=1)=>`<g class=bl style="--m:${(bn++%2?-1:1)*(12+4*bn)}px"><g transform="translate(${x} ${y}) scale(${s})" opacity="${a}" fill="${c}"><path d="M60 150a62 62 0 0 1 4-124 96 96 0 0 1 178-22 74 74 0 0 1 112 58 46 46 0 0 1-6 88Z"/></g></g>`;
const kapali=['bulutlu','yagmur','firtina','kar'].includes(o.durum),kc={bulutlu:['#eef3f7','#d3dee7'],yagmur:['#b9c7d4','#8fa3b5'],firtina:['#7486a0','#4d5e7b'],kar:['#ffffff','#dde8f1'],parcali:['#ffffff','#e6f2fa'],acik:['#ffffff','#ffffff']}[o.durum]||['#eef3f7','#dbe3e9'];
const gunes=(x,y)=>`<circle cx=${x} cy=${y} r=330 fill="url(#g)" class=gn /><circle cx=${x} cy=${y} r=112 fill="#ffd54a"/><circle cx=${x} cy=${y} r=112 fill="url(#g2)"/>`;
let gok='';if(o.durum=='acik')gok=gunes(820,560)+bulut(-120,690,.75,'#fff',.75);
if(o.durum=='parcali')gok=gunes(820,540)+bulut(590,580,1.05,kc[1])+bulut(660,620,1,kc[0])+bulut(-120,720,.8,'#fff',.8);
if(kapali)gok=bulut(-160,560,1.2,kc[1],.3)+bulut(420,470,1.5,kc[1])+bulut(650,560,1.35,kc[0])+bulut(-90,760,.9,kc[0],.55);
if(o.durum=='sis')gok=[620,720,820,900,980].map((y,i)=>`<rect class=bl style="--m:${i%2?-50:50}px" x=${-100+i*40} y=${y} width=1200 height=46 rx=23 fill="#fff" opacity=".38"/>`).join('');
const eg=5+sv*4;let dus='';
if(o.durum=='yagmur'||o.durum=='firtina')for(let i=0;i<120;i++){const x=R()*1250-60,y=600+R()*640,l=34+R()*34;dus+=`<path d="M${x} ${y}l${-l*Math.tan(eg*Math.PI/180)} ${l}" stroke="#e4f1fb" stroke-width=${3+R()*2} stroke-linecap=round opacity=${.35+R()*.45} />`}
if(o.durum=='kar')for(let i=0;i<90;i++)dus+=`<circle cx=${R()*1080} cy=${560+R()*680} r=${4+R()*8} fill="#fff" opacity=${.6+R()*.4} />`;
const kay=o.durum=='kar'?0:640*Math.tan(eg*Math.PI/180);if(dus)dus=`<g mask="url(#m)"><g class=dus style="--x:${-kay}px;--t:${o.durum=='kar'?5:.625}s">${dus}<g transform="translate(${kay} -640)">${dus}</g></g></g>`;
if(o.durum=='firtina')dus+='<path class=sm d="M520 700 420 890h74l-46 150 160-206h-82l62-134Z" fill="#ffd54a"/>';
// rüzgâr çizgileri: hız arttıkça çoğalır
const tel=(x,y,w,a,i)=>`<path class=tl pathLength=1 style="animation-delay:-${(i*.7)%2.5}s" d="M${x} ${y}h${w}c60 0 66-66 18-68-34-1-40 40-12 44" fill=none stroke="#fff" stroke-width=9 stroke-linecap=round opacity=${a} />`;
const ruz=[[90,905,230],[330,985,200],[40,1050,300],[430,840,190],[180,790,150],[470,1080,220]].slice(0,sv+1).map((t,i)=>tel(...t,.92-i*.07,i)).join('');
const dalga=(y,a,c,op=1)=>{let d=`M-160 ${y}`;for(let x=-160;x<1280;x+=120)d+=`q30 ${-a} 60 0t60 0`;return `<path d="${d}V1920H-160Z" class=dl style="--t:${a>am*.8?2.5:5}s" fill="${c}" opacity="${op}"/>`};
const am=5+sv*6;
// palmiye: rüzgârla sola doğru değil, estiği yana (sağa) eğilir
const bk=sv*26,tx=930+bk*.55,ty=905+sv*7;const yap=[[-168,1],[-138,1.08],[-108,.9],[-72,.9],[-40,1.08],[-12,1],[18,.86],[-196,.84]].map(([a,l])=>{const kay=Math.cos(a*Math.PI/180)<0?sv*13:sv*2;const A=(a+kay)*Math.PI/180,L=205*l,x=tx+L*Math.cos(A),y=ty+L*Math.sin(A)+64;const mx=tx+L*.55*Math.cos(A),my=ty+L*.62*Math.sin(A)-36;return `<path d="M${tx} ${ty}Q${mx} ${my-16} ${x} ${y}Q${mx} ${my+44} ${tx} ${ty}Z"/>`}).join('');
const palm=`<g class=pl><path d="M868 1330C880 1190 ${890+bk*.1} 1040 ${tx-9} ${ty}L${tx+13} ${ty+4}C${925+bk*.1} 1050 914 1190 916 1330Z" fill="#6b4a33"/><g fill="#1f6b4c" class=yp>${yap}</g><g fill="#6b4a33"><circle cx=${tx-13} cy=${ty+16} r=13 /><circle cx=${tx+13} cy=${ty+20} r=13 /></g></g>`;
const ikon=(t,g)=>{const c='<path fill="#c3d3e0" d="M22 74a19 19 0 0 1 1-38 28 28 0 0 1 53-6 22 22 0 0 1 3 44Z"/>',s=g?'<path fill="#f5b81f" d="M62 14a32 32 0 1 0 22 50A34 34 0 0 1 62 14Z"/>':'<circle cx=50 cy=48 r=21 fill="#ffb81c"/><g stroke="#ffb81c" stroke-width=7 stroke-linecap=round>'+[0,45,90,135,180,225,270,315].map(a=>`<path d="M50 16V9" transform="rotate(${a} 50 48)"/>`).join('')+'</g>';
const m={acik:s,parcali:`<g transform="translate(14 -12) scale(.82)">${s}</g><g transform="translate(-4 14) scale(.92)">${c.replace('#c3d3e0','#b4c8d8')}</g>`,bulutlu:c,sis:c+'<path stroke="#9db2c2" stroke-width=6 stroke-linecap=round d="M20 86H80"/>',yagmur:`<g transform="translate(0 -8)">${c}</g><path stroke="#1b86d8" stroke-width=7 stroke-linecap=round d="M32 76l-5 14M52 76l-5 14M72 76l-5 14"/>`,firtina:`<g transform="translate(0 -8)">${c}</g><path fill="#ffb81c" d="M52 62 36 84h12l-6 16 22-24H52l8-14Z"/>`,kar:`<g transform="translate(0 -8)">${c}</g><g fill="#5aa9e0"><circle cx=30 cy=82 r=5 /><circle cx=50 cy=90 r=5 /><circle cx=70 cy=82 r=5 /></g>`};return `<svg viewBox="0 0 100 100" width=92 height=92>${m[t]}</svg>`};
const sa=h=>String(h%24).padStart(2,'0')+'.00',y=o.yagis;
const not=o.durum=='firtina'?'Gök gürültülü sağanak bekleniyor, dikkatli olun':o.durum=='kar'?'Kar yağışı bekleniyor, yollara dikkat':sv>=4?'Rüzgâr kuvvetli, sahilde ve balkonlarda dikkat':o.durum=='sis'?'Sis bekleniyor, trafikte dikkatli olun':y.mm>=1?(y.ilk<=9?'Gün içinde yağış bekleniyor, şemsiyenizi alın':`Yağış ihtimali ${sa(y.ilk)} sonrası, şemsiyenizi alın`):o.enDusuk<=5?`En düşük ${o.enDusuk}°, sıkı giyinin`:o.enYuksek>=33?'Öğle sıcağına dikkat, bol su için':y.mm>0?'Kısa süreli hafif yağmur görülebilir':'Yağış beklenmiyor';
const N='#0b2350';
const html=`<meta charset=utf-8><style>${ff}*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:P;font-weight:600;color:#fff}
.sc{position:absolute;inset:0}.l{position:absolute;top:120px;left:64px;width:290px}
.t{position:absolute;top:150px;right:64px;text-align:right}.t b{display:block;font-weight:800;font-size:50px;line-height:1.15}.t span{font-size:38px}.t p{display:flex;justify-content:flex-end;align-items:center;gap:12px;font-size:27px;margin-top:10px;white-space:nowrap;opacity:.95}
.d{position:absolute;top:290px;left:60px;font-weight:800;font-size:330px;line-height:1;letter-spacing:-14px;text-shadow:0 10px 40px #0b235033}
.a{position:absolute;top:622px;left:68px;font-weight:800;font-size:${K[0].length>16?46:64}px;line-height:1.1;text-shadow:0 4px 20px #0b235055}
.k{position:absolute;left:50px;right:50px;top:1150px;background:#fff;border-radius:48px;color:${N};box-shadow:0 24px 60px #0b235040;padding:34px 40px 30px}
.r{display:flex;align-items:center;gap:36px}.r .x{flex:1}.r small{display:block;font-size:32px;color:#5c7189;font-weight:600}.r b{display:block;font-weight:800;font-size:62px;line-height:1.12}
.v{text-align:right}.v b{font-size:88px;line-height:1}.v em{font-style:normal;font-size:32px;color:#5c7189}
.h{display:flex;margin-top:26px;border-top:3px solid #e4ecf3;padding-top:22px}.h div{flex:1;text-align:center;font-size:32px;color:#5c7189;line-height:1.2}.h svg{display:block;margin:4px auto}.h b{color:${N};font-weight:800;font-size:48px}
.n{position:absolute;left:50px;right:50px;top:1672px;height:78px;border-radius:39px;background:${N};display:flex;align-items:center;justify-content:center;font-size:36px;white-space:nowrap}
.q{position:absolute;left:0;right:0;top:1766px;text-align:center;font-size:24px;opacity:.85}${VID?`.bl{animation:bl 5s ease-in-out infinite}@keyframes bl{50%{transform:translateX(var(--m))}}.gn{transform-box:fill-box;transform-origin:center;animation:gn 2.5s ease-in-out infinite}@keyframes gn{50%{transform:scale(1.09)}}.dl{animation:dl var(--t) linear infinite}@keyframes dl{to{transform:translateX(120px)}}.pl{transform-origin:892px 1330px;animation:pl 2.5s ease-in-out infinite}@keyframes pl{50%{transform:rotate(${.5+sv*.5}deg)}}.yp{transform-origin:${tx}px ${ty}px;animation:yp ${sv>2?.625:1.25}s ease-in-out infinite}@keyframes yp{50%{transform:rotate(${1.2+sv*.7}deg)}}.dus{animation:du var(--t) linear infinite}@keyframes du{to{transform:translate(var(--x),640px)}}.tl{stroke-dasharray:.75 1.25;animation:tl 2.5s linear infinite}@keyframes tl{from{stroke-dashoffset:.75}to{stroke-dashoffset:-1.25}}.sm{animation:sm 2.5s steps(1) infinite}@keyframes sm{0%{opacity:1}12%{opacity:.2}16%{opacity:1}30%{opacity:0}}`:''}</style>
<svg class=sc viewBox="0 0 1080 1920"><defs><linearGradient id=mg x2=0 y2=1><stop offset=0 stop-color="#000"/><stop offset=.12 stop-color="#fff"/></linearGradient><mask id=m maskUnits=userSpaceOnUse x=-200 y=600 width=1500 height=720><rect x=-200 y=600 width=1500 height=720 fill="url(#mg)"/></mask><linearGradient id=s x2=0 y2=1><stop stop-color="${K[1]}"/><stop offset=1 stop-color="${K[2]}"/></linearGradient><radialGradient id=g><stop offset=.3 stop-color="#fff3b8" stop-opacity=.75 /><stop offset=1 stop-color="#fff3b8" stop-opacity=0 /></radialGradient><radialGradient id=g2 cx=.35 cy=.3><stop stop-color="#fff2b0"/><stop offset=1 stop-color="#ffc52e" stop-opacity=0 /></radialGradient><linearGradient id=w x2=0 y2=1><stop stop-color="${K[3]}"/><stop offset=1 stop-color="${K[4]}"/></linearGradient></defs>
<rect width=1080 height=1120 fill="url(#s)"/>${gok}
<path fill="${K[5]}" d="M0 1010C120 930 210 960 320 990S520 900 660 940 900 1000 1080 930V1120H0Z"/><path fill="${K[6]}" d="M0 1062C90 1000 200 1010 300 1046S420 1078 520 1080H0Z"/>
<rect y=1076 width=1080 height=844 fill="url(#w)"/>${dalga(1112,am*.6,'#fff',.16)}${dalga(1150,am,'#fff',.14)}
<path fill="#f1d9a4" d="M560 1300C700 1236 900 1216 1080 1210V1480C1066 1420 1040 1390 1000 1380H480Z"/>${palm}${dus}${ruz}</svg>
<img class=l src="data:image/png;base64,${b64(D+'logo-beyaz.png')}"><div class=t><b>Ürkmez’de bugün</b><span>${tarih}</span><p><svg viewBox="0 0 24 32" width=20 height=27><path fill="#ffc42e" fill-rule=evenodd d="M12 0C5.4 0 0 5.3 0 11.9 0 20.6 12 32 12 32s12-11.4 12-20.1C24 5.3 18.6 0 12 0Zm0 17a5 5 0 1 1 0-10 5 5 0 0 1 0 10Z"/></svg>Ürkmez · Doğanbey · Gümüldür · Özdere</p></div>
<div class=d>${o.enYuksek}°</div><div class=a>${K[0]}</div>
<div class=k><div class=r><svg width=190 height=190 viewBox="0 0 190 190"><circle cx=95 cy=95 r=91 fill="#eaf4fc"/><g font-family=P font-weight=800 font-size=26 fill="#5c7189" text-anchor=middle><text x=95 y=34>K</text><text x=170 y=104>D</text><text x=95 y=175>G</text><text x=20 y=104>B</text></g><g transform="rotate(${(o.ruzgar.yon+180)%360} 95 95)"><path d="M95 42 122 88H105V146H85V88H68Z" fill="#0a84d0"/></g></svg>
<div class=x><small>Rüzgâr · ${guc}</small><b>${yn[0]}</b><small>${yn[1]} esiyor</small></div><div class=v><small>en çok</small><b>${v}</b><em>km/sa</em></div></div>
<div class=h>${o.dilim.map(t=>`<div>${t.ad}${ikon(t.tur,t.gece)}<b>${t.c}°</b></div>`).join('')}</div></div>
<div class=n>${not}</div><div class=q>Tahmin: MET Norway</div>`;
(async()=>{const b=await chromium.launch(),ac=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);return p},p=await ac();
const k=await p.evaluate(()=>{const n=document.querySelector('.n'),c=document.querySelector('.k').getBoundingClientRect();return n.scrollWidth>n.clientWidth?'not uzun':c.bottom>1665?'kart taştı '+c.bottom:''});
if(k){console.log('DURDU: '+k);await b.close();process.exit(1)}
if(/\.ust\.png$/.test(process.argv[3])){ // gerçek video üstüne konacak saydam katman
await p.evaluate(()=>{document.querySelector('.q').textContent+=' · Görüntü temsilidir'});await p.addStyleTag({content:'.sc{display:none}html,body{background:none!important}.k{background:rgba(255,255,255,.95)}body::before{content:"";position:absolute;inset:0;background:linear-gradient(rgba(6,30,70,.45),rgba(6,30,70,.12) 38%,transparent 55%,rgba(6,30,70,.45))}.t,.l,.q{filter:drop-shadow(0 2px 8px rgba(6,30,70,.5))}'});await p.screenshot({path:process.argv[3],omitBackground:true})}else if(!VID)await p.screenshot({path:process.argv[3]});else{
// 5 saniyelik döngü (125 kare) çizilir, iki kez döner
const t=fs.mkdtempSync(require('os').tmpdir()+'/hava-'),cp=require('child_process');let n=0;
const isci=async q=>{for(let i;(i=n++)<125;){await q.evaluate(ms=>{for(const a of document.getAnimations()){a.pause();a.currentTime=ms}},i*40);await q.screenshot({path:`${t}/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:93})}};
await Promise.all([p,await ac(),await ac()].map(isci));
try{cp.execSync("python3 -c 'import imageio_ffmpeg'",{stdio:'ignore'})}catch(e){cp.execSync('pip install -q imageio-ffmpeg')}
const ff=String(cp.execSync("python3 -c 'import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())'")).trim();
cp.execFileSync(ff,['-v','error','-y','-stream_loop','1','-framerate','25','-i',t+'/%03d.jpg','-i',D+'../muzik/hava.m4a','-t','10','-vf','scale=1080:1920:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-af','afade=t=out:st=9:d=1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart',process.argv[3]]);fs.rmSync(t,{recursive:true})}
console.log('tamam');await b.close()})();
