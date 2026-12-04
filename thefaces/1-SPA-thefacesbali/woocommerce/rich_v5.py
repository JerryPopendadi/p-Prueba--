"""Rich treatment descriptions: adds them to the shop page data (i18n.json) and builds the product CSV v5."""
import csv, io, json, os, sys, contextlib, html as H
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import build
    import improve_csv as ic
from products_rich import R, LABELS
import importlib
for _l in ['es', 'de', 'fr', 'uk', 'id', 'th', 'ja']:
    _m = importlib.import_module('rich_i18n.' + _l)
    for _k, _v in _m.T.items():
        if _k in R:
            R[_k][_l] = dict(lead=_v[0], benefits=_v[1], ideal=_v[2], includes=_v[3] if len(_v) > 3 else [])
    for _tpl in (_m.BODY, _m.REFL, _m.LEG):
        for _k, _note in _tpl[3].items():
            R[_k][_l] = dict(lead=_tpl[0] + ('' if _l == 'ja' else ' ') + _note, benefits=_tpl[1], ideal=_tpl[2], includes=[])

LANGS = build.LANGS
I18N = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'wordpress-plugin', 'thefaces-shop', 'assets', 'i18n.json')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thefaces-woocommerce-productos-v5.csv')

# Labels in all 9 languages (EN/RU from products_rich).
LAB = dict(LABELS)
LAB.update({
 'es': dict(benefits='Beneficios', ideal='Ideal para', includes='El ritual incluye', exp='La experiencia THE FACES',
            exp_text='Velas, aceites aromáticos templados y flores frescas crean el ambiente; cada maestra está formada en nuestros métodos propios, y una infusión de hierbas caliente cierra el ritual y te devuelve suavemente al día.'),
 'de': dict(benefits='Wirkung', ideal='Ideal für', includes='Das Ritual umfasst', exp='Das THE FACES Erlebnis',
            exp_text='Kerzenlicht, warme Aromaöle und frische Blumen schaffen die Atmosphäre; jede Therapeutin ist in unseren eigenen Methoden ausgebildet, und ein warmer Kräutertee beschließt das Ritual und bringt Sie sanft in den Tag zurück.'),
 'fr': dict(benefits='Bienfaits', ideal='Idéal pour', includes='Le rituel comprend', exp="L'expérience THE FACES",
            exp_text="Bougies, huiles aromatiques tièdes et fleurs fraîches créent l'atmosphère ; chaque praticienne est formée à nos méthodes signature, et une infusion de plantes chaude clôt le rituel en vous ramenant doucement à la journée."),
 'uk': dict(benefits='Ефект', ideal='Кому підійде', includes='Ритуал включає', exp='Атмосфера THE FACES',
            exp_text='Свічки, теплі ароматні олії та свіжі квіти створюють настрій; кожен майстер навчений нашим авторським методам, а теплий трав’яний настій завершує ритуал і м’яко повертає вас у день.'),
 'id': dict(benefits='Manfaat', ideal='Cocok untuk', includes='Ritual ini meliputi', exp='Pengalaman THE FACES',
            exp_text='Cahaya lilin, minyak aromatik hangat dan bunga segar menciptakan suasana; setiap terapis dilatih dengan metode khas kami, dan teh herbal hangat menutup ritual, mengembalikan Anda perlahan ke hari Anda.'),
 'th': dict(benefits='ประโยชน์', ideal='เหมาะสำหรับ', includes='พิธีกรรมประกอบด้วย', exp='ประสบการณ์ THE FACES',
            exp_text='แสงเทียน น้ำมันหอมอุ่น และดอกไม้สด สร้างบรรยากาศ นักบำบัดทุกคนผ่านการฝึกวิธีเฉพาะของเรา และชาสมุนไพรอุ่นๆ ปิดท้ายพิธีกรรม พาคุณกลับสู่วันของคุณอย่างนุ่มนวล'),
 'ja': dict(benefits='効果', ideal='こんな方に', includes='リチュアルの内容', exp='THE FACES の体験',
            exp_text='キャンドルの灯り、温かいアロマオイル、生花が空間をつくります。すべてのセラピストは独自メソッドの研修を受けており、温かいハーブティーでリチュアルを締めくくり、穏やかに日常へとお戻しします。'),
})
MORE = {'en': 'Discover the ritual', 'ru': 'Подробнее о ритуале', 'es': 'Descubre el ritual', 'de': 'Das Ritual entdecken',
        'fr': 'Découvrir le rituel', 'uk': 'Детальніше про ритуал', 'id': 'Kenali ritualnya', 'th': 'ดูรายละเอียดพิธีกรรม', 'ja': 'リチュアルの詳細'}
