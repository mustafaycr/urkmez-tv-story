// node yazi2.js klasör [ad...] -> gunler.json'daki her gün için klasör/ad.yazi.png (saydam yazı katmanı)
const {chromium}=require('playwright'),fs=require('fs');const D=__dirname+'/',F=D+'../haber/font/',G=JSON.parse(fs.readFileSync(D+'gunler.json')),b64=p=>fs.readFileSync(p).toString('base64');
const ff=fs.readdirSync(F).filter(f=>f.startsWith('poppins')&&f.endsWith('.woff2')).map(f=>`@font-face{font-family:P;font-weight:${f.match(/-(\d00)-/)[1]};src:url(data:font/woff2;base64,${b64(F+f)});unicode-range:${f.includes('-ext-')?'U+0100-0130,U+0132-02AF,U+1E00-1EFF,U+20A0-20CF':'U+0000-00FF,U+0131,U+2000-206F'}}`).join('');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k of process.argv.length>3?process.argv.slice(3):Object.keys(G)){const o=G[k],s=o.hiza!='orta',c=o.renk,uc=o.buyuk.split('\n').length>2;
await p.setContent(`<meta charset=utf-8><style>${ff}*{margin:0;box-sizing:border-box}html,body{background:none}body{width:1080px;height:1920px;position:relative;font-family:P;color:#fff;text-align:${s?'left':'center'}}
body::before{content:"";position:absolute;inset:0;background:linear-gradient(transparent 64%,rgba(4,10,34,.8) 82%)}
.l{position:absolute;top:130px;${s?'left:62px;width:300px':'left:370px;width:340px'};filter:drop-shadow(0 3px 10px rgba(2,8,32,.7))}div{position:absolute;left:66px;right:66px;white-space:pre}
.t{top:${s?300:318}px;font-weight:600;font-size:42px;text-shadow:0 2px 14px rgba(2,8,32,.8)}.b{top:${s?348:366}px;font-weight:800;line-height:1.12;letter-spacing:-3px;padding-bottom:20px;background:linear-gradient(${c[0]} 10%,${c[1]} 50%,${c[2]});-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 6px 22px rgba(3,8,32,.6))}
.a{top:1440px;font-weight:800;text-align:center;font-size:70px;line-height:1.2;text-shadow:0 4px 22px rgba(2,8,32,.8)}.m{top:1546px;text-align:center;font-weight:600;font-size:42px;line-height:1.42;color:#eef2ff;text-shadow:0 2px 14px rgba(2,8,32,.8)}</style>
<img class=l src="data:image/png;base64,${b64(D+'../hava/logo-beyaz.png')}"><div class=t>${o.tarih}</div><div class=b style="font-size:${uc?122:s?158:154}px">${o.buyuk}</div><div class=a>${o.alt}</div><div class=m>${o.mesaj}</div>`);
await p.evaluate(()=>document.fonts.ready);const t=await p.evaluate(()=>[...document.querySelectorAll('div')].filter(e=>e.scrollWidth>e.clientWidth+2).map(e=>e.textContent));if(t.length){console.log('DURDU: yazı uzun: '+t);process.exitCode=1}
await p.screenshot({path:`${process.argv[2]}/${k}.yazi.png`,omitBackground:true})}await b.close()})();
