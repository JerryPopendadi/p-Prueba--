"""Adds an 'Important information' page (not an offer / capital at risk) to the investor catalogue PDFs,
just before the back cover. Source PDFs: the four catalogues downloaded from thefacespeace.com/wp-content/uploads.
Run: python3 build_pdf_disclaimer.py <folder with the original PDFs>"""
import os, sys, subprocess, json
from pypdf import PdfReader, PdfWriter

D = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1]
T = {
 'en': ('Important information', [
  'This catalogue presents the THE FACES brand, our spas and possible partnership formats. It is general information only. It is not an offer to sell or a solicitation of an offer to buy shares or any other securities, it is not a prospectus, and it is not investment, legal or tax advice. It has not been reviewed or approved by any financial regulator.',
  'Any partnership or investment is a private transaction, made only through signed agreements, after due diligence and in compliance with the applicable laws, including Indonesian rules on foreign investment.',
  'Profit is not guaranteed. Results can vary and you can lose part or all of the capital you invest. Figures and descriptions are for illustration only and do not predict future results.',
  'This document is not directed at anyone in a country where its distribution, or the offer of such opportunities, would be unlawful. Please get independent professional advice before you decide.']),
 'ru': ('Важная информация', [
  'Этот каталог представляет бренд THE FACES, наши спа и возможные форматы партнёрства. Это общая информация. Она не является офертой о продаже или предложением купить доли, акции или иные ценные бумаги, не является проспектом эмиссии и не является инвестиционной, юридической или налоговой консультацией. Документ не проверялся и не утверждался финансовым регулятором.',
  'Любое партнёрство или инвестиция — это частная сделка, которая заключается только по подписанным договорам, после проверки (due diligence) и с соблюдением применимого законодательства, включая правила Индонезии об иностранных инвестициях.',
  'Прибыль не гарантируется. Результаты могут меняться, и вы можете потерять часть или весь вложенный капитал. Цифры и описания приведены для иллюстрации и не являются прогнозом будущих результатов.',
  'Документ не предназначен для лиц в странах, где его распространение или предложение таких возможностей незаконно. Перед принятием решения рекомендуем получить независимую профессиональную консультацию.']),
 'id': ('Informasi penting', [
  'Katalog ini memperkenalkan merek THE FACES, spa kami, dan bentuk kemitraan yang mungkin. Ini hanya informasi umum. Ini bukan penawaran untuk menjual atau ajakan untuk membeli saham atau efek lainnya, bukan prospektus, dan bukan nasihat investasi, hukum, atau pajak. Dokumen ini tidak ditinjau atau disetujui oleh otoritas keuangan mana pun.',
  'Setiap kemitraan atau investasi merupakan transaksi privat yang hanya dilakukan melalui perjanjian yang ditandatangani, setelah uji tuntas (due diligence), dan sesuai dengan hukum yang berlaku, termasuk ketentuan penanaman modal asing di Indonesia.',
  'Keuntungan tidak dijamin. Hasil dapat berubah dan Anda dapat kehilangan sebagian atau seluruh modal yang Anda investasikan. Angka dan uraian hanya bersifat ilustrasi dan bukan proyeksi hasil di masa depan.',
  'Dokumen ini tidak ditujukan kepada siapa pun di negara di mana penyebarannya, atau penawaran peluang tersebut, melanggar hukum. Mintalah nasihat profesional yang independen sebelum Anda memutuskan.']),
 'ja': ('重要なお知らせ', [
  '本カタログは、THE FACESブランド、当社のスパ、および想定される提携の形をご紹介するものです。一般的な情報の提供のみを目的としており、株式その他の有価証券の売付けの申込みまたは買付けの申込みの勧誘ではなく、目論見書でもなく、投資・法律・税務に関する助言でもありません。いかなる金融規制当局の審査または承認も受けていません。',
  '提携または投資は、署名された契約に基づき、デューデリジェンスを経て、インドネシアの外国投資規制を含む適用法令に従って行われる私的な取引です。',
  '利益は保証されません。結果は変動し、投資した資本の一部または全部を失う可能性があります。数値や記載は説明のためのものであり、将来の結果を予測するものではありません。',
  '本資料は、その配布または当該機会の提供が違法となる国の方を対象としたものではありません。ご判断の前に、独立した専門家の助言を受けることをお勧めします。']),
}
FILES = [('ENGISH.pdf', 'en'), ('The-Faces-Invest-V5.pdf', 'ru'), ('THE_FACES_INDONESIAN.pdf', 'id'), ('JAPAN.pdf', 'ja')]


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')


