from PIL import Image,ImageFilter
import os
for f in('gozluk','goz','lens','kap'):
    i=Image.open(f'/tmp/claude-0/s/oge/ur/{f}.png').convert('RGBA');i=i.crop(i.getbbox());i.thumbnail((400 if f=='gozluk' else 260,400),Image.LANCZOS)
    p=f'/tmp/claude-0/s/blog/kaynak/img/oge-{f}.webp';i.save(p,quality=88,method=6);print(f,i.size,os.path.getsize(p))
