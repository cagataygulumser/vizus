# Yazı gövdelerinden arama için kök dizini üretir: python3 ara_dizin.py <besleme klasörü> <çıktı ara.json>
import json,re,glob,html,sys
TR=str.maketrans('çğıöşüâîû','cgiosuaiu')
def fo(s):return re.sub(r'[^a-z0-9]+',' ',s.replace('I','ı').replace('İ','i').lower().translate(TR)).strip()
D={}
for f in glob.glob(sys.argv[1]+'/f*.json'):
    for e in json.load(open(f))['feed'].get('entry',[]):
        u=[l['href'] for l in e['link'] if l['rel']=='alternate'][0];y=re.sub(r'^https?://[^/]+/','',u)
        c=re.sub(r'<(style|script)\b.*?</\1>',' ',e['content']['$t'],flags=re.S);t=html.unescape(re.sub(r'<[^>]+>',' ',c))
        D[y]={w[:6] for w in fo(t).split() if len(w)>2 and not w.isdigit()}
n=len(D);say={}
for s in D.values():
    for w in s:say[w]=say.get(w,0)+1
cok={w for w,c in say.items() if c>n*0.5}
O={y:' '.join(sorted(s-cok)) for y,s in D.items()}
json.dump(O,open(sys.argv[2],'w'),ensure_ascii=False,separators=(',',':'))
print(n,len(cok),len(open(sys.argv[2]).read()))
