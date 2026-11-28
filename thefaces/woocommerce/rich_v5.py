"""Rich treatment descriptions: adds them to the shop page data (i18n.json) and builds the product CSV v5."""
import csv, io, json, sys, contextlib, html as H
sys.path.insert(0, '/home/user/p-Prueba--/thefaces/src')
sys.path.insert(0, '/home/user/p-Prueba--/thefaces/woocommerce')
with contextlib.redirect_stdout(io.StringIO()):
    import build
    import improve_csv as ic
from products_rich import R, LABELS

LANGS = build.LANGS
I18N = '/home/user/p-Prueba--/thefaces/wordpress-plugin/thefaces-shop/assets/i18n.json'
OUT = '/home/user/p-Prueba--/thefaces/woocommerce/thefaces-woocommerce-productos-v5.csv'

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
    ru = ('<h3>На русском</h3>' + block(x['ru'], 'ru')) if 'ru' in x else ''
    r['Description'] = block(x['en'], 'en') + tail + ru

with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print('rich:', len(rich), 'missing:', missing)
print('langs per product:', sorted({len(v) for v in rich.values()}))
