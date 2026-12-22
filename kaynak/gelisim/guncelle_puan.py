#!/usr/bin/env python3
"""puan.json'daki App Store puanını, değerlendirme sayısını ve tarihi Apple'ın açık arama hizmetinden yeniler.
Sonra uret_gelisim.py çalıştırılır. Puan alınamazsa dosyaya dokunmaz."""
import json, os, datetime, urllib.request
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'puan.json')
AY = 'Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split()
D = json.load(open(F, encoding='utf-8')); v = D['tr']
r = json.load(urllib.request.urlopen('https://itunes.apple.com/lookup?id=6839302205&country=' + v['ulke'], timeout=30))['results'][0]
assert r['userRatingCount'] > 0
b = datetime.date.today()
v['puan'] = f"{r['averageUserRating']:.1f}".replace('.', ','); v['adet'] = r['userRatingCount']; v['tarih'] = f'{b.day} {AY[b.month - 1]} {b.year}'
json.dump(D, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(v['puan'], v['adet'], v['tarih'])