LESS = {'en': 'Close', 'ru': 'Свернуть', 'es': 'Cerrar', 'de': 'Schließen', 'fr': 'Fermer', 'uk': 'Згорнути', 'id': 'Tutup', 'th': 'ปิด', 'ja': '閉じる'}
for l in LANGS:
    LAB[l]['more'], LAB[l]['less'] = MORE[l], LESS[l]


def menu_for(row):
    m = ic.BY_NAME.get(ic.norm(row['Name'])) or next((x for x in ic.MENU if x[2].replace(' · ', ' ') == row['Name']), None)
    return m


def rich_for(mid):
    """{lang: {lead, includes, benefits, ideal}} for one menu id."""
    key = ic.ALIAS.get(mid, mid)
    if mid in ic.ELEM or key in ic.ELEM:
        e = ic.ELEM.get(mid) or ic.ELEM[key]
        out = {}
        for i, l in enumerate(LANGS):
            inc = e['inc'][i]
            inc = [x.strip() for x in (inc.split(' · ') if isinstance(inc, str) else inc)]
            out[l] = dict(lead='%s. %s' % (e['t'][i].rstrip('.'), e['when'][i] if e.get('when') else ''), includes=inc, benefits=[], ideal='')
        return out
    r = R.get(mid) or R.get(key)
    return dict(r) if r else None


rows = list(csv.DictReader(open(ic.OUT, encoding='utf-8')))
rich, missing = {}, []
for r in rows:
    if r['Type'] != 'variable':
        continue
    m = menu_for(r)
    x = rich_for(m[1]) if m else None
    if not x:
        missing.append(r['Name']); continue
    rich[r['SKU']] = x

# 1. Shop page data
d = json.load(open(I18N, encoding='utf-8'))
d['rich'], d['labels'] = rich, LAB
json.dump(d, open(I18N, 'w', encoding='utf-8'), ensure_ascii=False)


# 2. Product CSV v5: longer product-page descriptions (EN, plus Russian)
def block(x, l):
    L, h = LAB[l], ''
    h += '<p>%s</p>' % H.escape(x['lead'])
    if x['includes']:
        h += '<h3>%s</h3><ul>%s</ul>' % (L['includes'], ''.join('<li>%s</li>' % H.escape(i) for i in x['includes']))
    if x['benefits']:
        h += '<h3>%s</h3><ul>%s</ul>' % (L['benefits'], ''.join('<li>%s</li>' % H.escape(i) for i in x['benefits']))
    if x['ideal']:
        h += '<p><strong>%s:</strong> %s</p>' % (L['ideal'], H.escape(x['ideal']))
    h += '<h3>%s</h3><p>%s</p>' % (L['exp'], L['exp_text'])
    return h


for r in rows:
    if r['Type'] != 'variable' or r['SKU'] not in rich:
        continue
    x = rich[r['SKU']]
    old = r['Description']
    tail = old[old.index('<p><strong>Duration'):] if '<p><strong>Duration' in old else old[old.index('<p><strong>Salons'):]
    r['Description'] = block(x['en'], 'en') + tail

with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print('rich:', len(rich), 'missing:', missing)
print('langs per product:', sorted({len(v) for v in rich.values()}))

# 3. Product page: names, page texts and the six senses (all 9 languages)
from rich_i18n.names import N, ORDER
names = {}
for r in rows:
    if r['Type'] != 'variable':
        continue
    m = menu_for(r)
    if m and m[1] in N:
        names[r['SKU']] = dict(zip(ORDER, N[m[1]]))
        names[r['SKU']]['en'] = r['Name']
