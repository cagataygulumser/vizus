"""Araçlar dizini (blogger/araclar/<dil>/index.html): kategori kutuları, bölüm çipleri, PRO/Ücretsiz süzgeci, arama.
Süzgeçler yalnız CSS (:has + radyo) ile çalışır; arama kutusu betik çalışırsa görünür."""
import html, json
e = html.escape

DZ = {
 'tr': ['Tümü', 'Ücretsiz', '{n} araç', 'Araç ara…', 'Bu aramayla eşleşen araç yok.', 'Tüm bölümler'],
 'en': ['All', 'Free', '{n} tools', 'Search tools…', 'No matching tools.', 'All sections'],
 'es': ['Todas', 'Gratis', '{n} herramientas', 'Buscar herramientas…', 'No hay herramientas que coincidan.', 'Todas las secciones'],
 'de': ['Alle', 'Kostenlos', '{n} Werkzeuge', 'Werkzeuge suchen…', 'Keine passenden Werkzeuge.', 'Alle Bereiche'],
 'pt': ['Todas', 'Grátis', '{n} ferramentas', 'Buscar ferramentas…', 'Nenhuma ferramenta encontrada.', 'Todas as seções'],
 'it': ['Tutti', 'Gratis', '{n} strumenti', 'Cerca strumenti…', 'Nessuno strumento trovato.', 'Tutte le sezioni'],
 'ar': ['الكل', 'مجاني', '{n} أداة', 'ابحث عن أداة…', 'لا توجد أدوات مطابقة.', 'كل الأقسام'],
 'az': ['Hamısı', 'Pulsuz', '{n} alət', 'Alət axtar…', 'Uyğun alət yoxdur.', 'Bütün bölmələr'],
 'fr': ['Tous', 'Gratuit', '{n} outils', 'Rechercher un outil…', 'Aucun outil correspondant.', 'Toutes les sections'],
 'zh': ['全部', '免费', '{n} 个工具', '搜索工具…', '没有匹配的工具。', '全部分类'],
 'ja': ['すべて', '無料', '{n} 件のツール', 'ツールを検索…', '該当するツールはありません。', 'すべてのカテゴリ'],
 'ko': ['전체', '무료', '도구 {n}개', '도구 검색…', '일치하는 도구가 없습니다.', '전체 섹션'],
 'id': ['Semua', 'Gratis', '{n} alat', 'Cari alat…', 'Tidak ada alat yang cocok.', 'Semua bagian'],
 'ms': ['Semua', 'Percuma', '{n} alat', 'Cari alat…', 'Tiada alat yang sepadan.', 'Semua bahagian'],
 'hi': ['सभी', 'मुफ़्त', '{n} टूल', 'टूल खोजें…', 'कोई मिलता-जुलता टूल नहीं।', 'सभी अनुभाग'],
}

