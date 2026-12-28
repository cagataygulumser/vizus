"""İletişim adresi: üretilen sayfalarda eski adresi yenisiyle değiştirir.
Türkçe sayfada destek@vizus.app, öbür dillerde support@vizus.app. Üreticiler çalıştıktan SONRA: python3 kaynak/eposta.py
(Üretici metinlerinde eski adres yer tutucu olarak kalır; canlı sayfada kalan olursa gelisim.js "posta" çevirir.)"""
import os, re, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ESKI = 'vizus@cagataygulumser.com'
ALAN = ['blogger/gelisim', 'blogger/yz', 'blogger/sayfalar', 'blogger/android-test', 'blogger/pro-kod-gizlilik', 'blogger/surum-2.1-gizlilik', 'blogger/surum-2.1-yuz', 'blogger/tema.xml',
        'index.html', 'destek', 'gizlilik', 'kitap', 'kosullar', 'yenilikler', 'en']
TR = re.compile(r'(^|/)(tr\.html|gizlilik\.html|kosullar\.html|destek\.html|kitap\.html|yenilikler\.html|index\.html)$')
n = 0
for y in subprocess.run(['git', 'ls-files', '-co', '--exclude-standard', '--', *ALAN], cwd=R, capture_output=True, text=True).stdout.split('\n'):
    if not y.endswith(('.html', '.xml')): continue
    p = os.path.join(R, y); t = open(p, encoding='utf-8', newline='').read()
    if ESKI not in t: continue
    if y.endswith('tema.xml'): yeni = re.sub(r'<p>(Satıcı|Seller): .*?</p>', lambda m: m[0].replace(ESKI, 'destek@vizus.app' if m[1] == 'Satıcı' else 'support@vizus.app'), t).replace(ESKI, 'support@vizus.app')
    else: yeni = t.replace(ESKI, 'destek@vizus.app' if TR.search(y) and not y.startswith('en/') else 'support@vizus.app')
    open(p, 'w', encoding='utf-8', newline='').write(yeni); n += 1
print('değişen dosya', n)
