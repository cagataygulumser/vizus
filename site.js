// Dil tercihi: ilk ziyarette tarayıcı Türkçe değilse İngilizce sayfaya geçer; seçim hatırlanır.
(function () {
  var sakla = function (d) { try { localStorage.setItem('vizus-dil', d); } catch (e) {} };
  var oku = function () { try { return localStorage.getItem('vizus-dil'); } catch (e) { return null; } };
  document.querySelectorAll('a.dil').forEach(function (a) {
    a.addEventListener('click', function () { sakla(a.getAttribute('data-dil')); });
  });
  var sayfaDili = document.documentElement.lang;
  var secim = oku();
  if (!secim && sayfaDili === 'tr' && location.pathname === '/') {
    var tarayici = (navigator.language || 'tr').toLowerCase();
    if (tarayici.indexOf('tr') !== 0) { location.replace('/en/'); return; }
  }
  // Açılır başlıklar: aynı grupta biri açılınca diğerleri kapanır (kısa ekran).
  document.querySelectorAll('.kim-s, .icindekiler, .sss').forEach(function (kap) {
    var d = kap.querySelectorAll('details');
    d.forEach(function (x) {
      x.addEventListener('toggle', function () {
        if (x.open) d.forEach(function (y) { if (y !== x) y.open = false; });
      });
    });
  });
  // Açılış: araç seçici (uret.py içindeki VITRIN_JS ile aynı).
  (function(){
  var v=document.querySelector('.vitrin');if(!v||v.getAttribute('data-hazir'))return;v.setAttribute('data-hazir','1');
  var serit=v.querySelector('.v-serit'),dug=serit.querySelectorAll('button'),res=v.querySelectorAll('.v-telefon img'),don=v.querySelectorAll('.v-don span'),kap=v.querySelector('.v-don'),eksen=v.querySelector('.v-eksen');
  var az=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches,i=0,z=null;
  var sec=function(n){
    i=n;
    for(var k=0;k<dug.length;k++){dug[k].setAttribute('aria-pressed',k===n?'true':'false');if(res[k])res[k].className=k===n?'acik':''}
    var s=dug[n].getAttribute('data-soz').split('|');
    kap.classList.add('bulanik');clearTimeout(z);
    z=setTimeout(function(){don[0].textContent=s[0];don[1].textContent=s[1];kap.classList.remove('bulanik')},az?0:240);
    if(eksen)eksen.style.transform='rotate('+(-dug[n].getAttribute('data-aci'))+'deg)';
    if(serit.scrollWidth>serit.clientWidth)serit.scrollLeft=dug[n].offsetLeft-(serit.clientWidth-dug[n].offsetWidth)/2;
  };
  for(var k=0;k<dug.length;k++)(function(k){
    dug[k].addEventListener('click',function(){v.classList.remove('oto');sec(k)});
    dug[k].addEventListener('animationend',function(){if(v.classList.contains('oto')&&k===i)sec((k+1)%dug.length)});
  })(k);
  if(eksen)eksen.style.transform='rotate('+(-dug[0].getAttribute('data-aci'))+'deg)';
  if(!az)v.classList.add('oto');
})();
  // Rozet görseli yüklenemezse yerine yazılı düğme gösterilir.
  document.querySelectorAll('.as-rozet img').forEach(function(i){var y=function(){var a=i.parentNode;if(!a||/yedek/.test(a.className))return;a.className+=' yedek';a.textContent=i.alt};if(i.complete&&!i.naturalWidth)y();else i.addEventListener('error',y)});
})();