CSS = r'''.vd{--vd-k:var(--kart,#fff);--vd-c:var(--cizgi,#e2e7f1);--vd-s:var(--soluk,#5a6682);--vd-m:var(--mavi,#0A5FD1);max-width:1240px;margin:0 auto;padding:clamp(24px,4vw,56px) clamp(16px,4vw,48px) clamp(32px,5vw,64px);box-sizing:border-box}
.vd *{box-sizing:border-box}
.vd-bas{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:16px 32px;margin-bottom:22px}
.vd-bas h1{font-size:clamp(32px,5vw,56px);line-height:1.05;margin:0 0 8px}
.vd-bas p{margin:0;color:var(--vd-s);font-size:clamp(15px,1.6vw,18px);max-width:560px}
.vd-arac{display:flex;gap:10px;align-items:center;flex:1 1 380px;max-width:560px;flex-wrap:wrap}
.vd-ara{position:relative;flex:1 1 240px}
.vd-ara svg{position:absolute;inset-inline-start:16px;top:50%;width:20px;height:20px;margin-top:-10px;fill:none;stroke:var(--vd-s);stroke-width:2.2;stroke-linecap:round;pointer-events:none}
.vd-ara input{width:100%;height:52px;border:1px solid var(--vd-c);border-radius:16px;background:var(--vd-k);padding:0 16px 0 48px;font-family:inherit;font-size:16px;font-weight:500;color:inherit;box-shadow:0 8px 24px -18px rgba(10,40,90,.45);-webkit-appearance:none;appearance:none}
[dir=rtl] .vd-ara input{padding:0 48px 0 16px}
.vd-ara input:focus{outline:none;border-color:var(--acik,#3FA0FF);box-shadow:0 0 0 4px rgba(63,160,255,.18)}
.vd-cubuk{display:flex;align-items:center;gap:12px;margin:0 0 24px;flex-wrap:wrap}
.vd-cip{display:flex;flex-wrap:wrap;gap:8px;flex:1 1 100%;min-width:0;padding:2px}
.vd-cip::-webkit-scrollbar{display:none}
.vd input[type=radio]{position:absolute;opacity:0;width:1px;height:1px;pointer-events:none}
.vd-cip label{flex:none;scroll-snap-align:start;display:inline-flex;align-items:center;gap:7px;height:40px;padding:0 15px;border:1px solid var(--vd-c);border-radius:999px;background:var(--vd-k);font:600 14px/1 var(--baslik,inherit);cursor:pointer;white-space:nowrap;transition:background .15s,border-color .15s,color .15s}
.vd-cip label:hover{border-color:var(--acik,#3FA0FF)}
.vd-cip label span{font-weight:700;font-size:12px;color:var(--vd-s)}
.vd-cip input:checked+label{background:var(--vd-m);border-color:var(--vd-m);color:#fff}
.vd-cip input:checked+label span{color:rgba(255,255,255,.8)}
.vd input:focus-visible+label{outline:3px solid var(--acik,#3FA0FF);outline-offset:2px}
.vd-seg{display:inline-flex;flex:none;height:52px;align-items:center;padding:5px;border-radius:16px;background:var(--mavi-zemin,#e6f1ff)}
.vd-seg label{height:42px;display:inline-flex;align-items:center;padding:0 14px;border-radius:10px;font:600 14px/1 var(--baslik,inherit);cursor:pointer;color:var(--vd-s);white-space:nowrap}
.vd-seg input:checked+label{background:var(--vd-k);color:inherit;box-shadow:0 2px 8px -3px rgba(10,40,90,.35)}
.vd-seg .p{font-weight:800;letter-spacing:.04em}
.vd-karolar{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,268px),1fr));gap:16px}
.vd-karo{display:flex;flex-direction:column;gap:14px;padding:20px;border:1px solid var(--vd-c);border-radius:22px;background:var(--vd-k);cursor:pointer;transition:transform .15s,box-shadow .15s,border-color .15s;min-height:150px}
.vd-karo:hover{transform:translateY(-2px);border-color:var(--acik,#3FA0FF);box-shadow:0 18px 40px -28px rgba(10,40,90,.55)}
.vd-ikonlar{display:flex;gap:8px}
.vd-ikonlar img{width:42px;height:42px;border-radius:11px;background:var(--vd-k);box-shadow:0 4px 12px -6px rgba(10,40,90,.45)}
.vd-karo b{font:700 18px/1.25 var(--baslik,inherit)}
.vd-karo small{margin-top:auto;color:var(--vd-s);font-size:14px;display:flex;justify-content:space-between;align-items:center}
.vd-karo small::after{content:"\2192";font-size:18px;color:var(--vd-m)}
[dir=rtl] .vd-karo small::after{content:"\2190"}
.vd-grup{margin:0 0 32px}
.vd-grup h2{font-size:clamp(20px,2.4vw,26px);margin:0 0 14px;display:flex;align-items:baseline;gap:10px}
.vd-grup h2 span{font-size:14px;font-weight:600;color:var(--vd-s)}
.vd-liste{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,268px),1fr));gap:14px}
.vd-liste li{margin:0;padding:0;border:0;background:none}
.vd-liste a{position:relative;display:flex;flex-direction:column;gap:10px;height:100%;padding:18px;border:1px solid var(--vd-c);border-radius:20px;background:var(--vd-k);text-decoration:none;color:inherit;transition:transform .15s,box-shadow .15s,border-color .15s}
.vd-liste a:hover{transform:translateY(-2px);border-color:var(--acik,#3FA0FF);box-shadow:0 18px 40px -28px rgba(10,40,90,.55)}
.vd-liste img{width:56px;height:56px;border-radius:14px;flex:none;box-shadow:0 6px 14px -8px rgba(10,40,90,.5)}
.vd-liste b{display:block;font:700 17px/1.3 var(--baslik,inherit)}
.vd-liste span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;color:var(--vd-s);font-size:14.5px;line-height:1.45;margin-top:4px}
.vd .pro{position:absolute;top:16px;inset-inline-end:16px;font:800 11px/1 var(--baslik,inherit);letter-spacing:.06em;background:var(--sari,#FFD400);color:#14233b;padding:5px 7px;border-radius:7px;font-style:normal}
.vd-bos{display:none;text-align:center;color:var(--vd-s);padding:48px 16px;font-size:17px}
.vd-son{text-align:center;margin-top:40px}
@media (max-width:600px){
 .vd-bas{margin-bottom:16px}.vd-arac{max-width:none;flex-basis:100%}.vd-seg{width:100%}.vd-seg label{flex:1;justify-content:center}
 .vd-cip{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;scroll-snap-type:x proximity;margin:0 -16px;padding:2px 16px;scroll-padding-inline:16px}
 .vd-karolar{grid-template-columns:1fr 1fr;gap:10px}
 .vd-karo{padding:14px;border-radius:18px;min-height:0;gap:10px}
 .vd-karo b{font-size:15px}.vd-ikonlar{gap:5px}.vd-ikonlar img{width:30px;height:30px;border-radius:8px}
 .vd-liste{gap:10px}
 .vd-liste a{flex-direction:row;align-items:center;gap:14px;padding:14px 16px;border-radius:16px}
 .vd-liste img{width:48px;height:48px;border-radius:12px}
 .vd-liste a>div{flex:1;min-width:0}
 .vd-kart.pk a>div{padding-inline-end:46px}
 .vd .pro{top:50%;margin-top:-10px}
}
.vd.vd-ariyor .vd-karolar{display:none!important}
.vd.vd-ariyor .vd-gruplar{display:block!important}
.vd.vd-ariyor .vd-grup{display:block!important}
.vd.vd-ariyor .vd-grup.vd-gizle,.vd .vd-kart[hidden]{display:none!important}
.vd.vd-ariyor.vd-yok .vd-bos{display:block}
'''

