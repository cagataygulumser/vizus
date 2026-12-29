#!/usr/bin/env python3
"""7 gün PRO formu, 15 dil. Türkçe metin-tr.json, öbür diller diller.py.
Çıktı: blogger/gelisim/pro-kod/<dil>.html (gelisim.js ?lang= ile yükler), blogger/gelisim/sayfa-pro-kod.html (Blogger sayfasının gövdesi),
blogger/gelisim/pro-kod.js. VIZUS_GIZLI klasörü verilirse eposta/<dil>.html ve google/kod-gonder.gs içindeki e-posta tablosu da oraya yazılır (gizli depo vizus-kaynak, site-gizli/pro-kod).
ayar.json'da form adresi boşsa form veri göndermez. Ardından kaynak/gelisim/uret_gelisim.py çalıştırılır (sayfa başlıkları)."""
import importlib.util, json, os, re, sys
from html import escape
K = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(K)); sys.path.insert(0, K)
from diller import D, AYAR
from kutusuz import cikar
_s = importlib.util.spec_from_file_location('android_metin', os.path.join(R, 'kaynak/android-test/play.py')); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); AND = _m.P  # Android sürümü: 15 dil
P = 'https://cagataygulumser.github.io/vizus/'; E = 'vizus@cagataygulumser.com'
oku = lambda a: open(os.path.join(K, a), encoding='utf-8').read()
def h(x): return re.sub(r'(?<![\w@.])([Ee])-(posta|mail|poçt|mel)', '\\1\u2011\\2', escape(x))  # satır sonunda bölünmesin
MES = ['Optisyen', 'Optik mağaza', 'Göz doktoru', 'Öğrenci', 'Akademisyen', 'Diğer']  # tabloya giden değerler her dilde aynı
TIK = '<span class="tik2" aria-hidden="true"></span>'
GIZLI = os.environ.get('VIZUS_GIZLI')  # kod ve e-postalar bu açık depoda durmaz
KOD = open(os.path.join(GIZLI, 'kod.txt'), encoding='utf-8').read().strip() if GIZLI else 'KOD'; BAG = f'https://apps.apple.com/redeem?ctx=offercodes&id=6839302205&code={KOD}'
posta = lambda s: h(s).replace(E, f'<a href="mailto:{E}" dir="ltr">{E}</a>')
def metinler():
    tr = json.loads(oku('metin-tr.json')); o = {'tr': tr}
    for l, m in D.items():
        if l == 'fr': m = json.loads(re.sub(r' ([?!:;»])', '\u00a0\\1', json.dumps(m, ensure_ascii=False)).replace('"\u00a0:', '":'))  # noktalama satır başına düşmesin
        m = dict(m, h1=['Vizus PRO', m['h2']], ay_b=m['kvkk_bag'], android_bag=AND[l]['pb'], hata_ad='')
        m['meslekler'] = [x.replace('k-g', 'k\u00adg').replace('/ ', '/\u200b') for x in m['meslekler']]; o[l] = m
    return o
