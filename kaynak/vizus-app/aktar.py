#!/usr/bin/env python3
"""Eski blogun herkese açık beslemesinden yeni bloga aktarılacak dosyayı üretir (yazılardaki tam adresler vizus.app olur)."""
import json,subprocess,os,re
from xml.sax.saxutils import escape as e
K=os.path.dirname(os.path.abspath(__file__));U='https://vizus.cagataygulumser.com';Y='https://www.vizus.app'
def cek(t):
    o=[];i=1
    while True:
        d=json.loads(subprocess.check_output(['curl','-sS',f'{U}/feeds/{t}/default?alt=json&max-results=20&start-index={i}']))['feed'];g=d.get('entry',[]);o+=g;i+=len(g)
        if not g or len(o)>=int(d['openSearch$totalResults']['$t']):return o
def giris(x,tur):
    ad=[a['href'] for a in x['link'] if a['rel']=='alternate'][0].replace(U,'');no=re.findall(r'\d+$',x['id']['$t'])[0]
    return f"""<entry><id>tag:blogger.com,1999:blog-1.{'page' if tur=='PAGE' else 'post'}-{no}</id><blogger:type>{tur}</blogger:type><blogger:status>LIVE</blogger:status><author><name>Vizus</name></author><title>{e(x['title']['$t'])}</title><content type="html">{e(x['content']['$t'].replace(U,Y))}</content><blogger:created>{x['published']['$t']}</blogger:created><published>{x['published']['$t']}</published><updated>{x['updated']['$t']}</updated><blogger:filename>{ad}</blogger:filename></entry>"""
def yaz(ad,g):
    open(f'{K}/aktar/{ad}','w',encoding='utf-8').write("<?xml version='1.0' encoding='utf-8'?>\n<feed xmlns='http://www.w3.org/2005/Atom' xmlns:blogger='http://schemas.google.com/blogger/2018'><id>tag:blogger.com,1999:blog-1</id><title>Vizus</title>"+'\n'.join(g)+'</feed>\n')
S=[giris(x,'PAGE') for x in cek('pages')];P=[giris(x,'POST') for x in cek('posts')]
yaz('deneme.atom',[S[0],P[0]]);yaz('kalan.atom',S[1:]+P[1:]);print(len(S),len(P))
