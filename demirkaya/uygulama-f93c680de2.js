'use strict';
{
const KAT=[['vida','Vida ve somun'],['plaket','Plaket'],['vantuz','Vantuz ve ped'],['elaleti','El aletleri'],['yedek','Yedek parça'],['makine','Makinalar'],['olcum','Ölçüm aletleri'],['gunes','Güneş camı ve klips'],['temizlik','Temizlik'],['ip','İp ve askı'],['kilif','Kılıf ve kutu'],['numune','Numune çantası']];
const ONDE={plaket:['DPV14-15','ORV-003','DPG12-17'],vantuz:['DVP-303','DVM-325','DVP-305'],elaleti:['DT-254','DP-304','DT-258'],yedek:['DS-012','DM-400','DM-473'],makine:['DMK-5005','DMK-5026','DMK-5006'],olcum:['DMK-5020','DMK-5018','DM-413'],temizlik:['DTS-056','PNY-1250','DM-483'],ip:['DKL-217','DKL-214','DKL-215'],kilif:['DKL-130','DKL-102','DKL-109'],numune:['NUMUNE-6','NUMUNE-5','NUMUNE-1'],vida:['DV-104','DV-177','DV-157'],gunes:['CRR-6014','CRM-5018','FM-9005']};
/* Mağaza açılışı için örnek seçim: [başlık, kodlar] */
const ACILIS=[['Ölçüm',['JD-2600A','DMK-5018','DMK-5024','DM-446','DMK-5020','DMK-5021','DM-462']],['Atölye makinaları',['DMK-5005','DMK-5006','DMK-5010','DMK-5017','DMK-5007','DMK-5022']],['El aletleri',['DP-205','DP-208','DP-216','DP-213','DP-220','DP-218','DT-267','DC-3010','DT-268','DM-480']],['Küçük parça ve sarf',['DV-102','DV-104','DV-152','DV-175','DPV14-13','DPG14-13','ORV-003','DMS-006','DMS-011','BNC-1695','DM-467']],['Mağaza ve müşteri',['DTS-056','BNC-1518','DKL-101','DKL-105','DKL-200','DFE-332','DM-464','DM-447']]];
const MARKA=['Essilor','Weco','Briot','Nidek','Huvitz','Takubomatic','Optiker','MEI','Mr. Blue'];
const $=s=>document.querySelector(s),ek=$('#ekran'),dt=$('#detay');
const bitis=s=>s.replace(/(\d) x (?=\d)/g,'$1\u00a0x\u00a0').replace(/(\d) (?=mm\b)/g,'$1\u00a0').replace(/([A-Z])-(?=\d)/g,'$1\u2060-\u2060');
/* yayında dosya adları içeriğe bağlı olur; adres çizelgesi sayfadan gelir */
const yer=a=>(window.DMK_YER||{})[a]||a;
const kac=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const oku=(k,v)=>{try{return JSON.parse(localStorage.getItem('dmk-'+k))??v}catch{return v}},yaz=(k,v)=>{try{localStorage.setItem('dmk-'+k,JSON.stringify(v))}catch{}};
let V,KOD,liste=oku('liste',{}),kisi=oku('kisi',{}),pxmm=oku('pxmm',0),taban='ana',sec={},soru='',bulv={c:1.4,b:5,t:''},bulp={t:'',s:'',m:''},bulm='',ayarAcik=false;
if(!liste||typeof liste!=='object'||Array.isArray(liste))liste={};
const sade=s=>s.toLocaleLowerCase('tr').replace(/ı/g,'i').replace(/ş/g,'s').replace(/ğ/g,'g').replace(/ç/g,'c').replace(/ö/g,'o').replace(/ü/g,'u').replace(/â/g,'a').replace(/(\d),(\d)/g,'$1.$2').replace(/makine/g,'makina');
const numune=u=>u.c==='numune',kodu=u=>numune(u)?'Katalogda kodu yok':u.k,yol=u=>'#urun-'+u.k.toLowerCase();
const gorsel=u=>{if(u.r)return camResmi(u);if(u.v||u.n)return vidaResmi(u);const [n,r]=V.atlas[u.c],x=u.i%n,y=Math.floor(u.i/n);return `<span class="gor" role="img" aria-label="${kac(u.a)}" style="background-image:url(${yer(`g-${u.c}.webp`)});background-size:${n*100}% ${r*100}%;background-position:${n>1?x/(n-1)*100:0}% ${r>1?y/(r-1)*100:0}%"></span>`};
const dugme=u=>`<button data-ekle="${kac(u.k)}" class="${liste[u.k]?'var':''}">${liste[u.k]?'Listende':'Listeye ekle'}</button>`;
const kart=u=>`<article class="ur"><a href="${yol(u)}">${gorsel(u)}<span class="ad">${kac(bitis(u.a))}</span><span class="kod">${kac(kodu(u))}</span></a>${dugme(u)}</article>`;
const izgara=(L,ad)=>{const n=sec['n'+ad]||24;return L.length?`<div class="urunler">${L.slice(0,n).map(kart).join('')}</div>${L.length>n?`<button class="dug ikinci" data-daha="${ad}">${L.length-n} ürün daha göster</button>`:''}`:'<p class="bos">Bu seçime uyan ürün katalogda yok. Bir seçimi kaldırıp yeniden dene.</p>'};
const cip=(g,v,m,se)=>`<button class="cip" data-sec="${g}" data-v="${kac(v)}" aria-pressed="${se===v}">${kac(m)}</button>`;
const bildir=m=>{const b=$('#bildir');b.textContent=m;b.classList.add('gor2');clearTimeout(bildir.z);bildir.z=setTimeout(()=>b.classList.remove('gor2'),2600)};
function say(){const n=Object.keys(liste).length;document.querySelectorAll('[data-sayi]').forEach(e=>{e.textContent=n;e.dataset.sayi=n})}
function saat(){
  const p=Object.fromEntries(new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Istanbul',weekday:'short',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).map(x=>[x.type,x.value])),d=p.hour*60+ +p.minute,g=p.weekday,son=g==='Sun'?0:g==='Sat'?960:1080;
  return d>=480&&d<son?[1,`Çalışma saatleri içinde, ${son/60}.00'ye kadar`.replace("18.00'ye","18.00'e").replace("16.00'ye","16.00'ya")]:[0,'Şu an çalışma saatleri dışında'];
}
const durum=()=>{const [a,m]=saat();return `<span class="durum ${a?'ac':''}">${m}</span>`};
const E={};
E.ana=()=>`<section class="kahraman"><div class="ic"><h1>Hangi parça lazım?</h1><p>${V.urunler.length} ürün, ${KAT.length} çekmece. Kodunu, adını ya da ölçüsünü yaz.</p>
<form class="ara" data-ara role="search"><input id="ara" type="search" autocomplete="off" enterkeyhint="search" placeholder="DV-104, plaket, 1,4 x 5" aria-label="Ürün ara" value="${kac(soru)}"><button>Ara</button></form>
<div class="hizli"><a href="#bul-vida">Vidayı ölçüyle bul</a><a href="#bul-plaket">Plaket bul</a><a href="#bul-makina">Makinana göre bul</a></div></div></section>
<section class="dolap" aria-label="Ürün çekmeceleri"><div class="ic cek">${KAT.map(([k,a])=>`<a href="#kat-${k}" data-cek><span class="tepsi" aria-hidden="true">${ONDE[k].map(x=>gorsel(KOD[x])).join('')}</span><span class="on"><span class="etk">${a}<small>${V.urunler.filter(u=>u.c===k).length} ürün</small></span></span></a>`).join('')}</div></section>
<section class="serit"><div class="ic iki"><div class="yil">1965</div><div><h2>60 yılı aşkın süredir aynı meslek</h2><p>Göz-San'daki gözlük imalathanesinden bugünkü Demirkaya Optik'e, iş babadan oğula geçti. Bir vida için de bir fokometre için de arayabileceğin yer Sirkeci'de.</p><p style="margin-top:14px">${durum()}</p><a class="dug" href="#firma">Firmayı tanı</a></div></div></section>
<section class="serit" style="background:#fff"><div class="ic"><h2>Optik mağaza mı açıyorsun?</h2><p style="max-width:60ch">Ölçümden sarf malzemesine, ilk gün gerekenleri beş başlıkta topladık. İstemediğini çıkar, kalanı tek seferde listene ekle.</p><a class="dug" href="#acilis">Açılış listesine bak</a></div></section>`;
E.kat=k=>{const a=KAT.find(x=>x[0]===k);if(!a)return E.ana();const T=V.urunler.filter(u=>u.c===k),G=[...new Set(T.map(u=>u.g).filter(Boolean))],s=G.includes(sec[k])?sec[k]:'';
  const L=s?T.filter(u=>u.g===s):T;
  return `<section class="sayfa"><div class="ic"><a class="geri" href="#ana">‹ Dolap</a><h1>${a[1]}</h1>
${k==='vida'?`<a class="bant" href="#bul-vida">${vidaResmi(KOD['DV-105']).replace('class="gor"','')}<span>Elindeki vidayı ölçüsüne göre bul, ekranda gerçek boyda karşılaştır</span></a>`:k==='plaket'?'<a class="bant" href="#bul-plaket">Takılış ve biçime göre plaket bul</a>':k==='vantuz'?'<a class="bant" href="#bul-makina">Makinanın markasına göre vantuz bul</a>':''}
${G.length>1?`<div class="cipler">${cip(k,'',`Hepsi (${T.length})`,s)}${G.map(g=>cip(k,g,g,s)).join('')}</div>`:'<div style="height:14px"></div>'}
${izgara(L,k)}${k==='gunes'&&s!=='Polarize klips'?'<p class="not" style="margin-top:16px">Cam renkleri katalogdaki renk adına göre temsilî çizildi.</p>':k==='vida'?'<p class="not" style="margin-top:16px">Çizimler katalog ölçüleriyle oranlı, başlık biçimleri temsilîdir.</p>':''}</div></section>`};
E.ara=()=>{const L=ara(soru);return `<section class="sayfa"><div class="ic"><a class="geri" href="#ana">‹ Dolap</a><h1>Arama</h1><form class="ara" data-ara role="search" style="box-shadow:inset 0 0 0 1.5px var(--t);margin-top:12px"><input id="ara" type="search" autocomplete="off" enterkeyhint="search" aria-label="Ürün ara" value="${kac(soru)}"><button>Ara</button></form>
${L.length?`<p class="not" style="margin:14px 0 8px">${L.length} ürün bulundu.</p>${izgara(L,'ara')}`:`<p class="bos">${soru?`“${kac(soru)}” katalogda çıkmadı. Kodun bir kısmını ya da parçanın adını dene.`:'Aramak için bir kod, ad ya da ölçü yaz.'}</p><div class="cipler sar">${KAT.map(([k,a])=>`<a class="cip" style="display:inline-flex;align-items:center;text-decoration:none" href="#kat-${k}">${a}</a>`).join('')}</div>`}</div></section>`};
const ES={burunluk:'plaket',sap:'sap',bez:'bez',fokometre:'fokometre',pupilmetre:'pupilametre',tornavida:'tornavida',askilik:'aski',zincir:'zincir'};
function ara(q){
  const t=sade(q).replace(/[x×*]/g,' ').replace(/\bmm\b/g,' ').split(/[\s\/]+/).filter(Boolean).map(w=>ES[w]||w);if(!t.length)return[];
  const duz=sade(q).replace(/[^a-z0-9]/g,'');
  return V.urunler.map(u=>{const kd=sade(u.k).replace(/[^a-z0-9]/g,'');let p=0;if(!numune(u)){if(kd===duz)p=100;else if(duz.length>2&&kd.startsWith(duz))p=60;else if(duz.length>2&&kd.includes(duz))p=40}
    const ol=u.v||u.n||[];if(!p&&t.every(w=>/^\d+(\.\d+)?$/.test(w)?ol.includes(+w)||u.ara.split(/[^a-z0-9.]+/).includes(w):u.ara.includes(w)))p=20-(u.ara.startsWith(t[0])?0:3);return[p,u]}).filter(x=>x[0]>0).sort((a,b)=>b[0]-a[0]).map(x=>x[1]);
}
const sekme=a=>`<div class="sekme">${[['vida','Vida'],['plaket','Plaket'],['makina','Makina markası']].map(([k,m])=>`<a href="#bul-${k}" ${k===a?'aria-current="page"':''}>${m}</a>`).join('')}</div>`;
const VT=['Blok vidası','Büyük tepeli blok vidası','Faset vidası','Kılavuz vida','Plaket vidası','Diğer vida'];
function vidaBul(){const L=V.urunler.filter(u=>u.v&&u.v[0]===bulv.c&&(!bulv.t||u.g===bulv.t)),y=L.map(u=>[Math.abs(u.v[1]-bulv.b),u]).sort((a,b)=>a[0]-b[0]);return{tam:y.filter(x=>x[0]<.01).map(x=>x[1]),yakin:y.filter(x=>x[0]>=.01&&x[0]<=1.01).map(x=>x[1])}}
function vidaSonuc(){
  const {tam,yakin}=vidaBul(),o=tam[0]||{a:'Vida',v:[bulv.c,bulv.b,bulv.t==='Büyük tepeli blok vidası'?2.5:2]},pm=pxmm||96/25.4;
  return [`${vidaOlculu(o,'#fff')}<div class="gercek"><div><p style="margin-bottom:8px">${pxmm?'Gerçek boyu':'Yaklaşık gerçek boyu'}</p>${vidaGercek(o,pm)}</div><button data-ayar>${pxmm?'Ekran ayarını yenile':'Ekranımı ayarla'}</button></div>${ayarAcik?ayar():''}`,
  `<h2>${tam.length?`Bu ölçüde ${tam.length} vida`:'Tam bu ölçüde vida yok'}</h2>${tam.length?`<div class="urunler">${tam.map(kart).join('')}</div>`:''}${yakin.length?`<h3 style="margin:22px 0 6px">En yakın boylar</h3><div class="urunler">${yakin.slice(0,10).map(kart).join('')}</div>`:tam.length?'':'<p class="bos">Çapı ya da türü değiştirip yeniden dene.</p>'}`];
}
const ayar=()=>{const pm=pxmm||96/25.4;return `<div style="border-top:1px solid #ffffff33;margin-top:10px;padding-top:10px"><p>Bir banka ya da kimlik kartını dik tutup ekrana koy. Çerçeve kartın enine oturana kadar kaydır.</p><div class="kart" id="kartc" style="width:${(53.98*pm).toFixed(1)}px;height:110px;max-width:none">Kartın kısa kenarı</div><input type="range" id="ayar" min="2.6" max="7.6" step="0.01" value="${pm}" aria-label="Kart genişliği"><button data-ayartamam>Oturdu, kaydet</button></div>`};
E.bul=k=>{
  const bas=`<section class="sayfa"><div class="ic"><a class="geri" href="#ana">‹ Dolap</a><h1>Elindeki parçayı bul</h1>${sekme(k)}`;
  if(k==='plaket'){
    const P=V.urunler.filter(u=>u.c==='plaket').map(u=>{const a=u.a.toLocaleLowerCase('tr');return[u,/yapışkan/.test(a)?'Yapışkan':/vidalı|sarı metal|gümüş metal/.test(a)?'Vidalı':/geçme/.test(a)?'Geçme':'Özel',/köprülü/.test(a)?'Köprülü':/ortopedik/.test(a)?'Ortopedik':/damla/.test(a)?'Damla':/oval/.test(a)?'Oval':/yuvarlak/.test(a)?'Yuvarlak':/taraflı/.test(a)?'Taraflı':'Özel',/silikon/.test(a)?'Silikon':/pvc/.test(a)?'PVC':'']});
    const L=P.filter(p=>(!bulp.t||p[1]===bulp.t)&&(!bulp.s||p[2]===bulp.s)&&(!bulp.m||p[3]===bulp.m)).map(p=>p[0]);
    const g=(ad,n,o)=>`<fieldset><legend>${ad}</legend><div class="cipler sar">${cip('p'+n,'','Hepsi',bulp[n])}${o.map(x=>cip('p'+n,x,x,bulp[n])).join('')}</div></fieldset>`;
    return bas+`<div>${g('Çerçeveye nasıl takılıyor?','t',['Vidalı','Geçme','Yapışkan','Özel'])}${g('Biçimi','s',['Damla','Oval','Yuvarlak','Taraflı','Ortopedik','Köprülü','Özel'])}${g('Malzemesi','m',['Silikon','PVC'])}</div><h2 style="margin:8px 0">${L.length} plaket</h2>${izgara(L,'plk')}</div></section>`}
  if(k==='makina'){
    const L=bulm?V.urunler.filter(u=>u.a.includes(bulm)||(bulm==='Mr. Blue'&&/Mr\. ?Blue/.test(u.a))):[];
    return bas+`<fieldset><legend>Makinan hangi marka?</legend><div class="cipler sar">${MARKA.map(x=>cip('mk',x,x,bulm)).join('')}</div></fieldset>${bulm?`<h2 style="margin:8px 0">${kac(bulm)} için ${L.length} ürün</h2>${izgara(L,'mrk')}`:'<p class="bos">Markayı seç; katalogda adı o markayla geçen vantuz, matkap ucu, ped ve kayışlar gelsin.</p>'}</div></section>`}
  const [s,r]=vidaSonuc();
  return bas+`<div class="tez"><div class="sahne" id="vs">${s}</div><div><fieldset><legend>Çap</legend><div class="cipler sar">${[1,1.2,1.4,1.6].map(c=>cip('vc',String(c),sayi(c)+' mm',String(bulv.c))).join('')}</div></fieldset>
<label class="lbl" for="boy"><span>Boy</span><output id="boyo">${sayi(bulv.b)} mm</output></label><input id="boy" type="range" min="1.5" max="8.5" step="0.5" value="${bulv.b}">
<fieldset style="margin-top:10px"><legend>Türü</legend><div class="cipler sar">${cip('vt','','Hepsi',bulv.t)}${VT.map(t=>cip('vt',t,t,bulv.t)).join('')}</div></fieldset></div></div><div id="vr" style="margin-top:22px">${r}</div></div></section>`;
};
function mesaj(){const L=Object.entries(liste).filter(([k])=>KOD[k]),im=[kisi.ad,kisi.magaza,kisi.sehir].filter(Boolean).join(', ');
  return `Merhaba${im?', ben '+im:''}.\nŞu ürünler için fiyat ve stok bilgisi rica ederim:\n\n${L.map(([k,n],i)=>`${i+1}. ${numune(KOD[k])?'':k+' '}${KOD[k].a}, ${n} adet`).join('\n')}${kisi.not?`\n\nNot: ${kisi.not}`:''}`}
E.liste=()=>{const L=Object.entries(liste).filter(([k])=>KOD[k]);
  if(!L.length)return `<section class="sayfa"><div class="ic"><h1>Listem</h1><p class="not">Listen boş. Çekmecelerden ürün ekledikçe burada toplanır, sonra tek mesajla fiyat ve stok sorarsın.</p><div class="dugler"><a class="dug" href="#ana">Dolaba git</a><a class="dug ikinci" href="#acilis">Açılış listesine bak</a></div></div></section>`;
  return `<section class="sayfa"><div class="ic"><h1>Listem</h1><div class="tez" style="margin-top:6px"><div><ul class="lst">${L.map(([k,n])=>{const u=KOD[k];return `<li><a href="${yol(u)}" tabindex="-1" aria-hidden="true">${gorsel(u)}</a><div><b style="font-weight:500">${kac(u.a)}</b><div style="color:var(--g);font-size:14px">${kac(kodu(u))}</div></div><div class="alt2">${adet(k,n)}<button class="sil" data-sil="${kac(k)}">Çıkar</button></div></li>`}).join('')}</ul><button class="sil" data-bosalt style="color:var(--g);min-height:44px;text-decoration:underline">Listeyi boşalt</button></div>
<div><h2>Talebini hazırla</h2><div class="alan">${[['ad','Adın','name'],['magaza','Mağazan','organization'],['sehir','Şehir','address-level2']].map(([k,m,o])=>`<label${k==='sehir'?' class="tam"':''}>${m}<input id="k-${k}" data-kisi="${k}" autocomplete="${o}" value="${kac(kisi[k]||'')}"></label>`).join('')}<label class="tam">Not<textarea id="k-not" data-kisi="not" rows="2">${kac(kisi.not||'')}</textarea></label></div>
<h3 style="margin-top:20px">Gidecek mesaj</h3><div class="mesaj" id="msj">${kac(mesaj())}</div><div class="dugler"><button class="dug" data-gonder>WhatsApp'tan gönder</button><button class="dug ikinci" data-kopya>Metni kopyala</button></div><p id="gon" class="not" style="color:var(--g);margin-top:10px" role="status"></p></div></div></div></section>`};
const adet=(k,n)=>`<span class="adet"><button data-ad="-1" data-k="${kac(k)}" aria-label="Azalt">−</button><input inputmode="numeric" data-adet="${kac(k)}" id="a-${kac(k)}" value="${n}" aria-label="Adet"><button data-ad="1" data-k="${kac(k)}" aria-label="Artır">+</button></span>`;
let isaret=oku('acilis',null)||Object.fromEntries(ACILIS.flatMap(a=>a[1]).map(k=>[k,1])),acikA=new Set(['Ölçüm']);
const isSay=()=>ACILIS.flatMap(a=>a[1]).filter(k=>isaret[k]).length;
E.acilis=()=>`<section class="sayfa"><div class="ic"><a class="geri" href="#ana">‹ Dolap</a><h1>Mağaza açılış listesi</h1><p class="not">Örnek bir başlangıç seçimi. Başlığa dokun, istemediğinin işaretini kaldır. Son listeyi Demirkaya ile birlikte netleştirirsin.</p>
<div class="aclar">${ACILIS.map(([a,L])=>`<details data-ac="${a}" ${acikA.has(a)?'open':''}><summary>${a}<small data-say="${a}">${L.filter(k=>isaret[k]).length} / ${L.length}</small></summary>${L.map(k=>`<label><input type="checkbox" id="i-${kac(k)}" data-is="${kac(k)}" ${isaret[k]?'checked':''}>${gorsel(KOD[k])}<span>${kac(bitis(KOD[k].a))}<small>${kac(kodu(KOD[k]))}</small></span></label>`).join('')}</details>`).join('')}</div>
<div class="yapis"><button class="dug" data-hepsi>Seçili ${isSay()} ürünü listeme ekle</button></div></div></section>`;
E.firma=()=>{const g=V.urunler.filter(u=>u.o&&u.o.includes('2 yıl garanti')).length;return `<section class="sayfa" style="padding-bottom:34px;min-height:0"><div class="ic"><h1>Babadan oğula, usta-çırak</h1><ol class="zaman">
<li><b>1965</b>Şaban Demirkaya, Göz-San adıyla gözlük imalathanesini kurdu.</li><li><b>1990</b>Atilla Demirkaya ile Demirkaya Optik İthalat ve İhracat Ltd. Şti. çerçeve ve güneş gözlüğü üretimine başladı.</li><li><b>2008</b>Optik makina, yedek parça, atölye malzemesi ve el aletlerinin ithalatçısı ve tedarikçisi oldu.</li><li><b>Bugün</b>Sirkeci'deki merkez ve Topçular'daki atölyeyle optik mağazalara çalışıyor.</li></ol></div></section>
<section class="serit"><div class="ic"><h2>Firmaya ulaş</h2><p>${durum()}</p><div class="bilgi"><dl><div><dt>Telefon</dt><dd>0212 511 54 76<br>0850 888 54 76</dd></div><div><dt>WhatsApp</dt><dd>0553 911 54 76</dd></div><div><dt>E-posta</dt><dd>bilgi@demirkayaoptik.com</dd></div></dl><dl><div><dt>Sirkeci merkez</dt><dd>Hobyar Mah. Yalıköşkü Cad. No: 18, Mühürdarzade Han Kat 3, No: 309-313, Fatih, İstanbul</dd></div><div><dt>Atölye</dt><dd>Topçular Mah. Topçular Karakol Sok. No: 18, Eyüpsultan, İstanbul</dd></div><div><dt>Çalışma saatleri</dt><dd>Hafta içi 08.00-18.00<br>Cumartesi 08.00-16.00, pazar kapalı</dd></div></dl></div></div></section>
<section class="serit" style="background:#fff"><div class="ic"><h2>Ürünün arkasında</h2><p style="max-width:60ch">Katalogdaki makina ve ölçüm aletlerinden ${g} üründe 2 yıl garanti yazıyor. Zebra okuyucularda süre modele göre 3 ya da 5 yıl. Garanti, ürünün kendi sayfasında görünür.</p><a class="dug" href="#kat-makine">Makinalara bak</a></div></section>`};
function urunAc(u){
  const b=[];if(u.v){if(u.v[0])b.push(['Çap',u.v[0]],['Boy',u.v[1]]);if(u.v[2])b.push(['Kafa',u.v[2]])}if(u.n&&u.n[0])b.push(['İç çap',u.n[0]],['Dış çap',u.n[1]]);
  const n=liste[u.k]||1;
  dt.innerHTML=`<div class="dt cift"><button class="kapat" data-kapat aria-label="Kapat">×</button><div class="buyuk">${u.v&&u.v[0]?vidaOlculu(u,'#07545b'):gorsel(u)}</div><div><h2 id="d-ad">${kac(bitis(u.a))}</h2><p style="color:var(--g)">${kac(kodu(u))}</p>${b.length?`<div class="olcu">${b.map(([a,v])=>`<span>${a}<b>${sayi(v)} mm</b></span>`).join('')}</div>`:''}${u.o?`<ul>${u.o.map(o=>`<li>${kac(o)}</li>`).join('')}</ul>`:''}<div class="ekle">${adet(u.k,n).replaceAll('id="a-','id="d-')}<button class="dug${liste[u.k]?' tamam':''}" data-detayekle="${kac(u.k)}">${liste[u.k]?'Listende, adedi güncelle':'Listeye ekle'}</button></div><p style="color:var(--g);font-size:14px;margin-top:14px">2019-2020 kataloğu, sayfa ${u.s}</p></div></div>`;
  if(!dt.open)dt.showModal();dt.scrollTop=0;
}
function ciz(k,koru){
  const y=scrollY,[a,...b]=k.split('-'),f=E[a]?a:'ana';taban=E[a]?k:'ana';
  ek.innerHTML=E[f](b.join('-'));
  const akt={ana:'#ana',kat:'#ana',ara:'#ana',bul:'#bul-vida',liste:'#liste',acilis:'#acilis',firma:'#firma'}[f];
  document.querySelectorAll('.menu a,.alt a').forEach(e=>e.getAttribute('href')===akt?e.setAttribute('aria-current','page'):e.removeAttribute('aria-current'));
  if(koru)scrollTo(0,y);else scrollTo(0,0);say();
}
let ilk=true;
function yol_(){
  const h=decodeURIComponent(location.hash.slice(1)).toLowerCase()||'ana';
  if(h.startsWith('urun-')){const u=V.urunler.find(u=>u.k.toLowerCase()===h.slice(5));if(u){if(ilk)ciz('kat-'+u.c);ilk=false;urunAc(u);return}}
  if(dt.open)dt.close();
  if(h!==taban||ilk){ciz(h);if(!ilk)ek.focus({preventScroll:true})}ilk=false;
}
const git=h=>{if(location.hash==='#'+h)ciz(h);else location.hash=h};
function koy(k,n){n=Math.max(0,Math.min(99999,Math.round(+n)||0));if(n)liste[k]=n;else delete liste[k];yaz('liste',liste);say()}
dt.addEventListener('close',()=>{if(location.hash.startsWith('#urun-'))location.hash=taban;const y=scrollY;if(taban==='liste')ciz('liste',1);else tazele();scrollTo(0,y)});
dt.addEventListener('click',e=>{if(e.target===dt)dt.close()});
const tazele=()=>ek.querySelectorAll('[data-ekle]').forEach(b=>{const v=!!liste[b.dataset.ekle];b.classList.toggle('var',v);b.textContent=v?'Listende':'Listeye ekle'});
const vidaYenile=()=>{const [s,r]=vidaSonuc();$('#vs').innerHTML=s;$('#vr').innerHTML=r};
document.addEventListener('click',async e=>{
  const c=e.target.closest('a[data-cek]');if(c&&!matchMedia('(prefers-reduced-motion:reduce)').matches&&!e.metaKey&&!e.ctrlKey){e.preventDefault();c.classList.add('acik');setTimeout(()=>{location.hash=c.hash},170);return}
  const b=e.target.closest('button');if(!b)return;const d=b.dataset;
  if(d.ekle){const v=liste[d.ekle];koy(d.ekle,v?0:1);tazele();bildir(v?'Listeden çıkarıldı':'Listene eklendi')}
  else if(d.sec!==undefined){const g=d.sec,v=d.v;if(g==='vc'){bulv.c=+v}else if(g==='vt'){bulv.t=v}else if(g[0]==='p'&&g.length===2){bulp[g[1]]=v;sec.nplk=0}else if(g==='mk'){bulm=v;sec.nmrk=0}else{sec[g]=v;sec['n'+g]=0}
    const x=b.parentElement.scrollLeft;ciz(taban,1);const y=[...ek.querySelectorAll(`[data-sec="${g}"]`)].find(q=>q.dataset.v===v);if(y){y.parentElement.scrollLeft=x;y.focus({preventScroll:true})}}
  else if(d.daha){sec['n'+d.daha]=(sec['n'+d.daha]||24)+24;ciz(taban,1)}
  else if(d.kapat!==undefined)dt.close();
  else if(d.ad){const i=b.parentElement.querySelector('input'),n=Math.max(1,(+i.value||1)+ +d.ad);i.value=n;if(i.id.startsWith('a-')){koy(d.k,n);$('#msj').textContent=mesaj()}}
  else if(d.detayekle){const k=d.detayekle,v=liste[k];koy(k,Math.max(1,+dt.querySelector('[data-adet]').value||1));dt.close();bildir(v?'Adet güncellendi':'Listene eklendi')}
  else if(d.sil){koy(d.sil,0);ciz('liste',1)}
  else if(d.bosalt!==undefined){const eski=liste;liste={};yaz('liste',liste);ciz('liste');const p=document.createElement('button');p.className='dug ikinci';p.textContent='Geri al';p.onclick=()=>{liste=eski;yaz('liste',liste);ciz('liste')};ek.querySelector('.dugler').append(p)}
  else if(d.gonder!==undefined)$('#gon').textContent="Bu bir demo, mesaj gönderilmedi. Gerçek sitede bu metin Demirkaya'nın WhatsApp hattına hazır gider.";
  else if(d.kopya!==undefined){try{await navigator.clipboard.writeText(mesaj());bildir('Metin kopyalandı')}catch{const r=document.createRange();r.selectNodeContents($('#msj'));const s=getSelection();s.removeAllRanges();s.addRange(r);bildir('Metin seçildi, kopyalayabilirsin')}}
  else if(d.hepsi!==undefined){const L=ACILIS.flatMap(a=>a[1]).filter(k=>isaret[k]);L.forEach(k=>{if(!liste[k])liste[k]=1});yaz('liste',liste);bildir(L.length+' ürün listende');git('liste')}
  else if(d.ayar!==undefined){ayarAcik=!ayarAcik;vidaYenile()}
  else if(d.ayartamam!==undefined){pxmm=+$('#ayar').value;yaz('pxmm',pxmm);ayarAcik=false;vidaYenile();bildir('Ekran ayarı kaydedildi')}
});
document.addEventListener('input',e=>{const t=e.target,d=t.dataset;
  if(t.id==='boy'){bulv.b=+t.value;$('#boyo').textContent=sayi(bulv.b)+' mm';vidaYenile()}
  else if(t.id==='ayar'){$('#kartc').style.width=53.98*t.value+'px'}
  else if(d.kisi){kisi[d.kisi]=t.value;yaz('kisi',kisi);$('#msj').textContent=mesaj()}
  else if(d.adet&&t.id.startsWith('a-')){if(+t.value>0){koy(d.adet,t.value);$('#msj').textContent=mesaj()}}
  else if(d.is){if(t.checked)isaret[d.is]=1;else delete isaret[d.is];yaz('acilis',isaret);const a=ACILIS.find(a=>a[1].includes(d.is));ek.querySelector(`[data-say="${a[0]}"]`).textContent=a[1].filter(k=>isaret[k]).length+' / '+a[1].length;const h=ek.querySelector('[data-hepsi]');h.textContent=`Seçili ${isSay()} ürünü listeme ekle`;h.disabled=!isSay()}
});
document.addEventListener('change',e=>{const t=e.target;if(t.dataset.adet&&!(+t.value>0))t.value=liste[t.dataset.adet]||1});
document.addEventListener('toggle',e=>{if(e.target.dataset?.ac)acikA[e.target.open?'add':'delete'](e.target.dataset.ac)},true);
document.addEventListener('submit',e=>{e.preventDefault();if(e.target.dataset.ara!==undefined){soru=$('#ara').value.trim();sec.nara=0;git('ara')}});
addEventListener('hashchange',yol_);
fetch(yer('veri.json')).then(r=>{if(!r.ok)throw 0;return r.json()}).then(v=>{V=v;KOD=Object.fromEntries(v.urunler.map(u=>[u.k,u]));const ka=Object.fromEntries(KAT);v.urunler.forEach(u=>u.ara=sade([u.a,u.k,u.g||'',ka[u.c]].join(' ')));yol_()}).catch(()=>{ek.innerHTML='<p class="yukle">Katalog yüklenemedi. Sayfayı yenileyip yeniden dene.</p>'});
}
