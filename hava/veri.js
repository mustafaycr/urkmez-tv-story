// node veri.js YYYY-AA-GG cikti.json  -> Ürkmez'in o günkü tahminini özetler (kaynak: MET Norway, CC BY 4.0)
const {execFileSync}=require('child_process'),fs=require('fs');
const gun=process.argv[2],dur=m=>{console.log('DURDU: '+m);process.exit(1)};
if(!/^\d{4}-\d\d-\d\d$/.test(gun||''))dur('tarih YYYY-AA-GG olmalı');
let j;try{j=JSON.parse(execFileSync('curl',['-sSf','-m','30','-A','hava-story/1.0','https://api.met.no/weatherapi/locationforecast/2.0/complete?lat=38.08&lon=26.95&altitude=5'],{maxBuffer:2e7}))}catch(e){dur('tahmin alınamadı')}
const yas=(Date.now()-Date.parse(j.properties.meta.updated_at))/36e5;if(yas>18)dur('tahmin eski');
const S=j.properties.timeseries.map(t=>{const z=new Date(Date.parse(t.time)+108e5).toISOString(),i=t.data.instant.details,n=t.data.next_1_hours;
return {g:z.slice(0,10),s:+z.slice(11,13),c:i.air_temperature,r:i.wind_speed*3.6,y:i.wind_from_direction,b:i.cloud_area_fraction,n:n&&n.summary.symbol_code,mm:n&&n.details.precipitation_amount}}).filter(t=>t.g===gun&&t.s>=6);
for(let s=9;s<24;s++)if(!S.some(t=>t.s===s&&t.n))dur('saatlik tahmin eksik: '+s);
const tur=t=>/thunder/.test(t.n)?'firtina':/snow|sleet/.test(t.n)?'kar':/rain/.test(t.n)?'yagmur':/fog/.test(t.n)?'sis':/^cloudy/.test(t.n)?'bulutlu':/partly/.test(t.n)?'parcali':'acik';
const W=S.filter(t=>t.s>=8&&t.s<=21),mm=S.reduce((a,t)=>a+t.mm,0),T=S.map(tur),say=k=>W.filter(t=>tur(t)===k).length,ort=W.reduce((a,t)=>a+t.b,0)/W.length;
const h=T.includes('firtina')?'firtina':T.includes('kar')?'kar':mm>=1?'yagmur':say('sis')>=4?'sis':ort<30?'acik':ort<75?'parcali':'bulutlu';
const en=W.reduce((a,t)=>t.r>a.r?t:a);let x=0,y=0;for(const t of W){x+=t.r*Math.sin(t.y*Math.PI/180);y+=t.r*Math.cos(t.y*Math.PI/180)}
const R=S.filter(t=>t.mm>=.2);
const o={gun,durum:h,enYuksek:Math.round(Math.max(...S.map(t=>t.c))),enDusuk:Math.round(Math.min(...S.map(t=>t.c))),
ruzgar:{hiz:Math.round(en.r),saat:en.s,yon:Math.round(en.y)},yagis:{mm:+mm.toFixed(1),ilk:R[0]?R[0].s:null,son:R.length?R[R.length-1].s+1:null},
dilim:[['Sabah',9],['Öğle',13],['Akşam',18],['Gece',22]].map(([ad,s])=>{const t=S.find(t=>t.s===s);return {ad,s,c:Math.round(t.c),tur:tur(t),gece:/_night/.test(t.n)||s>=18||s<6}})};
fs.writeFileSync(process.argv[3],JSON.stringify(o,null,1));console.log(JSON.stringify(o));
