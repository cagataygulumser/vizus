"""Tanıtım onayı kutusu KAPALIYKEN (ayar.json "izin": false) metinlerden onayla ilgili cümleleri çıkarır. Karar: Çağatay Bey, 24 Aralık 2026 (İYS kaydı olana kadar).
Dil: (kısa notun yeni sonu [öncesi: ayraç], aydınlatma "ne ve neden"de kesilecek yer, saklamada [baştan, sona kadar] yerine cümle, haklarda eski → yeni)"""
K = {
'en': ('We use your email', 'We use your email only to send the code, and we delete it within 30 days.', ' We send news', 'Without your consent', ' We do not sell', 'We delete it within 30 days after sending the code.', 'withdraw your consent, and ask us', 'ask us'),
'es': ('Usamos tu correo', 'Usamos tu correo solo para enviarte el código y lo eliminamos en un plazo de 30 días.', ' Solo enviamos', 'Si no aceptaste', ' No vendemos', 'Los eliminamos en los 30 días siguientes al envío del código.', 'retirar tu consentimiento, pedir', 'pedir'),
'de': ('Wir verwenden', 'Wir verwenden Ihre E-Mail-Adresse nur, um den Code zu senden, und löschen sie innerhalb von 30 Tagen.', ' Neuigkeiten und Angebote', 'Ohne Einwilligung', ' Wir verkaufen', 'Wir löschen sie innerhalb von 30 Tagen nach dem Versand des Codes.', 'Ihre Einwilligung widerrufen, Auskunft', 'Auskunft'),
'pt': ('Usamos seu e-mail', 'Usamos seu e-mail apenas para enviar o código e o excluímos em até 30 dias.', ' Só enviamos', 'Se você não aceitou', ' Não vendemos', 'Nós os excluímos em até 30 dias após o envio do código.', 'retirar o consentimento, pedir', 'pedir'),
'it': ('Usiamo la tua email', 'Usiamo la tua email solo per inviarti il codice e la eliminiamo entro 30 giorni.', ' Inviamo novità', 'Se non hai accettato', ' Non vendiamo', 'Li eliminiamo entro 30 giorni dall’invio del codice.', 'revocare il consenso, chiedere', 'chiedere'),
'ar': ('نستخدم بريدك', 'نستخدم بريدك لإرسال الرمز فقط، ونحذفه خلال 30 يومًا.', ' لا نرسل الأخبار', 'إن لم توافق', ' لا نبيع', 'نحذفها خلال 30 يومًا من إرسال الرمز.', 'سحب موافقتك أو طلب', 'طلب'),
'az': ('E-poçtunuzdan', 'E-poçtunuzdan yalnız kodu göndərmək üçün istifadə edirik və onu 30 gün ərzində silirik.', ' Yenilik və kampaniyaları', 'Yeniliklərə razılıq', ' Məlumatlarınızı satmırıq', 'Kod göndərildikdən sonra 30 gün ərzində silirik.', 'Razılığınızı geri götürmək, məlumatlarınıza', 'Məlumatlarınıza'),
'fr': ('Votre e-mail', 'Votre e-mail sert uniquement à vous envoyer le code ; nous le supprimons sous 30 jours.', ' Nous n’envoyons', 'Sans votre accord', ' Nous ne vendons', 'Nous les supprimons dans les 30 jours suivant l’envoi du code.', 'retirer votre consentement, demander', 'demander'),
'zh': ('您的邮箱', '您的邮箱仅用于发送兑换码，我们会在 30 天内删除。', '只有在您同意后', '如未同意', '我们不会出售', '我们会在发送兑换码后 30 天内删除。', '撤回同意，查询', '查询'),
'ja': ('メールアドレスは', 'メールアドレスはコードの送信にのみ使用し、30日以内に削除します。', '新着情報と', 'お知らせに同意', '情報の販売', 'コード送信後30日以内に削除します。', '同意の撤回、情報', '情報'),
'ko': ('이메일은', '이메일은 코드를 보내는 데만 사용하며 30일 이내에 삭제합니다.', ' 새 소식과', '소식 수신에', ' 정보를 판매', '코드를 보낸 뒤 30일 이내에 삭제합니다.', '동의 철회, 정보', '정보'),
'id': ('Email Anda', 'Email Anda hanya digunakan untuk mengirim kode dan kami hapus dalam 30 hari.', ' Kabar dan penawaran', 'Tanpa persetujuan', ' Kami tidak menjual', 'Kami menghapusnya dalam 30 hari setelah kode dikirim.', 'menarik persetujuan, meminta', 'meminta'),
'ms': ('E-mel anda', 'E-mel anda hanya digunakan untuk menghantar kod dan kami memadamkannya dalam masa 30 hari.', ' Berita dan tawaran', 'Tanpa persetujuan', ' Kami tidak menjual', 'Kami memadamkannya dalam masa 30 hari selepas kod dihantar.', 'menarik balik persetujuan, meminta', 'meminta'),
'hi': ('आपके ईमेल', 'आपके ईमेल का उपयोग केवल कोड भेजने के लिए होता है, और हम इसे 30 दिनों में हटा देते हैं।', ' नई जानकारी और ऑफ़र', 'सहमति न देने', ' हम आपकी जानकारी न', 'हम इसे कोड भेजने के 30 दिनों के भीतर हटा देते हैं।', 'सहमति वापस लेने, जानकारी', 'जानकारी'),
}
def cikar(l, m):
    m = dict(m); ay = [list(x) for x in m['ay']]
    def d(t, a, b): assert t.count(a) == 1, (l, a, t.count(a)); return t.replace(a, b)
    if l == 'tr':
        m['kisa_kvkk'] = 'Veri sorumlusu Seviye Gülümser’dir (Vizus). E-postanızı yalnız kodu göndermek için kullanır, 30 gün içinde sileriz.'
        ay[1][1] = d(ay[1][1], ' Tanıtım e-postası onayı verirseniz adınız, soyadınız ve onayınızın kaydı.', '')
        ay[2][1] = ay[2][1][:ay[2][1].index(' Yenilik ve kampanya')]
        ay[3][1] = d(ay[3][1], ' Tanıtım onayınız, mevzuat gereği İleti Yönetim Sistemi’ne kaydedilir.', '')
        ay[4][1] = 'Bilgileriniz, kod gönderildikten sonra en geç 30 gün içinde silinir.'
        ay[5] = ['Haklarınız', ay[5][1][ay[5][1].index('Kanun’un 11.'):]]
    else:
        a, yeni, kes, s1, s2, sak, h1, h2 = K[l]
        m['kisa_kvkk'] = m['kisa_kvkk'][:m['kisa_kvkk'].index(a)] + yeni
        ay[1][1] = ay[1][1][:ay[1][1].index(kes)]
        t = ay[2][1]; i, j = t.index(s1), t.index(s2); assert i < j, l; ay[2][1] = t[:i] + sak + t[j:]
        ay[3][1] = d(ay[3][1], h1, h2)
    m['ay'] = ay; return m
