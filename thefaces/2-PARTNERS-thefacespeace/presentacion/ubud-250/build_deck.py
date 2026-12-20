# -*- coding: utf-8 -*-
"""THE FACES PARTNERS · private presentation of THE FACES Ubud (49% · USD 250,000), EN and RU.

  python3 build_deck.py      -> ../THE-FACES-PARTNERS-Ubud-49-EN.pdf and -RU.pdf (16:9, one slide per page)

Real photos only. No revenue, profit or payback figures (those go only in the NDA pack).
"""
import os
import subprocess

D = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.abspath(os.path.join(D, '..', '..', 'quiet', 'img'))
OUT = os.path.abspath(os.path.join(D, '..'))
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400'
         '&family=Manrope:wght@300;400;500;600&display=swap&subset=cyrillic" rel="stylesheet">')

T = {
 'en': dict(
  kicker='Private presentation · Ubud, Bali', h1='A distinguished business.', h1b='A new chapter.',
  lead='Up to 49% of THE FACES Ubud, an operating wellness house in the green north of Ubud, run every day by the team of its founders.',
  own='Business ownership', price='Acquisition price', conf='Confidential · prepared for a private conversation',
  s1='The opportunity', s1b='in plain terms.',
  rows=[('Ownership', 'Up to 49% of the shares', 'In the company that operates THE FACES Ubud.'),
        ('Acquisition price', 'USD 250,000', 'Asking price. Final terms in the signed agreement.'),
        ('Profit participation', 'Up to 50%, monthly', 'Paid when there is profit, after reserves, with a report.'),
        ('Operation', 'Run by THE FACES', 'Team, guests, marketing and accounts, every day.'),
        ('Structure', 'Indonesian company, PT PMA', 'Shareholding verified by your lawyer before signing.')],
  s2='A house that is', s2b='already open.',
  p2='THE FACES Ubud has welcomed guests for about three years in Kedewatan, a quiet residential stretch of Ubud between rice fields and villas. Not a plan on paper: a working spa, with its guests, its rituals and its team.',
  facts=[('≈169 m²', 'Two floors'), ('~3 yrs', 'Operating in Ubud'), ('10–22', 'Open daily'), ('2013', 'Founders in Bali')],
  s3='The floor plans', p3='Ground floor 79 m² · upper floor 90 m². From the 2023 interior design project (labels in Russian).',
  s4='The Five Elements', s4b='rituals.',
  p4='What guests come for, and what makes the house hard to copy: a ritual system built on Earth, Water, Fire, Air and Love. Tea ritual, head spa, face care, natural materials and a team trained in-house.',
  el=['Earth', 'Water', 'Fire', 'Air', 'Love'],
  s5='The space,', s5b='as it is today.', p5='Real photographs of THE FACES Ubud. No renders.',
  s6='How it is run.', p6='The partner owns; the house operates.',
  faces='THE FACES', partner='The partner',
  fl=[('Guests, treatments and service standards', 'Daily'), ('Hiring, training and scheduling', 'Daily'), ('Purchasing, stock and maintenance', 'Daily'),
      ('Marketing, bookings and the brand', 'Daily'), ('Bookkeeping and the monthly report', 'Monthly')],
  pl=[('A monthly financial report', 'Every month'), ('Your share of the profit, when there is profit', 'Up to 50%'),
      ('A vote on budget, debt and new outlets', 'In the agreement'), ('Access to the books on request', 'In the agreement'),
      ('Exit: sale, first refusal, buy-back', 'In the agreement')],
  s7='How to read', s7b='the price.',
  v1='For up to 49% of the shares', v2='Implied value of the whole business',
  p7='USD 250,000 for 49% implies about USD 510,000 for 100% of the operating business: fit-out, team, brand licence and guests. It is the asking price, not a valuation: the accounts under NDA are what should support it.',
  s7c='Documents shared under NDA',
  docs=['Sales by month, last 24 months', 'Profit and loss statements', 'Bank statements', 'Payroll and team structure',
        'Lease: term, rent, renewal', 'Tax filings', 'Company documents: PT PMA, AHU, NIB', 'Licences and permits'],
  s8='Anna and Evgenii Dubinin.',
  p8='More than twenty years creating and running beauty and wellness concepts. Anna leads the concept, the rituals, the brand and the guest experience; Evgenii leads build-out, the team and operations. You speak with them directly: no broker, no intermediary.',
  vid='Watch the founders', vids=[('English', 'youtu.be/M43ffm_eK9o'), ('Русский', 'youtu.be/uaOdDmGgYvE')],
  s9='The acquisition,', s9b='step by step.', p9='Nothing is paid before the documents are reviewed and the agreement is signed before a notary.',
  steps=[('A private call', '30 minutes with the founders.'), ('A visit', 'Come as a guest, or a live video walk-through.'),
         ('NDA and documents', 'The financial pack after a non-disclosure agreement.'), ('Due diligence', 'Accounts, lease, licences, company, with your lawyer.'),
         ('Agreement', 'Partner agreement and entry as a shareholder before a notary.')],
  s10='The next step', s10b='is a conversation.',
  p10='Write to the founders and we will arrange a 30-minute private call, a visit to the spa or a live video walk-through.',
  legal=('Indicative information for a private conversation. Not a public offer, an offer of securities or financial advice. Final terms are set only in a signed '
         'agreement after due diligence and only where the applicable law allows. Profit varies from month to month, is not guaranteed, and capital can be lost.')),
 'ru': dict(
  kicker='Личная презентация · Убуд, Бали', h1='Бизнес с репутацией.', h1b='Новая глава.',
  lead='До 49% THE FACES Ubud — работающего wellness-дома на зелёном севере Убуда, которым каждый день управляет команда основателей.',
  own='Доля в бизнесе', price='Цена приобретения', conf='Конфиденциально · для личного разговора',
  s1='Возможность —', s1b='простыми словами.',
  rows=[('Доля', 'До 49% акций', 'В компании, которая управляет THE FACES Ubud.'),
        ('Цена приобретения', '250 000 USD', 'Запрашиваемая цена. Итоговые условия — в подписанном соглашении.'),
        ('Участие в прибыли', 'До 50%, ежемесячно', 'Выплачивается, когда есть прибыль, после резервов, с отчётом.'),
        ('Управление', 'Управляет THE FACES', 'Команда, гости, маркетинг и учёт — каждый день.'),
        ('Структура', 'Индонезийская компания, PT PMA', 'Долю проверяет ваш юрист до подписания.')],
  s2='Дом, который', s2b='уже открыт.',
  p2='THE FACES Ubud принимает гостей около трёх лет в Кедеватане — тихом жилом районе Убуда среди рисовых полей и вилл. Не план на бумаге, а работающий спа со своими гостями, ритуалами и командой.',
  facts=[('≈169 м²', 'Два этажа'), ('~3 года', 'Работает в Убуде'), ('10–22', 'Открыто ежедневно'), ('2013', 'Основатели на Бали')],
  s3='Планировка', p3='Первый этаж 79 м² · второй этаж 90 м². Из дизайн-проекта интерьера 2023 года.',
  s4='Ритуалы', s4b='пяти стихий.',
  p4='То, ради чего приходят гости, и то, что трудно скопировать: система ритуалов на основе Земли, Воды, Огня, Воздуха и Любви. Чайный ритуал, хед-спа, уход за лицом, натуральные материалы и команда, обученная внутри.',
  el=['Земля', 'Вода', 'Огонь', 'Воздух', 'Любовь'],
  s5='Пространство —', s5b='таким, какое оно сегодня.', p5='Настоящие фотографии THE FACES Ubud. Без рендеров.',
  s6='Как всё устроено.', p6='Партнёр владеет, дом работает.',
  faces='THE FACES', partner='Партнёр',
  fl=[('Гости, процедуры и стандарты сервиса', 'Ежедневно'), ('Подбор, обучение и график команды', 'Ежедневно'), ('Закупки, склад и обслуживание', 'Ежедневно'),
      ('Маркетинг, записи и бренд', 'Ежедневно'), ('Бухгалтерия и ежемесячный отчёт', 'Ежемесячно')],
  pl=[('Ежемесячный финансовый отчёт', 'Каждый месяц'), ('Ваша доля прибыли, когда она есть', 'До 50%'),
      ('Голос по бюджету, долгу и новым точкам', 'В соглашении'), ('Доступ к учёту по запросу', 'В соглашении'),
      ('Выход: продажа, преимущественное право, выкуп', 'В соглашении')],
  s7='Как читать', s7b='цену.',
  v1='За долю до 49% акций', v2='Подразумеваемая стоимость всего бизнеса',
  p7='250 000 USD за 49% подразумевают около 510 000 USD за 100% работающего бизнеса: отделку, команду, лицензию бренда и гостей. Это запрашиваемая цена, а не оценка: подтвердить её должна отчётность по NDA.',
  s7c='Документы по NDA',
  docs=['Продажи по месяцам за 24 месяца', 'Отчёты о прибылях и убытках', 'Банковские выписки', 'ФОТ и структура команды',
        'Аренда: срок, ставка, продление', 'Налоговая отчётность', 'Документы компании: PT PMA, AHU, NIB', 'Лицензии и разрешения'],
  s8='Анна и Евгений Дубинины.',
  p8='Более двадцати лет создают и ведут beauty- и wellness-проекты. Анна отвечает за концепцию, ритуалы, бренд и опыт гостя; Евгений — за строительство, команду и операционное управление. Вы говорите с ними напрямую: без брокеров и посредников.',
  vid='Фильм об основателях', vids=[('Русский', 'youtu.be/uaOdDmGgYvE'), ('English', 'youtu.be/M43ffm_eK9o')],
  s9='Приобретение —', s9b='шаг за шагом.', p9='Ничего не оплачивается до проверки документов и подписания соглашения у нотариуса.',
  steps=[('Личный звонок', '30 минут с основателями.'), ('Визит', 'Приезжайте как гость или онлайн-видеопрогулка.'),
         ('NDA и документы', 'Финансовый пакет после соглашения о неразглашении.'), ('Проверка', 'Отчётность, аренда, лицензии, компания — с вашим юристом.'),
         ('Соглашение', 'Партнёрское соглашение и вхождение в акционеры у нотариуса.')],
  s10='Следующий шаг —', s10b='разговор.',
  p10='Напишите основателям, и мы организуем 30-минутный личный звонок, визит в спа или видеопрогулку онлайн.',
  legal=('Ориентировочная информация для личного разговора. Не является публичной офертой, предложением ценных бумаг или финансовой консультацией. Итоговые условия '
         'определяются только подписанным соглашением после проверки и только там, где это допускает применимое право. Прибыль меняется от месяца к месяцу, '
         'не гарантирована, и капитал можно потерять.')),
}