IZIN = json.loads(oku('ayar.json'))['izin']  # tanıtım onayı kutusu açık mı
M = metinler()
if not IZIN: M = {l: cikar(l, m) for l, m in M.items()}
def sayfa(d):
    m = M[d]; css = re.sub(r'\n\s*', '', oku('pro-kod.css')); o = []; ev = '/' if d == 'tr' else f'/p/{d}.html'
    ad = (f'<label class="pk-al pk-ad" hidden>{h(m["ad"])}<input name="ad" type="text" autocomplete="name" maxlength="80"><small>{h(m["ad_alt"])}</small></label>' if d == 'tr' else '')
    o.append(f'<style>{css}</style><div class="v2 pk"><section class="pk-ust"><div><h1>{h(m["h1"][0])} <span>{h(m["h1"][1])}</span></h1><p class="buyuk-yazi">{h(m["giris"])}</p><ul class="pk-kisa">' + ''.join(f'<li>{TIK}<span>{h(x)}</span></li>' for x in m['kisa'])
      + f'</ul><img class="pk-cihaz" src="{P}img/site20/acilis/cihaz-{d}.webp" alt="" width="1500" height="1165"></div><div class="kart pk-form"><h2 class="pk-fb">{h(m["form_b"])}</h2><form novalidate>'
      f'<label class="pk-al">{h(m["eposta"])}<input name="eposta" type="email" inputmode="email" autocomplete="email" maxlength="120" dir="ltr" required></label>'
      f'<fieldset><legend>{h(m["meslek"])}</legend><div class="pk-sec">' + ''.join(f'<label><input type="radio" name="meslek" value="{h(v)}"><span>{h(x)}</span></label>' for v, x in zip(MES, m['meslekler'])) + '</div></fieldset>'
      + (f'<div class="pk-izin"><label><input type="checkbox" name="izin" autocomplete="off"><span><span data-izin>{h(m["izin"])}</span><small>{h(m["izin_alt"])}</small></span></label>{ad}</div>' if IZIN else '') +
      f'<input class="pk-bos" name="site" tabindex="-1" autocomplete="off" aria-hidden="true">'
      f'<p class="pk-hata" role="alert" data-eposta="{h(m["hata_eposta"])}" data-meslek="{h(m["hata_meslek"])}" data-ad="{h(m["hata_ad"])}" data-ag="{h(m["hata_ag"])}"></p>'
      f'<button type="submit">{h(m["dugme"])}</button><p class="pk-kv">{h(m["kisa_kvkk"])} <a href="#aydinlatma" data-ay>{h(m["kvkk_bag"])}</a></p></form>'
      f'<div class="pk-tamam" tabindex="-1" hidden><i>{TIK}</i><h2>{h(m["tamam_b"])}</h2><p>{h(m["tamam"])}</p><b><bdi></bdi></b><p>{h(m["tamam_alt"])} <a href="mailto:{E}" dir="ltr">{E}</a></p></div></div></section>')
    o.append(f'<section><div class="baslik-orta"><h2>{h(m["adim_b"])}</h2></div><ol class="pk-adim">' + ''.join(f'<li><em>{i}</em><h3>{h(b)}</h3><p>{h(t)}</p></li>' for i, (b, t) in enumerate(m['adimlar'], 1)) + '</ol></section>')
    bil = [f'<details><summary>{h(b)}</summary><p>{h(AND[d]["p"] if i == len(m["bil"]) - 1 else t)}' + (f' <a href="{h(_m.URL)}">{h(AND[d]["pb"])}</a>' if i == len(m['bil']) - 1 else '') + '</p></details>' for i, (b, t) in enumerate(m['bil'])]
    ay = f'<details class="pk-ay" id="aydinlatma"><summary>{h(m["ay_b"])}</summary>' + ''.join(f'<h3>{h(b)}</h3><p>{posta(t)}</p>' for b, t in m['ay']) + '</details>'
    o.append(f'<section class="pk-bil"><div class="baslik-orta"><h2>{h(m["bil_b"])}</h2></div><div class="kart">{"".join(bil)}{ay}</div><p class="pk-marka">{h(m["marka"])}</p></section></div>')
    return '\n'.join(o) + '\n'
