#!/usr/bin/env python3
"""7 gün PRO formu sayfası. Çıktı: blogger/pro-kod/<dil>.html (Blogger sayfa gövdesi). ayar.json'da form adresi boşsa form veri göndermez."""
import json, os, re
from html import escape
def h(x): return escape(x).replace("e-posta", "e‑posta").replace("E-posta", "E‑posta")  # satır sonunda bölünmesin
K = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(K)); P = 'https://cagataygulumser.github.io/vizus/'; E = 'vizus@cagataygulumser.com'
oku = lambda a: open(os.path.join(K, a), encoding='utf-8').read()
MES = ['Optisyen', 'Optik mağaza', 'Göz doktoru', 'Öğrenci']  # tabloya giden değerler her dilde aynı
TIK = '<span class="tik2" aria-hidden="true"></span>'
posta = lambda s: h(s).replace(E, f'<a href="mailto:{E}">{E}</a>')
def sayfa(d):
    m = json.loads(oku(f'metin-{d}.json')); css = re.sub(r'\n\s*', '', oku('pro-kod.css')); a = json.loads(oku('ayar.json')); o = []
    o.append(f'<style>{css}</style><div class="v2 pk"><section class="pk-ust"><div><h1>{h(m["h1"][0])} <span>{h(m["h1"][1])}</span></h1><p class="buyuk-yazi">{h(m["giris"])}</p><ul class="pk-kisa">' + ''.join(f'<li>{TIK}<span>{h(x)}</span></li>' for x in m['kisa'])
      + f'</ul><img class="pk-cihaz" src="{P}img/site20/acilis/cihaz-{d}.webp" alt="" width="1500" height="1165"></div><div class="kart pk-form"><h2 class="pk-fb">{h(m["form_b"])}</h2><form novalidate>'
      f'<label class="pk-al">{h(m["eposta"])}<input name="eposta" type="email" inputmode="email" autocomplete="email" maxlength="120" dir="ltr" required></label>'
      f'<fieldset><legend>{h(m["meslek"])}</legend><div class="pk-sec">' + ''.join(f'<label><input type="radio" name="meslek" value="{h(v)}"><span>{h(x)}</span></label>' for v, x in zip(MES, m['meslekler'])) + '</div></fieldset>'
      f'<div class="pk-izin"><label><input type="checkbox" name="izin" autocomplete="off"><span><span data-izin>{h(m["izin"])}</span><small>{h(m["izin_alt"])}</small></span></label>'
      f'<label class="pk-al pk-ad" hidden>{h(m["ad"])}<input name="ad" type="text" autocomplete="name" maxlength="80"><small>{h(m["ad_alt"])}</small></label></div>'
      f'<input class="pk-bos" name="site" tabindex="-1" autocomplete="off" aria-hidden="true">'
      f'<p class="pk-hata" role="alert" data-eposta="{h(m["hata_eposta"])}" data-meslek="{h(m["hata_meslek"])}" data-ad="{h(m["hata_ad"])}" data-ag="{h(m["hata_ag"])}"></p>'
      f'<button type="submit">{h(m["dugme"])}</button><p class="pk-kv">{h(m["kisa_kvkk"])} <a href="#aydinlatma" data-ay>{h(m["kvkk_bag"])}</a></p></form>'
      f'<div class="pk-tamam" tabindex="-1" hidden><i>{TIK}</i><h2>{h(m["tamam_b"])}</h2><p>{h(m["tamam"])}</p><b></b><p>{h(m["tamam_alt"])} <a href="mailto:{E}">{E}</a></p></div></div></section>')
    o.append(f'<section><div class="baslik-orta"><h2>{h(m["adim_b"])}</h2></div><ol class="pk-adim">' + ''.join(f'<li><em>{i}</em><h3>{h(b)}</h3><p>{h(t)}</p></li>' for i, (b, t) in enumerate(m['adimlar'], 1)) + '</ol></section>')
    bil = [f'<details><summary>{h(b)}</summary><p>{h(t)}' + (f' <a href="/#android">{h(m["android_bag"])}</a>' if i == len(m['bil']) - 1 else '') + '</p></details>' for i, (b, t) in enumerate(m['bil'])]
    ay = f'<details class="pk-ay" id="aydinlatma"><summary>{h(m["ay_b"])}</summary>' + ''.join(f'<h3>{h(b)}</h3><p>{posta(t)}</p>' for b, t in m['ay']) + '</details>'
    o.append(f'<section class="pk-bil"><div class="baslik-orta"><h2>{h(m["bil_b"])}</h2></div><div class="kart">{"".join(bil)}{ay}</div><p class="pk-marka">{h(m["marka"])}</p></section></div>')
    o.append('<script>//<![CDATA[\nwindow.PK_AYAR=' + json.dumps(a, separators=(',', ':')) + ';' + oku('pro-kod.js') + '\n//]]></script>')
    return '\n'.join(o)
C = os.path.join(R, 'blogger/pro-kod'); os.makedirs(C, exist_ok=True)
for y in sorted(os.listdir(K)):
    if (s := re.fullmatch(r'metin-(\w+)\.json', y)): open(os.path.join(C, s[1] + '.html'), 'w', encoding='utf-8').write(sayfa(s[1])); print('yazıldı', s[1])