CSS = '''
@page{size:1280px 720px;margin:0}
*{box-sizing:border-box}html,body{margin:0;background:#F5F1E9}
body{font:400 17px/1.6 Manrope,Arial,sans-serif;color:#221C17;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.s{width:1280px;height:720px;position:relative;overflow:hidden;page-break-after:always;background:#F5F1E9}
.s.alt{background:#EFE9DE}.s.dk{background:#1B2B24;color:#F5F1E9}
.pad{position:absolute;inset:64px 80px}
h1,h2,h3{font-family:'Cormorant Garamond',Georgia,serif;font-weight:400;color:#23372E;margin:0;letter-spacing:-.005em}
.dk h1,.dk h2,.dk h3{color:#F5F1E9}
h2{font-size:56px;line-height:1.04}h2 em,h1 em{font-style:italic;color:#493C32}.dk h2 em,.dk h1 em{color:#C5B6A1}
.ey{font:500 13px/1 Manrope;letter-spacing:.2em;text-transform:uppercase;color:#7A6443;display:flex;align-items:center;gap:14px}
.ey:before{content:"";width:34px;height:1px;background:#A18A64}
.dk .ey{color:#A18A64}
.lead{font-size:20px;line-height:1.65;color:#3E3229}.dk .lead{color:rgba(245,241,233,.82)}
.n{position:absolute;right:80px;bottom:40px;font:italic 400 16px 'Cormorant Garamond';color:#A18A64}
.logo{position:absolute;left:80px;bottom:36px;height:34px}
.ph{position:absolute;overflow:hidden;background:#23372E}.ph img{width:100%;height:100%;object-fit:cover;display:block}
.figs{display:flex;border-top:1px solid rgba(73,60,50,.2);border-bottom:1px solid rgba(73,60,50,.2)}
.figs div{flex:1;padding:20px 0}.figs div+div{border-left:1px solid rgba(73,60,50,.2);padding-left:28px}
.figs b{display:block;font:300 58px/1 'Cormorant Garamond';color:#23372E}
.figs span{display:block;margin-top:10px;font:500 13px Manrope;letter-spacing:.14em;text-transform:uppercase;color:#554B42}
.dk .figs,.dk .figs div+div{border-color:rgba(245,241,233,.22)}.dk .figs b{color:#F5F1E9}.dk .figs span{color:#C5B6A1}
.led{border-top:1px solid #23372E;margin-top:30px}
.led .r{display:grid;grid-template-columns:230px 1fr 1fr;gap:26px;padding:17px 0;border-bottom:1px solid rgba(73,60,50,.18);align-items:baseline}
.led dt{font:500 13px Manrope;letter-spacing:.14em;text-transform:uppercase;color:#554B42}
.led dd{margin:0;font:400 30px/1.15 'Cormorant Garamond';color:#23372E}
.led p{margin:0;font-size:16px;color:#554B42}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;border-top:1px solid rgba(73,60,50,.2);padding-top:22px;margin-top:28px}
.facts b{display:block;font:300 36px/1 'Cormorant Garamond';color:#23372E}.facts span{font-size:14px;color:#554B42}
.model{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid #23372E;margin-top:34px}
.model>div{padding:26px 34px 0 0}.model>div+div{border-left:1px solid rgba(73,60,50,.18);padding-left:34px}
.model h3{font-size:30px;margin-bottom:12px}.model li{list-style:none;display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1px solid rgba(73,60,50,.14);font-size:16.5px}
.model li i{font-style:normal;font:500 12px Manrope;letter-spacing:.12em;text-transform:uppercase;color:#7A6443;white-space:nowrap}
.model ul{margin:0;padding:0}
.docs{columns:2;column-gap:40px;margin:0;padding:0}.docs li{list-style:none;break-inside:avoid;padding:10px 0;border-bottom:1px solid rgba(73,60,50,.16);font:400 21px/1.25 'Cormorant Garamond';color:#23372E;display:flex;gap:14px}
.docs li span{font:500 12px/2.1 Manrope;color:#7A6443}
.steps{display:grid;grid-template-columns:repeat(5,1fr);border-top:1px solid #23372E;margin-top:40px}
.steps>div{padding:24px 18px 0 0}.steps>div+div{border-left:1px solid rgba(73,60,50,.18);padding-left:18px}
.steps b{display:block;font:300 44px/1 'Cormorant Garamond';color:#A18A64;margin-bottom:16px}.steps h3{font-size:25px;margin-bottom:8px}.steps p{margin:0;font-size:15.5px;color:#554B42}
.el{display:flex;justify-content:space-between;border-top:1px solid rgba(245,241,233,.22);padding-top:20px;margin-top:30px}
.el span{font:italic 400 32px 'Cormorant Garamond';color:#C5B6A1}
.legal{position:absolute;left:80px;right:520px;bottom:30px;font-size:12px;line-height:1.55;color:rgba(245,241,233,.6)}
.contact{margin-top:22px;display:grid;gap:0;border-top:1px solid rgba(245,241,233,.22);max-width:620px}
.contact div{display:flex;justify-content:space-between;padding:12px 0;border-bottom:1px solid rgba(245,241,233,.22);font-size:19px}
.contact span{font:500 13px Manrope;letter-spacing:.16em;text-transform:uppercase;color:#A18A64}
'''


