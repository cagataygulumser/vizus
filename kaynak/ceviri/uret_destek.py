import re,html,json,sys,importlib.util,urllib.parse
src=open('src-support.html').read()
def strings(t):
    b=re.sub(r'<style>[\s\S]*?</style>','',t); b=re.sub(r'<script[^>]*>[\s\S]*?</script>','',b)
    ss=[]
    for m in re.finditer(r'>([^<]+)<',b):
        s=html.unescape(m.group(1).strip())
        if s and s not in ss: ss.append(s)
    return ss
EN=strings(src)
def load(l):
    spec=importlib.util.spec_from_file_location(l,f'destek/{l}.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def build(l):
    m=load(l); assert len(m.S)==len(EN),(l,len(m.S),len(EN))
    mp=dict(zip(EN,m.S))
    style=re.search(r'<style>[\s\S]*?</style>',src).group(0)
    rest=src[len(style):] if src.startswith(style) else None
    assert rest is not None
    parts=re.split(r'(<script[^>]*>[\s\S]*?</script>)',rest)
    out=[]
    for p in parts:
        if p.startswith('<script'): out.append(p); continue
        def r(mm):
            s=mm.group(1);k=html.unescape(s.strip())
            if k in mp:
                lead=s[:len(s)-len(s.lstrip())];trail=s[len(s.rstrip()):]
                v=mp[k]
                if l in ('zh','ja'): lead=trail=''
                if v[:1] in '.,;:!?。、，．।' : lead=''
                return '>'+lead+html.escape(v,quote=False)+trail+'<'
            return mm.group(0)
        out.append(re.sub(r'>([^<]+)<',r,p))
    t=style+''.join(out)
    t=t.replace('placeholder="Search questions: subscription, refund, camera…"','placeholder="'+html.escape(m.PH)+'"')
    t=t.replace('aria-label="Search the frequently asked questions"','aria-label="'+html.escape(m.AL)+'"')
    subj,hello,prob,dev,ios,vv=m.M
    body=f'{hello}\n\n{prob}\n\n\n{dev}\n{ios}\n{vv}\n'
    newmail='mailto:vizus@cagataygulumser.com?subject='+urllib.parse.quote(subj)+'&amp;body='+urllib.parse.quote(body)
    t=t.replace('mailto:vizus@cagataygulumser.com?subject=Vizus%20support&amp;body=Hello%2C%0A%0AProblem%20or%20suggestion%3A%0A%0A%0ADevice%20model%3A%0AiOS%20version%3A%0AVizus%20version%3A%0A',newmail)
    if l=='hi' or l in('zh','ja','ko'): t=t.replace("toLocaleLowerCase('tr')","toLocaleLowerCase()")
    # rebuild FAQ JSON-LD from details
    qa=[]
    for d in re.finditer(r'<details[^>]*><summary><span>([\s\S]*?)</span></summary><p>([\s\S]*?)</p></details>',t):
        txt=lambda x: html.unescape(re.sub(r'<[^>]+>','',x)).strip()
        qa.append({"@type":"Question","name":txt(d.group(1)),"acceptedAnswer":{"@type":"Answer","text":txt(d.group(2))}})
    ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":qa},ensure_ascii=False).replace('</','<\\/')
    t=re.sub(r'(<script type="application/ld\+json">)[\s\S]*?(</script>)',lambda mm:mm.group(1)+ld+mm.group(2),t)
    left=[s for s in strings(t) if s in EN and s not in getattr(m,'SAME',())]
    if left: print(l,'untranslated',left)
    open(f'out/support-{l}.html','w').write(t); print('ok',l,len(qa))
for l in sys.argv[1:]: build(l)
