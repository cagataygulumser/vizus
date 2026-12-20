import re,html,json,sys,importlib.util,os
SHA_IMG='https://cagataygulumser.github.io/vizus/img/'
bk_en=json.load(open('src-book.json')); nw_en=json.load(open('src-whats-new.json'))
def load(l):
    spec=importlib.util.spec_from_file_location(l,f'lang/{l}.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def sub(t,mp):
    def r(m):
        s=m.group(1)
        k=html.unescape(s.strip())
        if k in mp:
            lead=s[:len(s)-len(s.lstrip())];trail=s[len(s.rstrip()):]
            return '>'+lead+html.escape(mp[k],quote=False)+trail+'<'
        return m.group(0)
    return re.sub(r'>([^<]+)<',r,t)
def build(l):
    m=load(l)
    assert len(m.B)==len(bk_en),(l,'B',len(m.B),len(bk_en))
    assert len(m.N)==len(nw_en),(l,'N',len(m.N),len(nw_en))
    b=open('src-book.html').read()
    mp=dict(zip(bk_en,m.B));mp['E-BOOK']=m.EB
    out=sub(b,mp)
    out=out.replace('en-kitap-9.jpg" alt="Opticianry 101"',f'{l}-kitapoku-9.jpg" alt="{html.escape(m.B[1])}"')
    out=out.replace('en-kitapoku-9.jpg" alt=""',f'{l}-ana.jpg" alt=""')
    out=out.replace('subject=Opticianry%20101%20contribution','subject='+__import__('urllib.parse').parse.quote(m.SUBJ))
    nw=open('src-whats-new.html').read()
    mp=dict(zip(nw_en,m.N))
    s77=m.N[77]; mp[nw_en[76]]=(s77[:78].rsplit(' ',1)[0] if ' ' in s77[:78] else s77[:60])+'…' if len(s77)>80 else s77
    out2=sub(nw,mp)
    if l=='ar':
        out=out.replace('<section class="kitap-v">','<section class="kitap-v" dir="rtl">',1)
    os.makedirs('out',exist_ok=True)
    open(f'out/book-{l}.html','w').write(out);open(f'out/whats-new-{l}.html','w').write(out2)
    # leftover english check
    for name,t,src in (('book',out,bk_en),('news',out2,nw_en)):
        left=[s for s in re.findall(r'>([^<]+)<',t) if html.unescape(s.strip()) in src and html.unescape(s.strip()) not in ('PRO','Vizus PRO subscribers' if False else '')]
        if left: print(l,name,'untranslated:',left[:8])
for l in sys.argv[1:]: build(l); print('ok',l)
