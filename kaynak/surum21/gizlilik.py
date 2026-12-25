"""2.1 gizlilik güncellemesi, 15 dil: Mikrofon, Otomatik yedek, Bildirimler bölümleri uygulamadaki metinle aynı olur; tarih satırındaki gün değişir.
Girdi blogger/pro-kod-gizlilik/ (24 Aralık'ta canlıya konan), çıktı blogger/surum-2.1-gizlilik/. Kullanım: python3 uret.py <gün> [mikrofon]
"mikrofon": yalnız Mikrofon bölümü (2.1 incelemeye giderken). Öbür ikisi 2.1 yayına girince: yayındaki 2.0'da iCloud yedeği hâlâ bütün kayıtları yazıyor."""
import json,re,sys,os,html
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); gun=sys.argv[1]
J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"gizlilik-2.1.json"),encoding="utf8"))
D={"tr":"tr","en":"en","es":"es","de":"de","pt":"pt-BR","it":"it","ar":"ar","az":"az","fr":"fr","zh":"zh-Hans","ja":"ja","ko":"ko","id":"id","ms":"ms","hi":"hi"}
SIRA={"Mikrofon":3,"Otomatik yedek":9,"Bildirimler":12}
if "mikrofon" in sys.argv[2:]: SIRA={"Mikrofon":3}
o=R+"/blogger/surum-2.1-gizlilik"; os.makedirs(o,exist_ok=True)
for d,l in D.items():
    ad={"tr":"gizlilik","en":"privacy"}.get(d,"privacy-"+d)+".html"
    t=open(R+"/blogger/pro-kod-gizlilik/"+ad,encoding="utf8").read()
    k=re.findall(r'<details class="sk yk"[^>]*>.*?</details>',t,re.S); assert len(k)==24
    for b,i in SIRA.items():
        h=html.unescape(re.search(r"<h2>(.*?)</h2>",k[i]).group(1)); g=re.search(r'<div class="yk-ic">(.*)</div></details>',k[i],re.S).group(1)
        assert h==J[b][l]["baslik"],(d,b,h,J[b][l]["baslik"]); assert g.count("<p")==1,(d,b,g)
        y=k[i].replace(g,"<p>"+html.escape(J[b][l]["metin"])+"</p>"); assert t.count(k[i])==1
        if y==k[i]: print("aynı",d,b)
        if d in("tr","en"): print(d,b,"\n  -",html.unescape(g)[:400],"\n  +",J[b][l]["metin"][:400])
        t=t.replace(k[i],y)
    n=re.search(r'<p class="not">.*?</p>',t).group(0); assert n.count("24")==1,n; t=t.replace(n,n.replace("24",gun),1)
    if d in("tr","en","ja","ar"): print(d,n)
    open(f"{o}/{ad}","w",encoding="utf8").write(t)
print("tamam",len(D))