TRP = ['7 günlük PRO kodunuz', 'Merhaba,', '7 günlük Vizus PRO kodunuz:', 'App Store’da kullan', 'Bağlantıyı iPhone ya da iPad’inizde açın. İsterseniz kodu uygulamada {yol} bölümüne de yazabilirsiniz.', 'Kod, Vizus PRO’ya daha önce abone olmamış Apple hesaplarında bir kez çalışır. Yedi gün sonra kendiliğinden biter, ücrete dönmez.', 'Yenilik ve kampanya e-postaları için verdiğiniz onayı kaydettik. Vazgeçmek için [[buraya dokunup e-postayı gönderin]].', 'Sorun yaşarsanız bu e-postayı yanıtlayın.']
def eposta(d):
    k, sel, kod, dug, yol, kos, onay, sorun = TRP if d == 'tr' else M[d]['posta']; ay, ku = ('Ayarlar', 'Kod kullan') if d == 'tr' else AYAR[d]; ok = '‹' if d == 'ar' else '›'
    F = "-apple-system,'Segoe UI',Roboto,Inter,Arial,sans-serif"; p = lambda t, ek='': f'<p style="margin:0 0 16px{ek}">{t}</p>'
    yol = h(yol).replace('{yol}', f'<b style="color:#132958">{h(ay)} {ok} Vizus PRO {ok} {h(ku)}</b>')
    vaz = f'<a href="mailto:{"destek" if d == "tr" else "support"}@vizus.app?subject=Vizus%20onay%20iptali%20%2F%20unsubscribe" style="color:#0A5FD1">'
    onay = re.sub(r'\[\[(.*?)\]\]', lambda m: vaz + m[1] + '</a>', h(onay))
    return k + ' | Vizus', (f'<div dir="{"rtl" if d == "ar" else "ltr"}" lang="{d}" style="max-width:520px;margin:0 auto;font:16px/1.55 {F};color:#4A5674">{p(h(sel))}{p(h(kod))}'
      f'<p dir="ltr" style="margin:0 0 22px;padding:22px;border:1px solid #CDDDF5;border-radius:18px;background:#F0F6FF;text-align:center;font:800 32px/1 {F};letter-spacing:.06em;color:#132958">{KOD}</p>'
      f'<p style="margin:0 0 22px;text-align:center"><a href="{escape(BAG)}" style="display:inline-block;background:#0A5FD1;color:#fff;font-weight:700;text-decoration:none;border-radius:14px;padding:15px 28px">{h(dug)}</a></p>'
      f'{p(yol)}{p(h(kos))}<!--ONAY-->{p(onay, ";padding-top:16px;border-top:1px solid #CDDDF5")}<!--/ONAY-->{p(h(sorun))}'
      f'<div style="margin-top:26px;padding-top:18px;border-top:1px solid #CDDDF5;font:14px/1.6 {F};color:#4A5674"><img src="{P}img/vizus-marka-eposta.png" width="128" height="40" alt="Vizus" style="display:block;margin-bottom:8px">{"Optisyen Çağatay Gülümser<br>" if d == "tr" else ""}<a href="https://www.vizus.app" style="color:#0A5FD1;text-decoration:none">www.vizus.app</a></div></div>')
def yaz(y, t): y = os.path.join(R, y); os.makedirs(os.path.dirname(y), exist_ok=True); open(y, 'w', encoding='utf-8').write(t)
if __name__ == '__main__':
    G = {}
    for d in M:
        assert len(M[d]['meslekler']) == len(MES), d
        s = sayfa(d); k, t = eposta(d); G[d] = [k, t]; duz = json.dumps(M[d], ensure_ascii=False).lower() + t.lower()
        for y in ('optomet', 'yönlendir', 'gözlükten kurtul'): assert y not in duz, (d, y)
        if d != 'tr': assert not re.search(r'türkiye|turkey|\btl\b|kvkk|iys', re.sub(r'"(kvkk_bag|kisa_kvkk)"', '', duz)), d
        assert '{' not in t and '[[' not in t, d
        yaz(f'blogger/gelisim/pro-kod/{d}.html', s); GIZLI and yaz(os.path.join(os.path.abspath(GIZLI), f'eposta/{d}.html'), f'<!-- Konu: {k} -->\n{t}\n')
        if d == 'tr': yaz('blogger/gelisim/sayfa-pro-kod.html', f'<div id="vizus-gelisim"><div class="sayfa-govde">{s}</div></div>\n')
    yaz('blogger/gelisim/pro-kod.js', '/* kaynak: kaynak/pro-kod/uret.py */\nwindow.PK_AYAR=' + json.dumps(json.loads(oku('ayar.json')), separators=(',', ':')) + ';\n' + oku('pro-kod.js'))
    if GIZLI:
        gy = os.path.join(os.path.abspath(GIZLI), 'google/kod-gonder.gs')
        gs = oku(gy); bas, son = '/*POSTA*/', '/*/POSTA*/'; i, j = gs.index(bas) + len(bas), gs.index(son)
        yaz(gy, gs[:i] + json.dumps(G, ensure_ascii=False, indent=0) + gs[j:])
    print('tamam', len(M), 'dil')