JS = r'''(function(){
 var k=document.currentScript&&document.currentScript.closest('.vd')||document.querySelector('.vd');if(!k)return;
 var q=k.querySelector('.vd-ara'),i=q.querySelector('input'),G=k.querySelectorAll('.vd-grup');
 q.hidden=false;
 function n(s){return (s||'').toLocaleLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ı/g,'i');}
 function pf(){var p=k.querySelector('input[name=vd-p]:checked');return p?p.value:'';}
 function ara(){
  var t=n(i.value.trim()),f=pf(),top=0;
  k.classList.toggle('vd-ariyor',!!t);
  G.forEach(function(g){var v=0;g.querySelectorAll('.vd-kart').forEach(function(c){
   var ok=!t||(n(c.textContent).indexOf(t)>-1&&(!f||(f==='pro')===c.classList.contains('pk')));c.hidden=!ok;if(ok)v++;});
   g.classList.toggle('vd-gizle',!!t&&!v);top+=v;});
  k.classList.toggle('vd-yok',!!t&&!top);
 }
 i.addEventListener('input',ara);
 k.querySelectorAll('input[name=vd-p]').forEach(function(r){r.addEventListener('change',ara);});
 var u=new URLSearchParams(location.search).get('grup');
 if(u){var r=k.querySelector('#vd-g-'+u.replace(/[^a-z]/g,''));if(r)r.checked=true;}
 k.querySelectorAll('input[name=vd-g]').forEach(function(r){r.addEventListener('change',function(){
  if(i.value){i.value='';ara();}
  var p=new URLSearchParams(location.search);if(r.value)p.set('grup',r.value);else p.delete('grup');
  history.replaceState(null,'',location.pathname+(p.toString()?'?'+p:''));
  var c=k.querySelector('.vd-cubuk'),y=c.getBoundingClientRect().top;if(y<0||y>innerHeight*.5)c.scrollIntoView({behavior:'smooth',block:'start'});
  var l=k.querySelector('label[for='+r.id+']');if(l&&l.scrollIntoView)l.scrollIntoView({block:'nearest',inline:'center'});
 });});
})();'''


