"""Vizus indirme karekodu: https://vizus.app/indir (kalıcı, basılı işlerde de kullanılır; değiştirilmez). Gerekli: pip install segno, playwright yok; PNG'leri de segno yazar.
Çıktı img/karekod/: vizus-indir.svg (beyaz zeminli), vizus-indir.png 2000 px, vizus-indir-saydam.png (açık zemin üstüne, beyaz kutu içine konur)."""
import os, segno
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); C = os.path.join(R, 'img/karekod')
q = segno.make('https://vizus.app/indir', error='q', micro=False); b = q.symbol_size(border=4)[0]
q.save(os.path.join(C, 'vizus-indir.svg'), border=4, dark='#0F1B3D', light='#FFFFFF', scale=1, omitsize=True, xmldecl=False, svgclass=None, lineclass=None)
q.save(os.path.join(C, 'vizus-indir.png'), border=4, dark='#0F1B3D', light='#FFFFFF', scale=2000 // b)
q.save(os.path.join(C, 'vizus-indir-saydam.png'), border=0, dark='#0F1B3D', light=None, scale=2000 // b)
print(q.designator, b)
