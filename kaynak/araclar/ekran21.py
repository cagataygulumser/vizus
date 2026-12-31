"""Ham iPad yatay PNG'leri (2360x1640) site görseline çevirir: 1210x841 JPEG → img/araclar/<dil>/.
Kullanım: python3 ekran21.py <ham klasör> <dil> [atlanacak ad ...]   Ardından uret_araclar.py."""
import os, sys
from PIL import Image
ham, d, atla = sys.argv[1], sys.argv[2], set(sys.argv[3:]); K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); n = 0
for f in sorted(os.listdir(os.path.join(ham, d))):
    ad = f[:-4]
    if not f.endswith('.png') or ad in atla: continue
    im = Image.open(os.path.join(ham, d, f)).convert('RGB'); assert im.size == (2360, 1640), f
    im.resize((1210, 841), Image.LANCZOS).save(f'{K}/img/araclar/{d}/{ad}.jpg', quality=86, optimize=True, progressive=True); n += 1
print(d, n)
