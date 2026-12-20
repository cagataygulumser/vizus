"""yazim/<dil>*.txt → metin/<dil>.json. Biçim: @id, ne, 3 özellik ("Başlık: açıklama"), 3 adım."""
import sys, json, glob, os, re
B = os.path.dirname(os.path.abspath(__file__))
d = sys.argv[1]; out = {}
for f in sorted(glob.glob(os.path.join(B, d + '[0-9]*.txt'))):
    for blok in open(f, encoding='utf-8').read().split('\n@')[0:]:
        satir = [s.strip() for s in blok.strip().lstrip('@').split('\n') if s.strip()]
        if not satir: continue
        i = satir[0]; r = satir[1:]
        assert len(r) == 7, (f, i, len(r))
        oz = []
        for s in r[1:4]:
            b, a = re.split(r'[:：]\s*', s, maxsplit=1)
            oz.append([b, a])
        out[i] = {'ne': r[0], 'ozellik': oz, 'nasil': r[4:7]}
json.dump(out, open(os.path.join(os.path.dirname(B), 'metin', d + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(d, len(out))
