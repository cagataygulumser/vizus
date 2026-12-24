/* kaynak: kaynak/pro-kod/uret.py */
window.PK_AYAR={"izin":false,"form":"https://docs.google.com/forms/d/e/1FAIpQLSeoA9-37frfu7AYvzuXHx_ncQzh1xPKonNAtV6YhadymbO4xg/formResponse","giris":{"eposta":"entry.676305915","meslek":"entry.967197302","izin":"entry.2011844708","ad":"entry.1717654032","dil":"entry.1076313721","kanal":"entry.2061863810"}};
/* 7 gün PRO formu. AYAR.form boşken hiçbir yere veri gönderilmez (önizleme). Kod sayfada YAZMAZ; e-postayla gider. */
(function(){
 var A=window.PK_AYAR||{},k=document.querySelector('.pk');if(!k||k.dataset.hazir)return;k.dataset.hazir='1';
 var f=k.querySelector('form'),e=f.elements,h=k.querySelector('.pk-hata'),ad=k.querySelector('.pk-ad'),t=k.querySelector('.pk-tamam'),fs=f.querySelector('fieldset');
 var kanal=/^#([a-z0-9]{1,20})$/.exec(location.hash);
 if(e.izin)e.izin.checked=false;
 if(ad)e.izin.addEventListener('change',function(){ad.hidden=!e.izin.checked;if(e.izin.checked)e.ad.focus();else e.ad.value='';});
 f.addEventListener('input',function(){h.textContent='';[].forEach.call(f.querySelectorAll('[aria-invalid]'),function(i){i.removeAttribute('aria-invalid');});});
 k.querySelector('[data-ay]').addEventListener('click',function(){var d=k.querySelector('.pk-ay');d.open=true;});
 function hata(m,i,odak){h.textContent=h.dataset[m];i.setAttribute('aria-invalid','true');(odak||i).focus();}
 f.addEventListener('submit',function(o){o.preventDefault();
  var ep=e.eposta.value.trim(),me=f.querySelector('[name=meslek]:checked'),is=(ad?e.ad.value:'').trim().replace(/\s+/g,' ');
  if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(ep))return hata('eposta',e.eposta);
  if(!me)return hata('meslek',fs,f.querySelector('[name=meslek]'));
  if(ad&&e.izin.checked&&!/\S+ \S+/.test(is))return hata('ad',e.ad);
  if(e.site.value)return;
  function tamam(){f.hidden=true;k.querySelector('.pk-fb').hidden=true;t.querySelector('bdi').textContent=ep;t.hidden=false;t.focus({preventScroll:true});t.scrollIntoView({block:'center'});}
  if(!A.form){tamam();return;}
  var b=new URLSearchParams(),d=f.querySelector('button'),v={eposta:ep,meslek:me.value,izin:e.izin&&e.izin.checked?'Evet: '+f.querySelector('[data-izin]').textContent:'Hayır',ad:ad&&e.izin.checked?is:'',dil:(document.documentElement.lang||'tr').slice(0,2),kanal:kanal?kanal[1]:'site'};
  Object.keys(v).forEach(function(x){b.append(A.giris[x],v[x]);});d.disabled=true;
  fetch(A.form,{method:'POST',mode:'no-cors',body:b}).then(tamam).catch(function(){d.disabled=false;h.textContent=h.dataset.ag;});
 });
})();
