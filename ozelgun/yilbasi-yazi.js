// node yilbasi-yazi.js cikti.png -> yılbaşı yazısı (saydam)
const {chromium}=require('playwright'),fs=require('fs');const F=__dirname+'/../haber/font/',b=p=>fs.readFileSync(p).toString('base64');
const el=b(__dirname+'/font/damion.woff2');const elx=b(__dirname+'/font/damion-ext.woff2');
const pp=fs.readdirSync(F).filter(f=>f.startsWith('poppins')&&f.endsWith('.woff2')).map(f=>`@font-face{font-family:P;font-weight:${f.match(/-(\d00)-/)[1]};src:url(data:font/woff2;base64,${b(F+f)});unicode-range:${f.includes('-ext-')?'U+0100-0130,U+0132-02AF':'U+0000-00FF,U+0131,U+2000-206F'}}`).join('');
const h=`<meta charset=utf-8><style>${pp}@font-face{font-family:E;src:url(data:font/woff2;base64,${el});unicode-range:U+0000-00FF,U+0131}@font-face{font-family:E;src:url(data:font/woff2;base64,${elx});unicode-range:U+0100-0130,U+0132-02AF}
*{margin:0}html,body{background:none}body{width:1080px;height:1920px;position:relative;text-align:center;color:#fff}div{position:absolute;left:0;right:0;white-space:nowrap}
.a{top:905px;font:700 118px/1 P;letter-spacing:6px;background:linear-gradient(#fff3c4 15%,#ffd05a 55%,#f0a328 90%);-webkit-background-clip:text;color:transparent}.b{top:1032px;font:82px/1.2 E;text-shadow:0 2px 12px rgba(4,8,30,.7)}.c{top:1140px;font:500 33px/1.4 P;color:#f1f3ff;text-shadow:0 2px 10px rgba(4,8,30,.8)}</style>
<div class=a>2027</div><div class=b>Yeni Yılınız Kutlu Olsun</div><div class=c>Sağlık, mutluluk ve huzur dolu bir yıl dileriz</div>`;
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});await p.setContent(h);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2],omitBackground:true});await br.close()})()