PUI = {
 'en': dict(title='{n} in Bali · Prepay online | THE FACES', back='All treatments', salon='Choose your salon', reserve='Reserve now', dur='Duration', price='Price', valid='Prepaid voucher · valid 6 months', inc='The ritual', ben='What you will feel', ideal='Created for', senses='Six senses', senses_t='Every ritual is designed for all the senses', how='How it works', h1='Choose the salon and pay securely online.', h2='You receive an email with a link to choose your date, time and therapist.', h3='Arrive, relax and enjoy your ritual.', more='You may also love', from_='from', ask='Questions? Write to us on WhatsApp', scroll='Discover', rating='4.9 · 855 Google reviews'),
 'ru': dict(title='{n} на Бали · Оплата онлайн | THE FACES', back='Все процедуры', salon='Выберите салон', reserve='Оплатить', dur='Длительность', price='Стоимость', valid='Сертификат с предоплатой · действует 6 месяцев', inc='Ритуал', ben='Что вы почувствуете', ideal='Кому подойдёт', senses='Шесть чувств', senses_t='Каждый ритуал создан для всех органов чувств', how='Как это работает', h1='Выберите салон и безопасно оплатите онлайн.', h2='Вы получите письмо со ссылкой, чтобы выбрать дату, время и мастера.', h3='Приходите, расслабляйтесь и наслаждайтесь ритуалом.', more='Вам также понравится', from_='от', ask='Вопросы? Напишите нам в WhatsApp', scroll='Подробнее', rating='4.9 · 855 отзывов в Google'),
 'es': dict(title='{n} en Bali · Prepago online | THE FACES', back='Todos los tratamientos', salon='Elige tu salón', reserve='Reservar ahora', dur='Duración', price='Precio', valid='Bono prepagado · válido 6 meses', inc='El ritual', ben='Lo que sentirás', ideal='Pensado para', senses='Seis sentidos', senses_t='Cada ritual está creado para todos los sentidos', how='Cómo funciona', h1='Elige el salón y paga online de forma segura.', h2='Recibirás un email con un enlace para elegir fecha, hora y terapeuta.', h3='Llega, relájate y disfruta de tu ritual.', more='También te encantará', from_='desde', ask='¿Dudas? Escríbenos por WhatsApp', scroll='Descubrir', rating='4,9 · 855 reseñas en Google'),
 'de': dict(title='{n} auf Bali · Online vorauszahlen | THE FACES', back='Alle Behandlungen', salon='Salon wählen', reserve='Jetzt reservieren', dur='Dauer', price='Preis', valid='Vorausbezahlter Gutschein · 6 Monate gültig', inc='Das Ritual', ben='Was Sie spüren werden', ideal='Gemacht für', senses='Sechs Sinne', senses_t='Jedes Ritual ist für alle Sinne gestaltet', how="So funktioniert's", h1='Salon wählen und sicher online bezahlen.', h2='Sie erhalten eine E-Mail mit einem Link, um Datum, Uhrzeit und Therapeutin zu wählen.', h3='Ankommen, entspannen und Ihr Ritual genießen.', more='Das könnte Ihnen auch gefallen', from_='ab', ask='Fragen? Schreiben Sie uns auf WhatsApp', scroll='Entdecken', rating='4,9 · 855 Google-Bewertungen'),
 'fr': dict(title='{n} à Bali · Prépaiement en ligne | THE FACES', back='Tous les soins', salon='Choisissez votre salon', reserve='Réserver', dur='Durée', price='Prix', valid='Bon prépayé · valable 6 mois', inc='Le rituel', ben='Ce que vous ressentirez', ideal='Pensé pour', senses='Six sens', senses_t='Chaque rituel est conçu pour tous les sens', how='Comment ça marche', h1='Choisissez le salon et payez en ligne en toute sécurité.', h2="Vous recevez un e-mail avec un lien pour choisir la date, l'heure et la praticienne.", h3='Arrivez, détendez-vous et savourez votre rituel.', more='Vous aimerez aussi', from_='dès', ask='Des questions ? Écrivez-nous sur WhatsApp', scroll='Découvrir', rating='4,9 · 855 avis Google'),
 'uk': dict(title='{n} на Балі · Оплата онлайн | THE FACES', back='Усі процедури', salon='Оберіть салон', reserve='Оплатити', dur='Тривалість', price='Вартість', valid='Сертифікат із передоплатою · діє 6 місяців', inc='Ритуал', ben='Що ви відчуєте', ideal='Кому підійде', senses='Шість чуттів', senses_t='Кожен ритуал створено для всіх чуттів', how='Як це працює', h1='Оберіть салон і безпечно оплатіть онлайн.', h2='Ви отримаєте лист із посиланням, щоб обрати дату, час і майстра.', h3='Приходьте, розслабляйтеся й насолоджуйтеся ритуалом.', more='Вам також сподобається', from_='від', ask='Питання? Напишіть нам у WhatsApp', scroll='Детальніше', rating='4.9 · 855 відгуків у Google'),
 'id': dict(title='{n} di Bali · Bayar online | THE FACES', back='Semua perawatan', salon='Pilih salon', reserve='Pesan sekarang', dur='Durasi', price='Harga', valid='Voucher prabayar · berlaku 6 bulan', inc='Ritualnya', ben='Yang akan Anda rasakan', ideal='Dibuat untuk', senses='Enam indra', senses_t='Setiap ritual dirancang untuk semua indra', how='Cara kerjanya', h1='Pilih salon dan bayar online dengan aman.', h2='Anda menerima email berisi tautan untuk memilih tanggal, jam dan terapis.', h3='Datang, bersantai dan nikmati ritual Anda.', more='Anda juga akan suka', from_='mulai', ask='Ada pertanyaan? Hubungi kami di WhatsApp', scroll='Jelajahi', rating='4,9 · 855 ulasan Google'),
 'th': dict(title='{n} ในบาหลี · ชำระเงินออนไลน์ | THE FACES', back='ทรีตเมนต์ทั้งหมด', salon='เลือกสาขา', reserve='จองเลย', dur='ระยะเวลา', price='ราคา', valid='บัตรชำระล่วงหน้า · ใช้ได้ 6 เดือน', inc='พิธีกรรม', ben='สิ่งที่คุณจะรู้สึก', ideal='เหมาะสำหรับ', senses='หกประสาทสัมผัส', senses_t='ทุกพิธีกรรมออกแบบมาเพื่อทุกประสาทสัมผัส', how='ขั้นตอน', h1='เลือกสาขาและชำระเงินออนไลน์อย่างปลอดภัย', h2='คุณจะได้รับอีเมลพร้อมลิงก์เพื่อเลือกวัน เวลา และนักบำบัด', h3='มาถึง ผ่อนคลาย และเพลิดเพลินกับพิธีกรรม', more='คุณอาจชอบ', from_='เริ่มต้น', ask='มีคำถาม? ติดต่อเราทาง WhatsApp', scroll='ค้นพบ', rating='4.9 · 855 รีวิวบน Google'),
 'ja': dict(title='バリの{n}｜オンライン事前決済｜THE FACES', back='すべての施術', salon='サロンを選ぶ', reserve='今すぐ予約', dur='所要時間', price='料金', valid='前払いバウチャー・有効期限6か月', inc='リチュアル', ben='感じていただけること', ideal='こんな方に', senses='六つの感覚', senses_t='すべてのリチュアルは五感と直感のためにデザインされています', how='ご利用の流れ', h1='サロンを選び、オンラインで安全にお支払い。', h2='日付・時間・セラピストを選べるリンク付きメールが届きます。', h3='ご来店いただき、リチュアルをお楽しみください。', more='こちらもおすすめ', from_='から', ask='ご質問はWhatsAppへ', scroll='詳しく見る', rating='4.9・Google口コミ855件'),
}
senses = [dict(id=s['id'], img=s['img'], name=dict(zip(LANGS, s['name'])), line=dict(zip(LANGS, s['line'])), text=dict(zip(LANGS, s['text']))) for s in build.SENSES]
d = json.load(open(I18N, encoding='utf-8'))
d['names'], d['pui'], d['senses'] = names, PUI, senses
json.dump(d, open(I18N, 'w', encoding='utf-8'), ensure_ascii=False)
print('names:', len(names), 'senses:', len(senses))
