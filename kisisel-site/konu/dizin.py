# Canlı beslemeden yazı dizinini kurar (cg.js içindeki cevir() ile aynı kurallar)
import json,glob,re,html,sys
from lxml import html as LH
KN=[['Çocuk',r'çocuk|bebek|miyopi kontrol'],['Kontakt lens',r'kontakt lens|(^|[^a-zçğıöşü])lens(ler|i|in|le)?(?![a-zçğıöşü])(?!.*göz içi)|torik'],['Glokom',r'glokom|göz tansiyon|gonyoskopi'],['Katarakt',r'katarakt|göz içi mercek'],['Retina',r'retina|sarı nokta|makula|retinopati'],['Güneş gözlüğü',r'güneş gözlü|(^|\s)uv(\s|$)|polarize'],['Teknoloji',r'akıllı gözlük|yapay zek|giyilebilir|ray-ban meta|optik teknoloji|göz teknolojisi'],['Yakın görme',r'presbiyopi|progresif|bifokal|yakın gözlü|okuma gözlü'],['Kuru göz ve ekran',r'kuru göz|ekran|göz kurulu|mavi ışık|göz yorgun'],['Gözlük',r'gözlük|çerçeve|(^|\s)cam']]
def lo(s):return s.replace('I','ı').replace('İ','i').lower()
def cevir(e):
    l=[x['href'] for x in e['link'] if x['rel']=='alternate']
    if not l:return
    h=e.get('content',{}).get('$t','');b=[c['term'] for c in e.get('category',[])];t=e['title']['$t'].strip()
    v=re.search(r'youtube(?:-nocookie)?\.com/embed/([\w-]{11})',h);v=v.group(1) if v else ''
    d=LH.fromstring('<div>'+h+'</div>')
    im=d.xpath('.//img/@src')
    for x in d.xpath('.//style|.//script'):x.drop_tree()
    tx=re.sub(r'\s+',' ',d.text_content()).strip()
    p=(d.xpath('.//*[contains(concat(" ",@class," ")," lead ")]') or d.xpath('.//p') or [d])[0]
    p=re.sub(r'\s+',' ',p.text_content()).strip()
    m=re.match(r'^.{40,170}?[.!?](?=\s|$)',p)
    dk=max(1,round(len(tx.split(' '))/190))
    a=lo(t);z=lo(' | '.join(b));k=[n for n,r in KN if re.search(r,a)]
    for n,r in KN:
        if re.search(r,z) and n not in k:k.append(n)
    tur='v' if v else 'h' if any(re.match(r'^(Optik Haber|Araştırma|AAO \d+|Optik Sektörü)$',x) for x in b) else 'r'
    oz=m.group(0) if m else (re.sub(r' \S*$','',p[:140])+'…' if len(p)>140 else p)
    return [t,l[0].split('.com/',1)[1],k or ['Göz sağlığı'],tur,e['published']['$t'][:10],dk,oz,' '.join(b),v or (im[0] if im else '')]
if __name__=='__main__':
    eski={z[1]:z for z in json.load(open(sys.argv[2]))}
    Z={}
    for f in glob.glob(sys.argv[1]+'/f*.json'):
        for e in json.load(open(f,encoding='utf-8'))['feed'].get('entry',[]):
            x=cevir(e)
            if x:Z[x[1]]=x
    fark=sum(1 for u,x in Z.items() if u in eski and (eski[u][2]!=x[2] or eski[u][3]!=x[3]))
    Z=sorted(Z.values(),key=lambda x:x[4],reverse=True)
    json.dump(Z,open('yazilar.json','w'),ensure_ascii=False,separators=(',',':'))
    print(len(Z),'yazı; eski dizinle konu/tür farkı:',fark,'yeni:',[z[0][:40] for z in Z if z[1] not in eski])
