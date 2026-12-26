from PIL import Image,ImageDraw,ImageFilter,ImageFont
import sys,os
W,H=1200,675
def zemin():
    im=Image.new('RGB',(W,H))
    d=ImageDraw.Draw(im)
    a,b=(248,251,255),(228,238,251)
    for y in range(H):
        t=y/(H-1);d.line([(0,y),(W,y)],fill=tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3)))
    return im
def kapak(oge,yuk=330,gen=None):
    im=zemin().convert('RGBA')
    o=Image.open(oge+'.png').convert('RGBA');o=o.crop(o.getbbox())
    k=min(yuk/o.height,(gen or 560)/o.width);o=o.resize((round(o.width*k),round(o.height*k)),Image.LANCZOS)
    x=(W-o.width)//2;y=(H-o.height)//2-14
    # yumuşak zemin gölgesi
    g=Image.new('RGBA',(W,H),(0,0,0,0));gd=ImageDraw.Draw(g)
    gw=o.width*0.72;gy=y+o.height+26
    gd.ellipse([W/2-gw/2,gy-16,W/2+gw/2,gy+16],fill=(20,60,130,70))
    g=g.filter(ImageFilter.GaussianBlur(22));im=Image.alpha_composite(im,g)
    im.paste(o,(x,y),o)
    return im.convert('RGB')
OR=[('goz','goz',340,None),('gozluk','gozluk',260,640),('lens','lens',320,None),('gunes','gunes',260,640)]
for ad,oge,yuk,gen in OR:
    kapak(oge,yuk,gen).save(f'/mnt/project-files/kisisel-site/kapak/ornek/{ad}.jpg',quality=92)
# karşılaştırma
T='/root/.claude/projects/-home-user/e9e0946f-a8f6-51b7-b6ae-a003959312dd/tool-results/mcp-remote-devices-blob-1798292011439-'
ES=[('dtth1x','goz','Blefarit nedir?'),('xgkok2','gozluk','Antirefle cam nedir?'),('ez21l1','lens','Lens takınca göz neden yanar?'),('fxtuo8','gunes','Kar körlüğü nedir?')]
F='/mnt/project-files/pazarlama/emek-hikayesi/uretici/Exo2.ttf'
def f(s,w=600):
    x=ImageFont.truetype(F,s)
    try:x.set_variation_by_axes([w])
    except Exception:pass
    return x
kw,kh=560,315;bos=40;sol=60;ust=150
S=Image.new('RGB',(sol*2+kw*2+bos,ust+4*(kh+78)+150),'#FFFFFF');d=ImageDraw.Draw(S)
d.text((sol,44),'Yazı kapakları',font=f(44,700),fill='#12295E')
d.text((sol,110),'Bugün',font=f(24,600),fill='#5B6B85');d.text((sol+kw+bos,110),'Öneri',font=f(24,600),fill='#0A5FD1')
y=ust
for kod,ad,bas in ES:
    e=Image.open(T+kod+'.jpg').crop((162,187,862,581)).resize((kw,kh),Image.LANCZOS)
    n=Image.open(f'/mnt/project-files/kisisel-site/kapak/ornek/{ad}.jpg').resize((kw,kh),Image.LANCZOS)
    for im,x in((e,sol),(n,sol+kw+bos)):
        m=Image.new('L',(kw,kh),0);ImageDraw.Draw(m).rounded_rectangle([0,0,kw,kh],18,fill=255);S.paste(im,(x,y),m)
        d.rounded_rectangle([x,y,x+kw,y+kh],18,outline='#D9E4F2',width=2)
    d.text((sol,y+kh+14),bas,font=f(22,500),fill='#12295E')
    y+=kh+78
# küçük boy
d.text((sol,y+6),'Listede küçük boyda',font=f(22,600),fill='#5B6B85')
x=sol+240
for kod,ad,bas in ES[:2]:
    e=Image.open(T+kod+'.jpg').crop((162,187,862,581)).resize((130,73),Image.LANCZOS);S.paste(e,(x,y-10));x+=142
x+=30
for kod,ad,bas in ES:
    n=Image.open(f'/mnt/project-files/kisisel-site/kapak/ornek/{ad}.jpg').resize((130,73),Image.LANCZOS);S.paste(n,(x,y-10));d.rectangle([x,y-10,x+130,y+63],outline='#D9E4F2');x+=142
S.save('/mnt/project-files/kisisel-site/kapak/kapak-bugun-ve-oneri.jpg',quality=90)
print(S.size)
