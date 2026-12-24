/* Android test ekibi başvurusu: kaynak/android-test/ekle.py üretir, elle değiştirme */
(function(){
 var A={"form":"https://docs.google.com/forms/d/e/1FAIpQLSfm3qMstBYtWNj5fTvBfYY-Aoai2AePImzxY1T0MQmMTUSoYQ/formResponse","giris":{"eposta":"entry.401649080","meslek":"entry.1705182810","ulke":"entry.853606318","cihaz":"entry.391624675","model":"entry.1591395217","dil":"entry.1872461486","kanal":"entry.1155071069"},"grup":"https://groups.google.com/g/vizus-android-test","play":"https://play.google.com/apps/testing/com.gulumser.vizus","acik":true},UL='AF AL DZ AD AO AG AR AM AU AT AZ BS BH BD BB BY BE BZ BJ BT BO BA BW BR BN BG BF BI KH CM CA CV CF TD CL CN CO KM CG CD CR CI HR CU CY CZ DK DJ DM DO EC EG SV GQ ER EE SZ ET FJ FI FR GA GM GE DE GH GR GD GT GN GW GY HT HN HK HU IS IN ID IR IQ IE IL IT JM JP JO KZ KE KI KP KR KW KG LA LV LB LS LR LY LI LT LU MO MG MW MY MV ML MT MH MR MU MX FM MD MC MN ME MA MZ MM NA NR NP NL NZ NI NE NG MK NO OM PK PW PS PA PG PY PE PH PL PT QA RO RU RW KN LC VC WS SM ST SA SN RS SC SL SG SK SI SB SO ZA SS ES LK SD SR SE CH SY TW TJ TZ TH TL TG TO TT TN TR TM TV UG UA AE GB US UY UZ VU VE VN YE ZM ZW XK'.split(' ');
 var k=document.getElementById('android'),ua=navigator.userAgent,gel=document.referrer; /* başvurunun geldiği yer: ?k=reels, yoksa hangi uygulamadan açıldığı */
 var kanal=(/[?&]k=([a-z0-9]{1,20})(?:&|$)/.exec(location.search)||[])[1]||(/Instagram/.test(ua)||/\/\/[^/]*instagram\.com/.test(gel)?'instagram':/FBA[NV]/.test(ua)||/\/\/[^/]*facebook\.com/.test(gel)?'facebook':'site');
 if(!k||k.dataset.at)return;k.dataset.at='1';
 var dil=(document.documentElement.lang||'tr').slice(0,2),f=k.querySelector('form'),u=f.elements.ulke,ad=null,tr=null;
 try{ad=new Intl.DisplayNames([dil],{type:'region'});tr=new Intl.DisplayNames(['tr'],{type:'region'});}catch(e){}
 UL.map(function(c){return [c,ad?ad.of(c):c];}).sort(function(a,b){return a[1].localeCompare(b[1],dil);}).forEach(function(c){var o=document.createElement('option');o.value=c[0];o.textContent=c[1];u.appendChild(o);});
 var h=k.querySelector('.at-hata'),t=k.querySelector('.at-tamam');
 function tamam(){f.hidden=true;k.querySelector('.at-ad').hidden=true;t.hidden=false;t.querySelector('[data-at=grup]').href=A.grup||'#android';t.querySelector('[data-at=play]').href=A.play;if(!A.acik){var on=t.querySelector('[data-on]');on.textContent=on.dataset.on;t.querySelector('ol').hidden=true;t.querySelector('[data-at=play]').hidden=true;}t.focus({preventScroll:true});t.scrollIntoView({block:'center'});}
 f.addEventListener('input',function(e){e.target.removeAttribute('aria-invalid');h.textContent='';});
 f.addEventListener('submit',function(e){e.preventDefault();
  var g=[].filter.call(f.elements,function(i){return i.name&&i.type!=='submit';}),ilk=null;
  g.forEach(function(i){i.value=i.tagName==='INPUT'?i.value.trim():i.value;var y=i.name==='eposta'?/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(i.value):!i.required||i.value;if(!y){i.setAttribute('aria-invalid','true');ilk=ilk||i;}});
  if(ilk){h.textContent=h.dataset.ha;ilk.focus();return;}
  if(f.elements.site.value)return;
  if(!A.form){tamam();return;}
  var b=new URLSearchParams(),d=f.querySelector('button'),v={eposta:f.elements.eposta.value,meslek:f.elements.meslek.value,ulke:tr?tr.of(u.value):u.value,cihaz:f.elements.cihaz.value,model:f.elements.model.value,dil:dil,kanal:kanal};
  Object.keys(v).forEach(function(x){b.append(A.giris[x],v[x]);});d.disabled=true;
  fetch(A.form,{method:'POST',mode:'no-cors',body:b}).then(tamam).catch(function(){d.disabled=false;h.textContent=h.dataset.hg;});
 });
})();
