// node eczane-story.js cikti.png            -> bugünün story'si (resmi veriden)
// node eczane-story.js cikti.png test.json  -> verilen listeyle deneme
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const [,,out,test]=process.argv;
fs.rmSync(out,{force:true}); // hata olursa eski görsel kalmasın
const dur=m=>{console.error('DURDU: '+m);process.exit(1)};
const BIZIM=['ÜRKMEZ','GÜMÜLDÜR-ÜRKMEZ','GÜMÜLDÜR-ÖZDERE','ÖZDERE','DOĞANBEY'];
// Belediye verisi bazı cep numaralarının başına 0232 koyuyor
const TEL={'02327420060':'05057420060','02327083553':'05537083553',
 '02327421704':'02327421320'}; // Ürkmez Eczanesi: sayfa sahibi Google'daki numarayı seçti (30.12.2026)
// 30.12.2026'da başka kaynaklarla karşılaştırılan eczaneler: [telefon, kapı no]. Listede olmayan ya da değişen bilgi yayınlanmaz.
const ONAYLI={'ÜRKMEZ|ADA':['05057420060','9/A'],'ÜRKMEZ|ÜRKMEZ':['02327421320','101/A'],'ÜRKMEZ|GÜLCE':['02327421677','107'],'ÜRKMEZ|ÇAĞLA':['02327422000','49/A'],
 'GÜMÜLDÜR|ŞANLI':['02327974363','146/C'],'ÖZDERE|DERİN':['02327974318','128/A'],'ÖZDERE|MERKEZ':['05537083553','83/J'],
 'ÖZDERE|ÜNAL':['02327987374','577/D']};
