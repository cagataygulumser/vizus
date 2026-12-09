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
})();
