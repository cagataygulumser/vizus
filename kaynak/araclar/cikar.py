"""Yayındaki 1.4 açılış sayfalarından araç listesini (ad, kısa açıklama, grup, PRO) çıkarır → kaynak/araclar/liste.json"""
import re, json, html, os
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIL = ['tr','en','es','de','pt','it','ar','az','fr','zh','ja','ko','id','ms','hi']
GRUP = ['magaza','olcu','test','anket','muayene','sasilik','cerrahi','kayit','egitim','mevzuat','rehber','oyun']
out = {}
for l in DIL:
    t = open(os.path.join(K, 'blogger', 'tema.xml' if l == 'tr' else 'sayfalar/%s.html' % l), encoding='utf-8').read()
    gruplar = re.findall(r'<details><summary>.*?<span>([^<]+)</span><small>[^<]*</small></summary><ul class="arac ikonlu">(.*?)</ul></details>', t, re.S)
    assert len(gruplar) == 12 or (l != 'tr' and len(gruplar) >= 10), (l, len(gruplar))
    d = {'grup': {}, 'arac': {}}
    for gid, (gad, ul) in zip([g for g in GRUP], gruplar):
        pass
    # grup kimliklerini sıra ile eşle (TR'de 12, diğerlerinde mevzuat/rehber olmayabilir)
    gids = GRUP if len(gruplar) == 12 else [g for g in GRUP if g not in ('mevzuat', 'rehber')][:len(gruplar)]
    for gid, (gad, ul) in zip(gids, gruplar):
        d['grup'][gid] = html.unescape(gad)
        for i, ad, pro, kisa in re.findall(r'/ikon/([^."]+)\.webp"[^>]*/?><div><b>([^<]+)</b>( <i class="pro">PRO</i>)?<span>([^<]*)</span>', ul):
            if i not in d['arac']:
                d['arac'][i] = dict(ad=html.unescape(ad), kisa=html.unescape(kisa), grup=gid, pro=bool(pro))
    out[l] = d
    print(l, len(d['arac']), list(d['grup'])[-3:])
json.dump(out, open(os.path.join(K, 'kaynak/araclar/liste.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
