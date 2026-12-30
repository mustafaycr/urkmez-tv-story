// node yazi.js girdi.json cikti.png -> saydam kutlama yazısı {ust, buyuk, alt, mesaj} (gece görüntüsü üstüne)
const {chromium}=require('playwright'),fs=require('fs');const D=__dirname+'/',F=D+'../haber/font/',o=JSON.parse(fs.readFileSync(process.argv[2])),b64=p=>fs.readFileSync(p).toString('base64');
const ff=fs.readdirSync(F).filter(f=>f.startsWith('poppins')&&f.endsWith('.woff2')).map(f=>`@font-face{font-family:P;font-weight:${f.match(/-(\d00)-/)[1]};src:url(data:font/woff2;base64,${b64(F+f)});unicode-range:${f.includes('-ext-')?'U+0100-0130,U+0132-02AF,U+1E00-1EFF,U+20A0-20CF':'U+0000-00FF,U+0131,U+2000-206F'}}`).join('');
const html=`<meta charset=utf-8><style>${ff}*{margin:0;box-sizing:border-box}html,body{background:none}body{width:1080px;height:1920px;position:relative;font-family:P;color:#fff;text-align:center}
body::before{content:"";position:absolute;inset:0;background:linear-gradient(transparent 62%,rgba(4,10,34,.82) 84%)}
.l{position:absolute;top:130px;left:340px;width:400px;filter:drop-shadow(0 3px 10px #020820)}div{position:absolute;left:60px;right:60px;white-space:nowrap}
.u{top:352px;font-weight:600;font-size:60px;text-shadow:0 3px 16px #020820}.b{top:400px;font-weight:800;font-size:330px;line-height:1.15;letter-spacing:-8px;background:linear-gradient(#fff6cf 22%,#ffd257 52%,#f2a31c 80%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 8px 26px rgba(3,8,32,.75))}
.a{top:1430px;font-weight:800;font-size:86px;line-height:1.15;text-shadow:0 4px 22px #020820}.m{top:1556px;font-weight:600;font-size:42px;line-height:1.42;white-space:pre-line;color:#e8eeff;text-shadow:0 2px 14px #020820}</style>
<img class=l src="data:image/png;base64,${b64(D+'../hava/logo-beyaz.png')}"><div class=u>${o.ust}</div><div class=b>${o.buyuk}</div><div class=a>${o.alt}</div><div class=m>${o.mesaj}</div>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);
const k=await p.evaluate(()=>[...document.querySelectorAll('div')].filter(e=>e.scrollWidth>e.clientWidth+2).map(e=>e.textContent));if(k.length){console.log('DURDU: yazı uzun: '+k);process.exitCode=1}
await p.screenshot({path:process.argv[3],omitBackground:true});await b.close()})();
