# Şablona gelişmiş aramayı yamalar: python3 ara_yama.py <tema.xml>   (kur.py ve kur_konu.py'den sonra yeniden uygulanır)
import sys,os,xml.dom.minidom as M
B=os.path.dirname(os.path.abspath(__file__))+'/';p=sys.argv[1];s=open(p,encoding='utf-8').read()
assert 'const terim=q=>' not in s,'zaten yamalı'
def deg(s,a,b,yeni):
    i=s.index(a);j=s.index(b,i);assert s.count(a)==1;return s[:i]+yeni+s[j:]
s=deg(s,'const bul=(q,l)=>','const kisa=x=>',open(B+'motor.js',encoding='utf-8').read())
s=deg(s,'const arama=q=>{','const git=',open(B+'sayfa.js',encoding='utf-8').read())
a="yukle().then(()=>{$('sf').hidden=true;git();";assert s.count(a)==1
s=s.replace(a,a+"fetch(KAY+'ara.json').then(r=>r.json()).then(j=>{hazir();AD.forEach(d=>{const g=j[d.x[1]];if(g)d.g=' '+g});GV=1;if(!$('s-ara').hidden)arama(as_);else if($('q').value)liste()}).catch(()=>{GV=1;if(!$('s-ara').hidden&&as_)arama(as_)});")
a=']]></b:skin>';assert s.count(a)==1;s=s.replace(a,open(B+'ek.css',encoding='utf-8').read()+a)
assert ']]>' not in open(B+'motor.js').read()+open(B+'sayfa.js').read()
M.parseString(s.encode());open(p,'w',encoding='utf-8').write(s);print('tamam',len(s))