def html(lang):
    h, ps = T[lang]
    main = ''.join('<p>%s</p>' % esc(p) for p in ps)
    en = '' if lang == 'en' else '<div class="en"><h2>%s</h2>%s</div>' % (T['en'][0], ''.join('<p>%s</p>' % esc(p) for p in T['en'][1]))
    font = '"WenQuanYi Zen Hei",sans-serif' if lang == 'ja' else 'Inter,"DejaVu Sans",sans-serif'
    return '''<!doctype html><html lang="%s"><head><meta charset="utf-8"><style>
@page{size:A4;margin:0}html,body{margin:0}
body{width:210mm;height:297mm;background:#f3f1ec;color:#1d221d;font-family:%s;display:flex;flex-direction:column;justify-content:center;box-sizing:border-box;padding:0 26mm}
.k{font:600 10pt Inter,sans-serif;letter-spacing:.32em;color:#6b736b;margin:0 0 9mm}
h1{font-size:22pt;font-weight:600;margin:0 0 8mm}
p{font-size:%s;line-height:1.6;margin:0 0 4.2mm}
.en{margin-top:9mm;padding-top:6mm;border-top:.3mm solid #c9ccc4;font-family:Inter,"DejaVu Sans",sans-serif}
.en h2{font-size:9pt;margin:0 0 3mm}.en p{font-size:7.6pt;line-height:1.5;color:#4a514a;margin:0 0 2mm}
.f{margin-top:10mm;font:9pt Inter,sans-serif;color:#6b736b}
</style></head><body><p class="k">THE FACES</p><h1>%s</h1>%s%s<p class="f">info@thefacespeace.com · thefacespeace.com</p></body></html>''' % (
        lang, font, '10.5pt' if lang != 'en' else '11.5pt', esc(h), main, en)


OUT = os.path.join(D, 'pdf')
os.makedirs(OUT, exist_ok=True)
jobs = []
for f, lang in FILES:
    p = os.path.join(OUT, 'aviso-%s.html' % lang)
    open(p, 'w', encoding='utf-8').write(html(lang))
    jobs.append([p, os.path.join(OUT, 'aviso-%s.pdf' % lang)])
js = '''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [h,o] of %s){await p.goto('file://'+h);await p.pdf({path:o,format:'A4',printBackground:true,preferCSSPageSize:true})}await b.close()})();''' % json.dumps(jobs)
subprocess.run(['node', '-e', js], check=True)
for f, lang in FILES:
    r = PdfReader(os.path.join(SRC, f))
    a = PdfReader(os.path.join(OUT, 'aviso-%s.pdf' % lang))
    assert len(a.pages) == 1, (lang, len(a.pages))
    w = PdfWriter()
    n = len(r.pages)
    for i in range(n - 1):
        w.add_page(r.pages[i])
    w.add_page(a.pages[0])
    w.add_page(r.pages[n - 1])
    if r.metadata:
        w.add_metadata({k: v for k, v in r.metadata.items() if isinstance(v, str)})
    name = f.replace('.pdf', '-con-aviso.pdf')
    with open(os.path.join(OUT, name), 'wb') as o:
        w.write(o)
    print(name, n, '->', n + 1, 'pages')
for f in os.listdir(OUT):
    if f.startswith('aviso-') and f.endswith('.html'):
        os.remove(os.path.join(OUT, f))
