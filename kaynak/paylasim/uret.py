# Paylaşım görseli (og:image) 1200x630, 15 dil. Kullanım: python3 uret.py <depo> [dil ...]
import sys, re, os, subprocess, html
depo = sys.argv[1]; diller = sys.argv[2:] or "tr en es de pt it ar az fr zh ja ko id ms hi".split()
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LOGO = "<svg viewBox='0 0 120 120'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#3FA0FF'/><stop offset='1' stop-color='#0A5FD1'/></linearGradient></defs><rect width='120' height='120' rx='28' fill='url(#g)'/><g transform='translate(60 61) scale(.74) translate(-60 -59)'><g fill='#fff'><rect height='14' rx='3' width='28' x='14' y='22'/><rect height='14' rx='3' width='28' x='78' y='22'/><rect height='12' rx='3' width='23' x='25' y='42'/><rect height='12' rx='3' width='23' x='72' y='42'/><rect height='10' rx='2.5' width='18' x='35' y='60'/><rect height='10' rx='2.5' width='18' x='67' y='60'/><rect height='8' rx='2' width='13' x='43.5' y='76'/><rect height='8' rx='2' width='13' x='63.5' y='76'/></g><circle cx='60' cy='96' fill='#ffd400' r='5.5'/></g></svg>"
SAYFA = """<!doctype html><html lang="{dil}" dir="{yon}"><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Exo+2:wght@600;700;800&family=Inter:wght@500;600&family=Noto+Sans+Arabic:wght@500;800&family=Noto+Sans+Devanagari:wght@500;800&family=Noto+Sans+JP:wght@500;800&family=Noto+Sans+KR:wght@500;800&family=Noto+Sans+SC:wght@500;800&display=swap" rel="stylesheet">
<style>
*{{margin:0;box-sizing:border-box}}
html,body{{width:1200px;height:630px;overflow:hidden}}
body{{background:linear-gradient(180deg,#FFFFFF 0%,#F0F6FF 50%,#D9E6FD 100%);font-family:Inter,"Noto Sans Arabic","Noto Sans Devanagari","Noto Sans JP","Noto Sans KR","Noto Sans SC",system-ui,sans-serif;color:#132958;position:relative}}
.sol{{position:absolute;inset-inline-start:84px;top:0;height:630px;width:520px;display:flex;flex-direction:column;justify-content:center;gap:0}}
.marka{{display:flex;width:fit-content;align-items:center;gap:16px;font:800 46px/1 "Exo 2",sans-serif;letter-spacing:-.03em;margin-bottom:44px}}
.marka svg{{width:68px;height:68px;filter:drop-shadow(0 10px 16px rgba(10,95,209,.25))}}
h1{{font:800 {boy}px/1.04 "Exo 2","Noto Sans Arabic","Noto Sans Devanagari","Noto Sans JP","Noto Sans KR","Noto Sans SC",sans-serif;letter-spacing:-.035em;text-wrap:balance}}
h1 b{{color:#0A5FD1;font-weight:800}}
p{{margin-top:26px;font:500 27px/1.35 Inter,"Noto Sans Arabic","Noto Sans Devanagari","Noto Sans JP","Noto Sans KR","Noto Sans SC",sans-serif;color:#4A5674;text-wrap:balance}}
.sag{{position:absolute;inset-inline-end:44px;top:0;width:560px;height:630px}}
.daire{{position:absolute;left:50%;top:50%;width:470px;height:470px;margin:-235px 0 0 -235px;border-radius:50%;background:linear-gradient(180deg,#D6E9FF,#96C5FA)}}
.sag img{{position:absolute;left:50%;top:50%;width:572px;transform:translate(-50%,-50%)}}
</style>
<div class="sol"><div class="marka" dir="ltr">{logo}<span>Vizus</span></div><h1>{baslik}</h1><p>{alt}</p></div>
<div class="sag"><div class="daire"></div><img src="file://{cihaz}"></div></html>"""
for d in diller:
    ana = open(f"{depo}/blogger/gelisim/ana/{d}.html", encoding="utf-8").read()
    h1 = html.unescape(re.search(r"<h1>(.*?)</h1>", ana, re.S).group(1).strip())
    alt = html.unescape(re.search(r'class="sayi">([^<]*)<', ana).group(1).strip())
    if " · " in alt: bas, son = alt.rsplit(" · ", 1); alt = bas + "<br>" + son
    soz = h1.rsplit(" ", 1)
    if len(soz) != 2:
        m = re.match(r"(.*[、，,])(.+)$", h1)
        if m: soz = [m.group(1) + "<br>", m.group(2)]
    baslik = (soz[0] + ("" if soz[0].endswith("<br>") else " ") + "<b>" + soz[1] + "</b>") if len(soz) == 2 else "<b>" + h1 + "</b>"
    boy = 92 if len(h1) <= 16 else 78 if len(h1) <= 22 else 66
    cihaz = os.path.abspath(f"{depo}/img/site20/acilis/cihaz-{d}.webp")
    open(f"sayfa-{d}.html", "w", encoding="utf-8").write(SAYFA.format(dil=d, yon="rtl" if d == "ar" else "ltr", logo=LOGO, baslik=baslik, alt=alt, boy=boy, cihaz=cihaz))
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--window-size=1200,630", "--virtual-time-budget=8000", f"--user-data-dir={os.path.abspath('chrome-profil')}", f"--screenshot={os.path.abspath('cikti')}/paylasim-{d}.png", "file://" + os.path.abspath(f"sayfa-{d}.html")], capture_output=True, timeout=120)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "88", f"cikti/paylasim-{d}.png", "--out", f"cikti/paylasim-{d}.jpg"], capture_output=True)
    print(d, h1, "|", alt, os.path.getsize(f"cikti/paylasim-{d}.jpg"))
