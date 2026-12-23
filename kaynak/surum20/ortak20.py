"""2.0 site güncellemesinin ortak parçaları: uygulama metinleri 15 dilde (anahtar = Türkçe metin).
VIZUS_KAYNAK = gizli uygulama deposunun kökü (yalnız okunur)."""
import json, os
S = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(os.path.dirname(S))
KAYNAK = os.environ.get('VIZUS_KAYNAK', os.path.join(os.path.dirname(K), 'vizus-kaynak'))
DIL = 'tr en es de pt it ar az fr zh ja ko id ms hi'.split()
YEREL = {'pt': 'pt-BR', 'zh': 'zh-Hans'}
_X = None
def xc():
    global _X
    if _X is None: _X = json.load(open(os.path.join(KAYNAK, 'Vizus/Localizable.xcstrings'), encoding='utf-8'))['strings']
    return _X
def Y(k, d):
    """Uygulamadaki çeviri; yoksa hata verir (sessizce Türkçe kalmasın)."""
    if d == 'tr':
        if k not in xc(): raise KeyError(k)
        return k
    return xc()[k]['localizations'][YEREL.get(d, d)]['stringUnit']['value']
def yaz(yol, m):
    yol = os.path.join(K, yol); os.makedirs(os.path.dirname(yol), exist_ok=True)
    open(yol, 'w', encoding='utf-8').write(m)