const bugun=new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Istanbul'}).format(new Date());
const yarinYazi=new Intl.DateTimeFormat('tr',{timeZone:'UTC',day:'numeric',month:'long'}).format(new Date(Date.parse(bugun+'T12:00:00Z')+864e5));
const url='https://openapi.izmir.bel.tr/api/ibb/nobetcieczaneler';
let d;try{d=JSON.parse(test?fs.readFileSync(test,'utf8'):execFileSync('curl',['-sSf','-m','25','--retry','4','--retry-all-errors','--retry-delay','4',url],{encoding:'utf8',maxBuffer:2e7}))}catch(e){dur('Veri alınamadı: '+e.message)}
if(!test)d=d.filter(x=>x.Tarih?.startsWith(bugun));
if(!d.length)dur('Bugüne ait nöbet verisi yok');
const b=x=>x.Bolge.trim();
const biz=d.filter(x=>BIZIM.includes(b(x))),sef=d.filter(x=>b(x)==='SEFERİHİSAR');
if(biz.length!==1)dur(`Bölgede 1 yerine ${biz.length} nöbetçi var: ${biz.map(x=>x.Adi).join(', ')}`);
for(const n of [...biz,...sef])if((n.BolgeAciklama||'').trim())dur(`${n.Adi} için özel not var: ${n.BolgeAciklama}`);
const x=biz[0],U=s=>s.toLocaleUpperCase('tr'),boy=+x.LokasyonY;
if(!(boy>26.8&&boy<27.3))dur('Konum bilgisi hatalı');
const yer=boy<26.985?'ÜRKMEZ':boy<27.035?'GÜMÜLDÜR':'ÖZDERE';
const ad=s=>U(s).replace(/\s*ECZANESİ\s*$/,'').trim();
let isim=ad(x.Adi);if(isim.startsWith(yer+' '))isim=isim.slice(yer.length+1);
const tel=t=>{t=t.replace(/\D/g,'');t=TEL[t]||t;if(!/^0\d{10}$/.test(t))dur('Telefon hatalı: '+t);return `${t.slice(0,4)} ${t.slice(4,7)} ${t.slice(7,9)} ${t.slice(9)}`};
const onay=ONAYLI[yer+'|'+isim];
if(!onay)dur(`${yer} ${isim} Eczanesi onaylı listede yok, önce telefonla doğrula`);
if(tel(x.Telefon).replace(/ /g,'')!==onay[0]||!x.Adres.includes(onay[1]))dur(`${yer} ${isim} Eczanesi bilgisi değişmiş: ${x.Adres} ${x.Telefon}`);
const baslik=s=>s.toLocaleLowerCase('tr').replace(/(^|[\s.\/:])(\p{L})/gu,(m,a,c)=>a+c.toLocaleUpperCase('tr'));
const adres=(ham,son)=>{let adr=U(ham).replace(/\s+/g,' ').trim().replace(/\/?\s?SEFERİHİSAR.*$/,'').replace(/\s(ÜRKMEZ|GÜMÜLDÜR|ÖZDERE)$/,'').replace(/^GÜMÜLDÜR /,'')
 .replace(/(^|\s)(MH|MAH)\b\.?\s*/,' MAH. ').replace(/\bBLV\.?\s*(NO)?[.:]?\s*(?=\d)/,'BLV. NO:').replace(/\bCA?D\.?\s*(?=NO)/,'CAD. ').replace(/\bCA?D\.\s*(?=\d)/,'CAD. NO:').replace(/\bSK\./,'SOK.').trim();
adr=adr.replace(/^(.+?) CD\.? (.+? MAH\.) (?:NO)[ .:]*(.*)$/,'$2 $1 CAD. NO:$3');
const m=adr.match(/^(.*?MAH\.) (.*)$/);return [...(m?[m[1],m[2]]:[adr]).map(baslik),son]};
const sat=adres(x.Adres,`${baslik(yer)}, ${yer==='ÜRKMEZ'?'Seferihisar':'Menderes'} / İzmir`);
const e=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const b64=f=>fs.readFileSync(path.join(__dirname,f)).toString('base64');
const font=[600,800].flatMap(w=>[['latin','U+0000-00FF,U+0131,U+2000-206F'],['latin-ext','U+0100-0130,U+0132-02AF,U+1E00-1EFF']].map(([t,r])=>`@font-face{font-family:N;font-weight:${w};src:url(data:font/woff2;base64,${b64(`haber/font/poppins-${t}-${w}-normal.woff2`)});unicode-range:${r}}`)).join('');
// Seferihisar'da yalnız 0232 743 ile başlayan numara güvenilir; değilse adres yazılır
const telVar=s=>/^0232743\d{4}$/.test(s.Telefon);
const sefBilgi=s=>/^0232743\d{4}$/.test(s.Telefon)?tel(s.Telefon):e(baslik(s.Adres.trim()));
if(!sef.length||sef.length>2)dur(`Seferihisar'da ${sef.length} nöbetçi görünüyor`);
const B='color:#fff;';
const saat=`<div style="position:absolute;left:556px;top:1296px;width:2px;height:78px;background:#c9ccd3"></div>
<div class=x style="left:574px;top:1291px;font:700 21px N;color:#0d1b34">GEÇERLİLİK</div><div style="left:574px;top:1317px;font:700 26px N;color:#b90a10" class="x fit" data-w=172>${yarinYazi}</div><div class=x style="left:574px;top:1352px;font:600 17px N;color:#0d1b34">saat 08:30'a kadar</div>`;
const kutu=l=>`${saat}<div style="position:absolute;left:91px;top:1400px;width:670px;height:258px;box-sizing:border-box;border:5px solid #fff;border-radius:34px 34px 134px 34px;background:#0d1b34"></div>
<div style="position:absolute;left:126px;top:1474px;width:108px;height:108px;border-radius:50%;background:#fff"></div>
<svg style="position:absolute;left:153px;top:1492px" width=54 height=72 viewBox="0 0 36 48"><path fill="#0d1b34" fill-rule="evenodd" d="M18 0C8 0 0 8 0 18c0 13 18 30 18 30s18-17 18-30C36 8 28 0 18 0zm0 11a7 7 0 1 1 0 14 7 7 0 0 1 0-14z"/></svg>
<div class="x fit" data-w=470 style="left:256px;top:1420px;font:700 27px N;${B}">SEFERİHİSAR MERKEZ</div>${l.length===1
?`<div class="x fit" data-w=475 style="left:256px;top:1457px;font:800 42px N;${B}">${e(ad(l[0].Adi))} ECZANESİ</div><div class="x fit" data-w=460 style="left:256px;top:1519px;font:600 23px N;${B}">${e(adres(l[0].Adres,'').filter(Boolean).join(' '))}</div><div class="x fit" data-w=400 style="left:256px;top:1558px;font:800 ${telVar(l[0])?42:28}px N;${B}">${telVar(l[0])?tel(l[0].Telefon):'Seferihisar / İzmir'}</div>`
:l.slice(0,2).map((s,i)=>`<div class="x fit" data-w=${i?430:470} style="left:256px;top:${1460+i*90}px;font:800 32px N;${B}">${e(ad(s.Adi))} ECZANESİ</div><div class="x fit" data-w=${i?390:460} style="left:256px;top:${1499+i*90}px;font:700 30px N;${B}">${sefBilgi(s)}</div>`).join('')}`;
const sayfa=(sablon,yer,isim,sat,telefon,alt)=>`<!doctype html><html lang=tr><meta charset=utf-8><style>${font}*{margin:0}body{width:1080px;height:1920px;overflow:hidden;background:url(data:image/png;base64,${b64(sablon)})}
#k{position:absolute;width:941px;height:1672px;transform-origin:0 0;transform:scale(${1080/941},${1920/1672})}.x{position:absolute;white-space:nowrap;line-height:1.3!important;word-spacing:.09em;transform-origin:0 50%}
.r{color:#fff;line-height:1!important}</style><body><div id=k>
<div class="x r fit" data-w=440 style="left:392px;top:624px;font:700 46px N">${yer}</div>
<div class="x r fit" data-w=440 style="left:390px;top:690px;font:800 92px N">${e(isim)}</div>
<div class="x r" style="left:392px;top:801px;font:700 64px N">ECZANESİ</div>
${sat.map((s,i)=>`<div class="x fit" data-w=${i==2?470:485} style="left:256px;top:${1165+i*31}px;font:600 22.5px N;color:#0d1b34">${e(s)}</div>`).join('')}
<div class="x fit" data-w=282 style="left:255px;top:1331px;font:700 41px N;color:#b90a10">${telefon}</div>
${alt}</div></body></html>`;
const isler=[[out,sayfa('sablon.png',yer,isim,sat,tel(x.Telefon),kutu(sef))]];
(async()=>{const br=await chromium.launch();
for(const [dosya,html] of isler){const p=await br.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>document.querySelectorAll('.fit').forEach(n=>{const w=+n.dataset.w;if(n.offsetWidth>w)n.style.transform=`scale(${w/n.offsetWidth})`}));
await p.screenshot({path:dosya});await p.close()}
await br.close();
console.log(JSON.stringify({tarih:bugun,yer,eczane:x.Adi,adres:sat,telefon:tel(x.Telefon),seferihisar:sef.map(s=>[s.Adi,...adres(s.Adres,''),sefBilgi(s)].join(' ')),dosyalar:isler.map(i=>i[0])}))})();