def ph(name, style):
    return '<div class="ph" style="%s"><img src="file://%s/%s.jpg"></div>' % (style, IMG, name)


def deck(l):
    t = T[l]
    logo_d = '<img class="logo" src="file://%s/logo-dark.png">' % IMG
    logo_w = '<img class="logo" src="file://%s/logo-white.png">' % IMG
    S = []
    # 1 cover
    S.append('<section class="s">%s<img src="file://%s/logo-dark.png" style="position:absolute;left:80px;top:46px;height:40px"><div style="position:absolute;left:80px;top:108px;width:560px">'
             '<div class="ey">%s</div><h1 style="font-size:78px;line-height:.98;margin:30px 0 26px">%s<br><em>%s</em></h1>'
             '<p class="lead" style="margin:0 0 34px">%s</p><div class="figs"><div><b>49%%</b><span>%s</span></div><div><b>$250,000</b><span>%s</span></div></div>'
             '<p style="margin-top:22px;font-size:14px;color:#554B42">%s</p></div></section>' % (
                 ph('hero-terraces', 'right:0;top:0;width:560px;height:720px'), IMG, t['kicker'], t['h1'], t['h1b'], t['lead'], t['own'], t['price'], t['conf']))
    # 2 opportunity
    rows = ''.join('<div class="r"><dt>%s</dt><dd>%s</dd><p>%s</p></div>' % r for r in t['rows'])
    S.append('<section class="s"><div class="pad"><div class="ey">01</div><h2 style="margin-top:22px">%s <em>%s</em></h2><dl class="led">%s</dl></div><span class="n">02</span></section>' % (t['s1'], t['s1b'], rows))
    # 3 business
    facts = ''.join('<div><b>%s</b><span>%s</span></div>' % f for f in t['facts'])
    S.append('<section class="s alt">%s<div style="position:absolute;left:640px;right:80px;top:90px"><div class="ey">02</div>'
             '<h2 style="margin:22px 0 24px">%s <em>%s</em></h2><p class="lead">%s</p><div class="facts">%s</div></div><span class="n">03</span></section>' % (
                 ph('tea-room', 'left:80px;top:64px;width:480px;height:592px'), t['s2'], t['s2b'], t['p2'], facts))
    # 4 plans
    S.append('<section class="s"><div class="pad"><div class="ey">03</div><h2 style="margin-top:22px">%s</h2><p style="margin-top:12px;color:#554B42">%s</p></div>'
             '<div style="position:absolute;left:80px;right:80px;top:250px;bottom:70px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:380px;gap:24px">'
             '<div style="background:#fff;border:1px solid rgba(73,60,50,.18);padding:14px;min-height:0;overflow:hidden"><img src="file://%s/plan-ground.jpg" style="width:100%%;height:100%%;object-fit:contain"></div>'
             '<div style="background:#fff;border:1px solid rgba(73,60,50,.18);padding:14px;min-height:0;overflow:hidden"><img src="file://%s/plan-upper.jpg" style="width:100%%;height:100%%;object-fit:contain"></div></div>'
             '<span class="n">04</span></section>' % (t['s3'], t['p3'], IMG, IMG))
    # 5 rituals (dark)
    el = ''.join('<span>%s</span>' % e for e in t['el'])
    S.append('<section class="s dk">%s%s<div style="position:absolute;left:80px;top:90px;width:560px"><div class="ey">04</div>'
             '<h2 style="margin:22px 0 24px">%s <em>%s</em></h2><p class="lead">%s</p><div class="el">%s</div></div>%s<span class="n">05</span></section>' % (
                 ph('ritual-table', 'right:330px;top:64px;width:260px;height:592px'), ph('tea-jars', 'right:80px;top:64px;width:230px;height:592px'),
                 t['s4'], t['s4b'], t['p4'], el, logo_w))
    # 6 space
    S.append('<section class="s"><div class="pad"><div class="ey">05</div><h2 style="margin-top:22px">%s <em>%s</em></h2><p style="margin-top:10px;color:#554B42">%s</p></div>%s%s%s%s<span class="n">06</span></section>' % (
        t['s5'], t['s5b'], t['p5'], ph('tea-room-wide', 'left:80px;top:250px;width:470px;height:400px'), ph('spa-front', 'left:570px;top:250px;width:200px;height:400px'),
        ph('lounge-wide', 'left:790px;top:250px;width:200px;height:400px'), ph('reception', 'left:1010px;top:250px;width:190px;height:400px')))
    # 7 model
    li = lambda xs: ''.join('<li>%s<i>%s</i></li>' % x for x in xs)
    S.append('<section class="s alt"><div class="pad"><div class="ey">06</div><h2 style="margin-top:22px">%s</h2><p class="lead" style="margin-top:8px">%s</p>'
             '<div class="model"><div><h3>%s</h3><ul>%s</ul></div><div><h3>%s</h3><ul>%s</ul></div></div></div><span class="n">07</span></section>' % (
                 t['s6'], t['p6'], t['faces'], li(t['fl']), t['partner'], li(t['pl'])))
    # 8 price + documents
    docs = ''.join('<li><span>%02d</span>%s</li>' % (i + 1, d) for i, d in enumerate(t['docs']))
    S.append('<section class="s"><div class="pad" style="right:700px"><div class="ey">07</div><h2 style="margin:22px 0 26px">%s <em>%s</em></h2>'
             '<div class="figs" style="flex-direction:column"><div><b>$250,000</b><span>%s</span></div><div style="border-left:0;padding-left:0;border-top:1px solid rgba(73,60,50,.2)"><b>≈ $510,000</b><span>%s</span></div></div>'
             '<p style="margin-top:22px;font-size:16px;color:#3E3229">%s</p></div>'
             '<div style="position:absolute;left:640px;right:80px;top:64px"><div class="ey">%s</div><ul class="docs" style="margin-top:26px">%s</ul></div><span class="n">08</span></section>' % (
                 t['s7'], t['s7b'], t['v1'], t['v2'], t['p7'], t['s7c'], docs))
    # 9 founders
    vids = ''.join('<div style="display:flex;justify-content:space-between;padding:13px 0;border-bottom:1px solid rgba(73,60,50,.18)"><span style="font:500 13px Manrope;letter-spacing:.14em;text-transform:uppercase;color:#7A6443">%s</span><span>%s</span></div>' % v for v in t['vids'])
    S.append('<section class="s alt">%s<div style="position:absolute;left:640px;right:80px;top:96px"><div class="ey">08</div>'
             '<h2 style="margin:22px 0 24px">%s</h2><p class="lead">%s</p><p style="margin:26px 0 4px;font:500 13px Manrope;letter-spacing:.16em;text-transform:uppercase;color:#554B42">%s</p>'
             '<div style="border-top:1px solid rgba(73,60,50,.18)">%s</div></div><span class="n">09</span></section>' % (
                 ph('founders', 'left:80px;top:64px;width:480px;height:592px;filter:grayscale(1)'), t['s8'], t['p8'], t['vid'], vids))
    # 10 process
    st = ''.join('<div><b>%s</b><h3>%s</h3><p>%s</p></div>' % (['I', 'II', 'III', 'IV', 'V'][i], a, b) for i, (a, b) in enumerate(t['steps']))
    S.append('<section class="s"><div class="pad"><div class="ey">09</div><h2 style="margin-top:22px">%s <em>%s</em></h2><p class="lead" style="margin-top:10px">%s</p><div class="steps">%s</div></div><span class="n">10</span></section>' % (
        t['s9'], t['s9b'], t['p9'], st))
    # 11 contact (dark)
    S.append('<section class="s dk">%s<div style="position:absolute;left:80px;top:56px;width:640px"><div class="ey">10</div>'
             '<h2 style="margin:18px 0 16px;font-size:58px">%s <em>%s</em></h2><p class="lead">%s</p><div class="contact">'
             '<div><span>WhatsApp</span>+62 821 4708 7927</div><div><span>Telegram</span>@thefaces2025</div><div><span>E-mail</span>info@thefacespeace.com</div>'
             '<div><span>Web</span>thefacespeace.com</div></div></div><p class="legal">THE FACES PARTNERS · Bali, Indonesia. %s</p></section>' % (
                 ph('sunrise', 'right:0;top:0;width:440px;height:720px;opacity:.85'), t['s10'], t['s10b'], t['p10'], t['legal']))
    return '<!doctype html><html lang="%s"><head><meta charset="utf-8">%s<style>%s</style></head><body>%s</body></html>' % (l, FONTS, CSS, ''.join(S))


def jpegs():
    """JPEG copies of the photos: Chromium embeds JPEG as it is, so the PDF stays small enough for WhatsApp and e-mail."""
    from PIL import Image
    global IMG
    src, dst = IMG, os.path.join(D, '_img')
    os.makedirs(dst, exist_ok=True)
    for f in os.listdir(src):
        n, ext = os.path.splitext(f)
        if ext == '.webp':
            im = Image.open(os.path.join(src, f)).convert('RGB')
            im.thumbnail((1300, 1300))
            im.save(os.path.join(dst, n + '.jpg'), quality=80, optimize=True, progressive=True)
        elif ext == '.png':
            Image.open(os.path.join(src, f)).save(os.path.join(dst, f))
    IMG = dst


if __name__ == '__main__':
    jpegs()
    for l in ('en', 'ru'):
        html = os.path.join(D, 'deck-%s.html' % l)
        open(html, 'w', encoding='utf-8').write(deck(l))
        pdf = os.path.join(OUT, 'THE-FACES-PARTNERS-Ubud-49-%s.pdf' % l.upper())
        subprocess.run(['node', os.path.join(D, 'pdf.js'), html, pdf], check=True)
        print(os.path.relpath(pdf, D))
