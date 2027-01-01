// node story.js girdi.json cikti.png  (1080x1920 haber hikâyesi)
// girdi: {foto, konum:"50% 60%", ust:"KAYIP KEDİ", alt:"ARANIYOR!", yer, cagri}
// foto:"VIDEO" yazılırsa arka plan (y 0-1750) saydam kalır, video-yap.sh oraya videoyu koyar. not: köşede küçük yazı
// tur: haber (varsayılan) | uyari | guzel | aci | davet. Renk ve etiket buna göre değişir, müzik de aynı addaki muzik/haber-TUR.m4a olur
// bilgi:["2 OCAK","CUMARTESİ 08.00","Pazar 10.00’a kadar sürecek"]: en önemli bilgi (gün, saat, yer) kocaman sarı kutuda çıkar
// ust ve alt BÜYÜK harfle, Türkçe yazılır (fırça yazıda küçük ı yok). foto bir JPEG/PNG yolu.
const {chromium}=require('playwright'),fs=require('fs');const D=__dirname+'/';
const o=JSON.parse(fs.readFileSync(process.argv[2])),V=o.foto=='VIDEO',b64=p=>fs.readFileSync(p).toString('base64');
const e=s=>String(s||'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
for(const k of ['foto','ust','alt'])if(!o[k]){console.log('DURDU: eksik alan '+k);process.exit(1)}
if(/[a-zçğıöşü]/.test(o.ust+o.alt)){console.log('DURDU: ust ve alt büyük harf olmalı');process.exit(1)}
const ff=fs.readdirSync(D+'font').filter(f=>f.endsWith('.woff2')).map(f=>`@font-face{font-family:${f[0]=='k'?'K':'P'};font-weight:${f.match(/-(\d00)-/)[1]};src:url(data:font/woff2;base64,${b64(D+'font/'+f)});unicode-range:${f.includes('-ext-')?'U+0100-0130,U+0132-02AF,U+1E00-1EFF,U+20A0-20CF':'U+0000-00FF,U+0131,U+2000-206F'}}`).join('');
// Fırça yazıda olmayan İ Ğ Ş harfleri I G S üstüne çizilir
const nokta={'İ':['I','<svg viewBox="0 0 30 30" style="width:.17em;left:.17em;top:.13em"><ellipse cx=15 cy=15 rx=14 ry=12 transform="rotate(-18 15 15)"/></svg>'],
'Ğ':['G','<svg viewBox="0 0 60 30" style="width:.38em;left:.25em;top:.14em"><path fill=none stroke=currentColor stroke-width=15 stroke-linecap=round d="M8 7C14 24 44 24 52 5"/></svg>'],
'Ş':['S','<svg viewBox="0 0 40 40" style="width:.25em;left:.13em;top:1.13em"><path fill=none stroke=currentColor stroke-width=11 stroke-linecap=round d="M20 5 17 15C32 14 30 33 9 33"/></svg>']};
const firca=t=>e(t).replace(/[İĞŞ]/g,c=>`<i>${nokta[c][0]}${nokta[c][1]}</i>`);
const R={haber:{N:'#0b2350',M:'#0a84d0',B:'${R.B}',K:'#ffc42e',KY:'#0b2350',I:'#ffc42e',W:'#8fd0f7',A:'HABER',C:'#0a84d0',CY:'#fff'},
uyari:{N:'#3a0a0c',M:'#d81f26',B:'#fff1ee',K:'#d81f26',KY:'#fff',I:'#ffb400',W:'#ffb400',A:'UYARI',C:'#d81f26',CY:'#fff'},
guzel:{N:'#123a26',M:'#1f9d55',B:'#f2fbef',K:'#ffd84a',KY:'#123a26',I:'#ffb82e',W:'#a9e3a4',A:'GÜZEL HABER',C:'#1f9d55',CY:'#fff'},
aci:{N:'#23262b',M:'#4a5059',B:'#f1f1f0',K:'#f4f3f0',KY:'#23262b',I:'#c9ccd1',W:'#8b9098',A:'ACI HABER',C:'#23262b',CY:'#fff'},
davet:{N:'#3b0f45',M:'#c2256f',B:'#fff2f6',K:'#c2256f',KY:'#fff',I:'#ffb43a',W:'#ffb43a',A:'ETKİNLİK',C:'#c2256f',CY:'#fff'}}[o.tur||'haber'];
const ACI=o.tur=='aci',N=R.N,M=R.M,mime=/png$/i.test(o.foto)?'png':'jpeg';
const ray=t=>`<svg width=70 height=110 viewBox="0 0 70 110" style="flex:none"><g stroke="${R.I}" stroke-width=10 stroke-linecap=round transform="${t}"><path d="M12 14 58 34M6 56H56M12 98 58 78"/></g></svg>`;
const html=`<meta charset=utf-8><style>${ff}*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:transparent}.b{position:absolute;top:0;left:0;right:0;height:640px;background:radial-gradient(ellipse 780px 600px at 50% 0,${R.B}d6 0,${R.B}d1 62%,${R.B}9c 78%,${R.B}47 90%,${R.B}00 100%)}
.l{position:absolute;top:84px;left:50%;transform:translateX(-50%);width:270px}
.h{position:absolute;top:206px;left:0;right:0;height:84px;display:flex;align-items:center;justify-content:center;color:${N}}.h span{font:800 76px/1 P;letter-spacing:-1px;white-space:nowrap}
.s{position:absolute;top:286px;left:0;right:0;height:140px;display:flex;align-items:center;justify-content:center;gap:34px;color:${M}}.s span{font:400 102px/1.4 K;white-space:nowrap}
.s i{position:relative;font-style:normal}.s i svg{position:absolute;fill:currentColor;overflow:visible}
.f{position:absolute;top:0;left:0;width:1080px;height:1750px;${V?'':`background:url(data:image/${mime};base64,${b64(o.foto)}) ${e(o.konum||'center')}/cover #fff`}}.n{position:absolute;top:566px;right:28px;font:600 28px/1 P;color:#fff;background:#0b2350a6;border-radius:30px;padding:13px 22px}
.p{position:absolute;top:1606px;left:0;right:0;display:flex;justify-content:center}.p div{background:${N};color:#fff;border-radius:60px;padding:17px 38px 17px 30px;display:flex;gap:20px;align-items:center}.p span{font:600 38px/1 P;white-space:nowrap}
.g{position:absolute;left:50%;transform:translateX(-50%);bottom:350px;min-width:700px;background:${R.K};border-radius:36px;padding:28px 44px 26px;text-align:center;color:${R.KY};box-shadow:0 14px 40px #0005}.g span{display:table;margin:0 auto;white-space:nowrap}.g span:nth-child(1){font:800 142px/1 P;letter-spacing:-4px}.g span:nth-child(2){font:800 64px/1.15 P;letter-spacing:-1px;margin-top:8px}.g span:nth-child(3){font:600 42px/1.2 P;margin-top:10px}
.d{position:absolute;bottom:0;left:0}.c{position:absolute;top:1796px;left:60px;right:60px;height:58px;display:flex;align-items:center;justify-content:center;color:#fff}.c span{font:600 42px/1.3 P;white-space:nowrap}</style>
${ACI?'<style>.s span{font:800 84px/1.2 P!important;letter-spacing:-1px}.h span{font-weight:600!important}</style>':''}<div class=f style="${ACI?'filter:grayscale(1)':''}"></div><div class=b></div><div style="position:absolute;top:446px;left:0;right:0;display:flex;justify-content:center"><div style="background:${R.C};color:${R.CY};font:800 30px/1 P;letter-spacing:3px;padding:14px 26px;border-radius:10px">${R.A}</div></div>${o.not?`<div class=n>${e(o.not)}</div>`:''}<img class=l src="data:image/png;base64,${b64(D+'logo.png')}"><div class=h><span data-w=940>${e(o.ust)}</span></div>
<div class=s>${ACI?'':ray('')}<span data-w=740>${ACI?e(o.alt):firca(o.alt)}</span>${ACI?'':ray('matrix(-1 0 0 1 70 0)')}</div>
<svg class=d width=1080 height=235 viewBox="0 0 1080 235"><path fill="${R.W}" d="M0 60C260 0 420 100 700 52S980 20 1080 40V235H0Z"/><path fill="${M}" d="M0 94C240 40 460 134 720 88S1000 62 1080 82V235H0Z"/></svg>
${o.bilgi?`<div class=g>${o.bilgi.map(x=>`<span data-w=800>${e(x)}</span>`).join('')}</div>`:''}${o.yer?`<div class=p><div><svg viewBox="0 0 24 32" width=27 height=36><path fill="${R.I}" d="M12 0C5.4 0 0 5.3 0 11.9 0 20.6 12 32 12 32s12-11.4 12-20.1C24 5.3 18.6 0 12 0Zm0 17a5 5 0 1 1 0-10 5 5 0 0 1 0 10Z"/></svg><span data-w=740>${e(o.yer)}</span></div></div>`:''}<div class=c><span data-w=940>${e(o.cagri)}</span></div>${o.foto_ad?`<div style="position:absolute;bottom:22px;left:0;right:0;text-align:center;font:600 20px/1 P;color:#ffffffc0">${e(o.foto_ad)}</div>`:''}`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);
const u=await p.evaluate(async()=>{await document.fonts.ready;const u=[];for(const x of document.querySelectorAll('[data-w]')){let s=parseFloat(getComputedStyle(x).fontSize);const m=s*.55;while(x.offsetWidth>+x.dataset.w&&s>m)x.style.fontSize=(s-=1)+'px';if(x.offsetWidth>+x.dataset.w)u.push(x.textContent)}return u});
if(u.length){console.log('DURDU: metin çok uzun: '+u.join(' | '));process.exitCode=1}else{await p.screenshot({path:process.argv[3],omitBackground:true});console.log('tamam')}await b.close()})();