def dizin(d, et, L, bag, varlik, rozet):
    t = DZ.get(d, DZ['en']); G = L[d]['grup']; A = {j: b for j, b in L[d]['arac'].items() if not b.get('ic')}  # başka aracın içinde açılanlar listelenmez
    gr = [(g, ad, [(j, b) for j, b in A.items() if b['grup'] == g]) for g, ad in G.items()]
    gr = [x for x in gr if x[2]]
    say = lambda n: e(t[2].format(n=n))
    css = CSS + ''.join(f'.vd:has(#vd-g-{g}:checked) .vd-grup:not([data-g={g}]){{display:none}}\n' for g, _, _ in gr)
    css += ('.vd:has(#vd-g-hepsi:checked) .vd-gruplar{display:none}\n.vd:not(:has(#vd-g-hepsi:checked)) .vd-karolar{display:none}\n'
            '.vd:has(#vd-p-pro:checked) .vd-kart:not(.pk),.vd:has(#vd-p-ucr:checked) .vd-kart.pk{display:none}\n'
            '.vd:has(#vd-p-pro:checked) [data-pro-yok],.vd:has(#vd-p-ucr:checked) [data-ucr-yok]{display:none}\n')
    for g, _, ar in gr:
        if not any(b['pro'] for _, b in ar): css += f'.vd:has(#vd-p-pro:checked):has(#vd-g-{g}:checked) .vd-bos{{display:block}}\n'
        if all(b['pro'] for _, b in ar): css += f'.vd:has(#vd-p-ucr:checked):has(#vd-g-{g}:checked) .vd-bos{{display:block}}\n'
    h = f'<div class="vd"><style>{css}</style>'
    seg = (f'<div class="vd-seg" role="radiogroup">'
          f'<input type="radio" name="vd-p" id="vd-p-hepsi" value="" checked="checked" /><label for="vd-p-hepsi">{e(t[0])}</label>'
          f'<input type="radio" name="vd-p" id="vd-p-pro" value="pro" /><label for="vd-p-pro" class="p">PRO</label>'
          f'<input type="radio" name="vd-p" id="vd-p-ucr" value="ucr" /><label for="vd-p-ucr">{e(t[1])}</label></div>')
    h += (f'<div class="vd-bas"><div><h1>{e(et["liste_b"])}</h1><p>{e(et["liste_alt"])}</p></div>'
          f'<div class="vd-arac"><div class="vd-ara" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg>'
          f'<input type="search" placeholder="{e(t[3])}" aria-label="{e(t[3])}" enterkeyhint="search" autocomplete="off" /></div>' + seg + '</div></div>')
    h += f'<div class="vd-cubuk"><div class="vd-cip" role="radiogroup">'
    h += f'<input type="radio" name="vd-g" id="vd-g-hepsi" value="" checked="checked" /><label for="vd-g-hepsi">{e(t[5])} <span>{len(A)}</span></label>'
    for g, ad, ar in gr:
        h += f'<input type="radio" name="vd-g" id="vd-g-{g}" value="{g}" /><label for="vd-g-{g}">{e(ad)} <span>{len(ar)}</span></label>'
    h += '</div></div>'
    h += '<div class="vd-karolar">'
    for g, ad, ar in gr:
        pro_yok = '' if any(b['pro'] for _, b in ar) else ' data-pro-yok=""'
        ucr_yok = '' if any(not b['pro'] for _, b in ar) else ' data-ucr-yok=""'
        ik = ''.join(f'<img src="{varlik}img/ikon/{j}.webp" alt="" width="44" height="44" loading="lazy" />' for j, _ in ar[:4])
        h += f'<label class="vd-karo" for="vd-g-{g}"{pro_yok}{ucr_yok}><span class="vd-ikonlar">{ik}</span><b>{e(ad)}</b><small>{say(len(ar))}</small></label>'
    h += '</div><div class="vd-gruplar">'
    for g, ad, ar in gr:
        pro_yok = '' if any(b['pro'] for _, b in ar) else ' data-pro-yok=""'
        ucr_yok = '' if any(not b['pro'] for _, b in ar) else ' data-ucr-yok=""'
        h += f'<div class="vd-grup" data-g="{g}"{pro_yok}{ucr_yok}><h2>{e(ad)} <span>{say(len(ar))}</span></h2><ul class="vd-liste">'
        for j, b in ar:
            pk = ' pk' if b['pro'] else ''
            pro = '<i class="pro">PRO</i>' if b['pro'] else ''
            h += (f'<li class="vd-kart{pk}"><a href="{bag(d, j)}"><img src="{varlik}img/ikon/{j}.webp" alt="" width="56" height="56" loading="lazy" />'
                  f'<div><b>{e(b["ad"])}</b><span>{e(b["kisa"])}</span></div>{pro}</a></li>')
        h += '</ul></div>'
    h += f'</div><p class="vd-bos">{e(t[4])}</p><div class="vd-son">{rozet(d)}</div><script>{JS}</script></div>'
    return h
