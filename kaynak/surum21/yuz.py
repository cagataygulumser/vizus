"""2.1 öncesi: gizlilik sayfalarının Yüz verisi bölümü, 15 dil. Canlı Göz Atlası araç listesine; bakış yönü ve yüz yüzeyi noktaları kullanılan bilgiye; PD ölçerdeki amaçları amaç cümlesine eklenir.
Girdi blogger/surum-2.1-gizlilik/ (canlıdaki), çıktı blogger/surum-2.1-yuz/. Kullanım: python3 yuz.py <gün>"""
import re,sys,os,html
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); gun=sys.argv[1]
# dil: (atlas adı, ayraç, kullanılan bilgi eki, amaç eki)
D={
"tr":("Canlı Göz Atlası",", ",", bakış yönü ve yüz yüzeyindeki noktalar"," PD ölçerde bakış yönüyle kişinin kameraya baktığı denetlenir; yüz yüzeyindeki noktalar ölçüm için ve ekranda yüzün üstüne çizilen ağ için kullanılır. Canlı Göz Atlası’nda göz çizimi gözün üstüne yerleştirilir."),
"en":("Live Eye Atlas",", ",", gaze direction and points on the surface of the face"," In the PD meter, gaze direction is used to check that the person is looking at the camera; the points on the face are used for the measurement and for the mesh drawn over the face on screen. In the Live Eye Atlas, the eye drawing is placed over the eye."),
"es":("Atlas ocular en vivo",", ",", dirección de la mirada y puntos de la superficie de la cara"," En el medidor de DP, la dirección de la mirada sirve para comprobar que la persona mira a la cámara; los puntos de la cara se usan para la medición y para la malla que se dibuja sobre la cara en pantalla. En el Atlas ocular en vivo, el dibujo del ojo se coloca sobre el ojo."),
"de":("Live-Augenatlas",", ",", Blickrichtung und Punkte der Gesichtsoberfläche"," Im PD-Messer wird mit der Blickrichtung geprüft, ob die Person in die Kamera schaut; die Punkte des Gesichts dienen der Messung und dem Netz, das auf dem Bildschirm über das Gesicht gezeichnet wird. Im Live-Augenatlas wird die Augenzeichnung über das Auge gelegt."),
"pt":("Atlas vivo do olho",", ",", direção do olhar e pontos da superfície do rosto"," No medidor de DP, a direção do olhar serve para verificar se a pessoa olha para a câmera; os pontos do rosto são usados na medição e na malha desenhada sobre o rosto na tela. No Atlas vivo do olho, o desenho do olho é colocado sobre o olho."),
"it":("Atlante vivo dell'occhio",", ",", direzione dello sguardo e punti della superficie del volto"," Nel misuratore di DP la direzione dello sguardo serve a verificare che la persona guardi la fotocamera; i punti del volto servono per la misurazione e per la rete disegnata sul volto sullo schermo. Nell'Atlante vivo dell'occhio il disegno dell'occhio viene posizionato sull'occhio."),
"ar":("أطلس العين الحي","، ","، واتجاه النظر، ونقاط سطح الوجه"," في مقياس PD يُستخدم اتجاه النظر للتحقق من أن الشخص ينظر إلى الكاميرا، وتُستخدم نقاط الوجه للقياس وللشبكة المرسومة فوق الوجه على الشاشة. وفي أطلس العين الحي يوضع رسم العين فوق العين."),
"az":("Canlı Göz Atlası",", ",", baxış istiqaməti və üz səthindəki nöqtələr"," PD ölçəndə baxış istiqaməti ilə şəxsin kameraya baxdığı yoxlanılır; üz səthindəki nöqtələr ölçmə üçün və ekranda üzün üstünə çəkilən tor üçün istifadə olunur. Canlı Göz Atlasında göz çəkimi gözün üstünə yerləşdirilir."),
"fr":("Atlas vivant de l'œil",", ",", direction du regard et points de la surface du visage"," Dans le mesureur d'écart pupillaire, la direction du regard sert à vérifier que la personne regarde la caméra ; les points du visage servent à la mesure et au maillage dessiné sur le visage à l'écran. Dans l'Atlas vivant de l'œil, le dessin de l'œil est placé sur l'œil."),
"zh":("活体眼图谱","、","、注视方向以及面部表面的点","在瞳距测量中，注视方向用于确认本人正看着摄像头；面部的点用于测量，以及在屏幕上绘制覆盖面部的网格。在活体眼图谱中，眼睛图示会叠加在眼睛上。"),
"ja":("眼のライブアトラス","、","、視線の向き、顔の表面の点","PD 測定では、視線の向きはカメラを見ているかどうかの確認に、顔の点は測定と画面上で顔に重ねて描く網目に使用します。眼のライブアトラスでは、目の図を目の上に重ねて表示します。"),
"ko":("눈의 라이브 아틀라스",", ",", 시선 방향, 얼굴 표면의 점"," PD 측정기에서는 시선 방향으로 카메라를 보고 있는지 확인하고, 얼굴의 점은 측정과 화면에서 얼굴 위에 그리는 그물망에 사용합니다. 눈의 라이브 아틀라스에서는 눈 그림을 눈 위에 겹쳐 보여 줍니다."),
"id":("Atlas Mata Langsung",", ",", arah pandangan, dan titik-titik permukaan wajah"," Di pengukur PD, arah pandangan digunakan untuk memeriksa apakah orang tersebut melihat kamera; titik-titik wajah digunakan untuk pengukuran dan untuk jaring yang digambar di atas wajah pada layar. Di Atlas Mata Langsung, gambar mata ditempatkan di atas mata."),
"ms":("Atlas Mata Terus",", ",", arah pandangan dan titik pada permukaan wajah"," Dalam pengukur PD, arah pandangan digunakan untuk menyemak sama ada orang itu memandang kamera; titik wajah digunakan untuk pengukuran dan untuk jaring yang dilukis di atas wajah pada skrin. Dalam Atlas Mata Terus, lukisan mata diletakkan di atas mata."),
"hi":("लाइव नेत्र एटलस",", ",", देखने की दिशा और चेहरे की सतह के बिंदु"," PD मीटर में देखने की दिशा से जाँचा जाता है कि व्यक्ति कैमरे की ओर देख रहा है; चेहरे के बिंदु माप के लिए और स्क्रीन पर चेहरे के ऊपर बनाई जाने वाली जाली के लिए उपयोग होते हैं। लाइव नेत्र एटलस में आँख का चित्र आँख के ऊपर रखा जाता है।"),
}
o=R+"/blogger/surum-2.1-yuz"; os.makedirs(o,exist_ok=True); e=lambda s: html.escape(s)
for d,(ad,ayrac,bilgi,amac) in D.items():
    f={"tr":"gizlilik","en":"privacy"}.get(d,"privacy-"+d)+".html"; t=open(R+"/blogger/surum-2.1-gizlilik/"+f,encoding="utf8").read()
    k=re.findall(r'<details class="sk yk"[^>]*>.*?</details>',t,re.S)[2]; p=re.findall(r"<p[^>]*>.*?</p>",k,re.S); assert len(p)==4 and "TrueDepth" in k
    y0=re.sub(r"([:：])\s*",lambda m:m.group(0)+e(ad)+ayrac,p[0],count=1); 
    m=re.search(r"([)）])([.。।]?)</p>$",p[1]); assert m,(d,p[1][-30:]); y1=p[1][:m.start()]+e(bilgi)+p[1][m.start():]
    y2=p[2][:-4]+e(amac)+"</p>"
    n=k.replace(p[0],y0).replace(p[1],y1).replace(p[2],y2); assert t.count(k)==1; t=t.replace(k,n)
    s=re.search(r'<p class="not">.*?</p>',t).group(0); assert s.count("25")==1,s; t=t.replace(s,s.replace("25",gun),1)
    open(f"{o}/{f}","w",encoding="utf8").write(t); print(d,re.sub("<[^>]+>","",y0)[:150],"|",html.unescape(re.sub("<[^>]+>","",y1))[-90:])
print("tamam",len(D))
