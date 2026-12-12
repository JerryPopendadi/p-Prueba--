# -*- coding: utf-8 -*-
"""THE FACES PARTNERS · four Ubud landings v2 (EN default + RU), one simulator model, shared assets.

  python3 build_landings.py

Writes:
  ubud-lifestyle/ … ubud-family/index.html + index.html   static preview (drafts, noindex)
  ../plugin/thefaces-ubud-landings/                        WordPress plugin (pages/*.html + assets)
  ../plugin/thefaces-ubud-landings.zip                     ready to upload: Plugins → Add New → Upload
"""
import json
import os
import shutil
import zipfile

D = os.path.dirname(os.path.abspath(__file__))
PLUG = os.path.join(D, '..', 'plugin', 'thefaces-ubud-landings')
A = '%%A%%'   # asset base, replaced per target


LANGS = ['en', 'es', 'ru', 'uk', 'ar', 'zh', 'ja', 'th', 'fr', 'de']
LANG_NAMES = {'en': 'English', 'es': 'Español', 'ru': 'Русский', 'uk': 'Українська', 'ar': 'العربية', 'zh': '中文', 'ja': '日本語', 'th': 'ไทย', 'fr': 'Français', 'de': 'Deutsch'}
CUR = 'en'
TR = {}
SEEN = []
PATCH = {}


def load_tr():
    PATCH.update(json.load(open(os.path.join(D, 'i18n', 'patch.json'), encoding='utf-8')))
    src = json.load(open(os.path.join(D, 'i18n', 'strings.json'), encoding='utf-8'))
    for l in LANGS[1:]:
        if l == 'ru':
            continue
        f = os.path.join(D, 'i18n', l + '.json')
        if os.path.exists(f):
            arr = json.load(open(f, encoding='utf-8'))
            assert len(arr) == len(src), (l, len(arr), len(src))
            TR[l] = dict(zip(src, arr))


def tt(en, ru):
    if en in PATCH:
        return en if CUR == 'en' else PATCH[en].get(CUR, en)
    if en not in SEEN:
        SEEN.append(en)
    if CUR == 'en':
        return en
    if CUR == 'ru':
        return ru
    return TR.get(CUR, {}).get(en, en)


def t(en, ru, tag='span', cls='', attrs=''):
    return '<%s%s%s>%s</%s>' % (tag, (' class="%s"' % cls) if cls else '', attrs, tt(en, ru), tag)


def opt(value, en, ru, sel=False):
    return '<option value="%s"%s>%s</option>' % (value, ' selected' if sel else '', tt(en, ru))


def eb(en, ru):
    return '<span class="eb">%s</span>' % t(en, ru)


def img(name, alt, cap_en='', cap_ru='', cls='', lazy=True):
    cap = '<figcaption>%s</figcaption>' % t(cap_en, cap_ru) if cap_en else ''
    return '<figure class="%s"><img src="%s/img/%s" alt="%s"%s>%s</figure>' % (cls, A, name, alt, ' loading="lazy"' if lazy else '', cap)


def badge(s):
    return '<span class="badge %s">%s</span>' % (s, t('Published', 'Опубликовано') if s == 'pub' else t('To agree', 'Согласовать'))


# ---------------------------------------------------------------- shared blocks

def DISCLAIMER_F():
    return t(
    'Information only. Not a public offer and not an offer of securities. Simulator figures are editable assumptions, not forecasts or reported results. '
    'Profit varies, distributions can be zero and capital can be lost. Terms are set only in a signed agreement after due diligence and only where permitted by the applicable law.',
    'Только для информации. Не публичная оферта и не предложение ценных бумаг. Цифры в калькуляторе — редактируемые допущения, а не прогноз и не отчётные данные. '
    'Прибыль меняется, выплаты могут быть нулевыми, капитал может быть потерян. Условия фиксируются только в подписанном соглашении после проверки и только там, где это допускает применимое право.', 'p', 'tiny')

def SRC_OFFICIAL_F():
    return t('Source: THE FACES Ubud offer page (thefacespeace.com) and salon page (thefacesbali.com), as published. Not independently verified.',
                 'Источник: страница предложения THE FACES Ubud (thefacespeace.com) и страница салона (thefacesbali.com), как опубликовано. Независимо не проверялось.', 'span', 'src')


def top(cta_en, cta_ru, target):
    return ('<div class="prog"></div><header class="top"><div class="c"><a class="brand" href="#"><img src="%s/img/logo-dark.png" alt="THE FACES"><small>PARTNERS</small></a>'
            '<div class="topr"><label class="lang"><span class="sr">Language</span><select data-langsel aria-label="Language">%%%%LANGSEL%%%%</select></label>'
            '<a class="btn" href="#%s" data-cta="top">%s</a></div></div></header>') % (A, target, t(cta_en, cta_ru))


def snav(items):
    return '<nav class="snav" aria-label="Sections"><div class="c">%s</div></nav>' % ''.join(
        '<a href="#%s">%s</a>' % (i, t(en, ru)) for i, en, ru in items)


def foot(sticky_en, sticky_ru, target):
    return ('<footer class="foot"><div class="c"><img src="%s/img/logo-white.png" alt="THE FACES">'
            '<p>THE FACES PARTNERS · Ubud, Bali · info@thefacespeace.com · WhatsApp +62 821 4708 7927 · Telegram @thefaces2025</p>%s'
            '<p class="tiny">%s</p></div></footer>'
            '<div class="sticky"><a class="btn wa" href="https://wa.me/6282147087927" data-wa data-cta="sticky_whatsapp" target="_blank" rel="noopener">%s<span>WhatsApp</span></a>'
            '<a class="btn tg" href="https://t.me/thefaces2025" data-cta="sticky_telegram" target="_blank" rel="noopener">%s<span>Telegram</span></a><a class="btn" href="#%s" data-cta="sticky">%s</a></div>'
            '<div class="float"><a href="https://wa.me/6282147087927" data-wa data-cta="float_whatsapp" target="_blank" rel="noopener" aria-label="WhatsApp">%s</a>'
            '<a href="https://t.me/thefaces2025" data-cta="float_telegram" target="_blank" rel="noopener" aria-label="Telegram" class="t">%s</a></div>') % (
        A, DISCLAIMER_F(),
        t('Market references are seller listings reviewed on 9 December 2026; IDR converted at an assumed 16,000 IDR/USD. Photos and video: THE FACES Ubud.',
          'Рыночные ориентиры — объявления продавцов, просмотренные 9 декабря 2026 г.; пересчёт по допущению 16 000 IDR/USD. Фото и видео: THE FACES Ubud.'),
        WA_SVG, TG_SVG, target, tt('Request', ''), WA_SVG.replace('"16"', '"26"'), TG_SVG.replace('"16"', '"24"'))


def kpis(items, light=False):
    return '<div class="kpis">%s</div>' % ''.join('<div><b>%s</b>%s</div>' % (v, t(en, ru)) for v, en, ru in items)


def KPI_BASE_F():
    return [('USD 250,000', 'proposed entry price (published)', 'предлагаемая цена входа'),
            ('≤ 49%', 'of the shares', 'акций'),
            ('≈ 169 m²', 'two floors, equipped', 'два этажа, с оборудованием'),
            (t('~3 yrs', '~3 года'), 'operating in Ubud', 'работы в Убуде'),
            ('2013', "founders' first salon in Bali", 'первый салон основателей на Бали')]


def facts_note():
    return '<p class="tiny" style="margin-top:14px">%s %s</p>' % (
        t('The ~3 years refer to this Ubud location; 2013 refers to the founders’ track record in Bali.',
          '«~3 года» — возраст салона в Убуде; 2013 — опыт основателей на Бали.'), SRC_OFFICIAL_F())


def gallery(items):
    return '<div class="gal rv">%s</div>' % ''.join(img(n, alt, en, ru) for n, alt, en, ru in items)


GAL = [('tea-room.jpg', 'Tea and ritual room', 'Tea ritual room', 'Чайная комната'),
       ('reel-teas.jpg', 'Guest with five-element teas', 'Five-element teas', 'Чаи пяти стихий'),
       ('reel-massage.jpg', 'Face treatment', 'Signature treatments', 'Авторские процедуры'),
       ('lounge-gold.jpg', 'Lounge', 'Lounge', 'Лаунж'),
       ('reel-therapist.jpg', 'Therapist at work', 'Trained team', 'Обученная команда'),
       ('reel-reception.jpg', 'Reception', 'Reception', 'Ресепшн'),
       ('ritual-water.jpg', 'Flower water ritual', 'Welcome ritual', 'Ритуал встречи'),
       ('ubud-aerial.jpg', 'Ubud from above', 'Ubud, Bali', 'Убуд, Бали')]


def media():
    ru = CUR in ('ru', 'uk')
    yt = 'uaOdDmGgYvE' if ru else 'M43ffm_eK9o'
    fl = 'ru' if ru else 'en'
    return ('<div class="media rv">'
            '<figure><button type="button" class="yt" data-yt="%s" aria-label="%s">'
            '<img src="%s/img/founders.jpg" alt="Anna and Evgenii Dubinin" loading="lazy"><span class="play" aria-hidden="true"></span></button>'
            '<figcaption>%s</figcaption></figure>'
            '<figure><video controls playsinline preload="none" poster="%s/img/film-%s.jpg" src="%s/video/film-%s.mp4"></video>'
            '<figcaption>%s</figcaption></figure></div>') % (
        yt, tt('Play video', 'Смотреть видео'), A, t('The founders tell the story of THE FACES (YouTube)', 'Основатели рассказывают о THE FACES (YouTube)'),
        A, fl, A, fl, t('Short film: a spa that already works', 'Короткий фильм: спа, который уже работает'))


def video_tour(en, ru):
    return ('<figure class="rv" style="max-width:420px;margin:0 auto"><video data-auto muted loop playsinline preload="none" poster="%s/img/tour-poster.jpg" '
            'style="width:100%%;aspect-ratio:9/16;object-fit:cover;display:block;background:#0F1A14" src="%s/tour.mp4"></video>'
            '<figcaption>%s</figcaption></figure>') % (A, A, t(en, ru))


def founders(dark=False):
    return ('<div class="founders rv"><img src="%s/img/founders.jpg" alt="Anna and Evgenii Dubinin" loading="lazy"><div>%s%s%s'
            '<div class="tl"><div><b>2013</b>%s</div><div><b>~3 %s</b>%s</div><div><b>%s</b>%s</div></div></div></div>') % (
        A, eb('The founders', 'Основатели'),
        t('Anna and Evgenii Dubinin', 'Анна и Евгений Дубинины', 'h3'),
        t('More than 20 years creating and running beauty and wellness concepts. Anna leads the concept, rituals, brand and guest experience; Evgenii leads build-out, equipment and operations. You speak with them directly, without intermediaries.',
          'Более 20 лет создают и ведут бьюти- и wellness-концепции. Анна отвечает за концепцию, ритуалы, бренд и опыт гостей; Евгений — за строительство, оборудование и операционную работу. Вы говорите с ними напрямую, без посредников.', 'p'),
        t('first salon in Bali', 'первый салон на Бали'), t('yrs', 'года'), t('THE FACES Ubud operating', 'работает THE FACES Ubud'),
        t('Today', 'Сегодня'), t('Ubud and Sanur, brand and management with the founders', 'Убуд и Санур; бренд и управление — у основателей'))


STEPS = [('Private call', 'Личный звонок', '30 minutes with the founders.', '30 минут с основателями.'),
         ('Visit', 'Визит', 'As a guest, or a live video walk-through.', 'Как гость или видеопрогулка онлайн.'),
         ('NDA', 'NDA', 'Before any figures are shared.', 'До того, как вы увидите цифры.'),
         ('Due diligence', 'Проверка', 'Accounts, lease, licences, company, with your lawyer.', 'Отчётность, аренда, лицензии, компания — с вашим юристом.'),
         ('Agreement', 'Соглашение', 'Partner agreement and entry into the PT PMA before a notary.', 'Партнёрское соглашение и вход в PT PMA у нотариуса.')]


def steps():
    return '<div class="steps rv">%s</div>' % ''.join('<div>%s%s</div>' % (t(a, b, 'h4'), t(c, d, 'p')) for a, b, c, d in STEPS)


def faq(items):
    return '<div class="faq rv">%s</div>' % ''.join('<details><summary>%s</summary>%s</details>' % (t(q, qr), t(a, ar, 'p')) for q, qr, a, ar in items)


FAQ_COMMON = [
    ('Is a return guaranteed?', 'Гарантирован ли доход?',
     'No. Profit changes month to month and capital can be lost. In Ubud the real accounts are shown under an NDA so you can judge for yourself.',
     'Нет. Прибыль меняется от месяца к месяцу, капитал может быть потерян. Реальную отчётность салона в Убуде показывают по NDA, чтобы вы могли оценить сами.'),
    ('Can a foreigner be a partner in Bali?', 'Может ли иностранец быть партнёром на Бали?',
     'Yes, through an Indonesian company with foreign shareholders (PT PMA). We explain the structure on the call and your lawyer can verify it.',
     'Да, через индонезийскую компанию с иностранными акционерами (PT PMA). Структуру объясним на звонке, ваш юрист может её проверить.'),
    ('Do I have to run the spa?', 'Нужно ли мне управлять спа?',
     'No. THE FACES runs the daily operation. Your rights to information and votes are written in the partnership agreement.',
     'Нет. Ежедневную работу ведёт THE FACES. Ваши права на информацию и голосование прописываются в партнёрском соглашении.'),
    ('What happens after I send the form?', 'Что происходит после отправки формы?',
     'We read it personally and reply, usually within 24 hours, with a link to book a call with the founders.',
     'Мы читаем запрос лично и отвечаем, обычно в течение 24 часов, со ссылкой на звонок с основателями.'),
]


def terms_table():
    rows = [
        (t('Proposed entry price (published)', 'Предлагаемая цена входа (опубликована)'), 'USD 250,000', t('Asking price; final terms set in the agreement', 'Запрашиваемая цена; итоговые условия — в соглашении'), 'pub'),
        (t('Shares', 'Доля в капитале'), t('up to 49%', 'до 49%'), t('Equity percentage', 'Процент акций'), 'pub'),
        (t('Profit share', 'Доля прибыли'), t('up to 50%', 'до 50%'), t('A separate percentage, subject to the final terms', 'Отдельный процент, по итоговым условиям'), 'pub'),
        (t('Distributions', 'Выплаты'), t('monthly', 'ежемесячно'), t('Subject to performance and to the agreement', 'Зависят от результатов и соглашения'), 'pub'),
        (t('Reporting', 'Отчётность'), t('monthly financial report', 'ежемесячный финансовый отчёт'), t('Contents and audit right to agree', 'Содержание и право на аудит — согласовать'), 'agr'),
        (t('Brand and management', 'Бренд и управление'), t('stay with the founders', 'остаются у основателей'), t('THE FACES runs daily operations', 'Операционную работу ведёт THE FACES'), 'pub'),
    ]
    tr = ''.join('<tr><td data-h="">%s</td><td class="n" data-h="">%s</td><td class="wide" data-h="">%s<div style="margin-top:6px">%s</div></td></tr>' % (a, b, c, badge(s)) for a, b, c, s in rows)
    return ('<div class="tw rv"><table class="stack"><thead><tr><th>%s</th><th class="n">%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div>%s'
            % (t('Term', 'Условие'), t('Published', 'Опубликовано'), t('Note', 'Комментарий'), tr, SRC_OFFICIAL_F()))


def implied():
    return ('<div class="card feat rv">%s<div class="stat" style="border:0;padding:0"><b>USD 510,204</b></div>'
            '<div class="bar" style="margin-top:16px"><i style="width:49%%"></i></div><div class="barlab"><span>%s</span><span>%s</span></div>'
            '<p class="small" style="margin-top:12px">%s</p></div>') % (
        eb('Implied value at the asking price', 'Подразумеваемая стоимость по запрашиваемой цене'),
        t('49% = USD 250,000', '49% = 250 000 USD'), t('100% implied', '100% подразумеваемо'),
        t('USD 250,000 ÷ 49% = the value of 100% of Ubud’s equity implied by the asking price. Not an independent valuation, not a price for 100% and not a value of the THE FACES brand or group.',
          '250 000 USD ÷ 49% = стоимость 100% капитала салона в Убуде, которая следует из запрашиваемой цены. Не независимая оценка, не цена 100% и не стоимость бренда или группы THE FACES.'))


# ---------------------------------------------------------------- simulator

def ctrl(name, en, ru, value, kind='input', options=None, rng=None):
    lab = '<em>%s</em>%s' % (t('Editable assumption', 'Редактируемое допущение'), t(en, ru))
    if kind == 'select':
        return '<label>%s<select data-in="%s">%s</select></label>' % (lab, name, ''.join(options))
    r = '<input type="range" data-sync="%s" min="%s" max="%s" step="%s" value="%s" aria-label="%s">' % ((name,) + rng + (value, en)) if rng else ''
    return '<label>%s<input data-in="%s" type="number" inputmode="decimal" value="%s" step="any">%s</label>' % (lab, name, value, r)


def simulator(depth, sid):
    ctrls = ''.join([
        ctrl('right', 'Partner’s economic right', 'Экономическое право партнёра', '', 'select',
             [opt('50', '50% (profit share, published)', '', True), opt('49', '49% (cautious: equity share)', '')]),
        ctrl('ratio', 'Share of profit distributed, %', 'Доля прибыли к выплате, %', 100, rng=('0', '100', '5')),
        ctrl('margin', 'Distributable margin on revenue, %', 'Распределяемая маржа от выручки, %', 22, rng=('5', '45', '1')),
        ctrl('fx', 'Exchange rate, IDR per USD', 'Курс, IDR за 1 USD', 16000),
        ctrl('price', 'Entry price tested', 'Тестируемая цена входа', '', 'select',
             [opt('250000', 'USD 250,000 (published)', '250 000 USD (опубликовано)', True),
              opt('200000', 'USD 200,000 (test)', '200 000 USD (тест)'), opt('150000', 'USD 150,000 (test)', '150 000 USD (тест)')]),
    ])
    margin_note = t('The margin should already cover salaries, rent, consumables, marketing, utilities, business taxes, debt service and reserves.',
                    'Маржа должна уже учитывать зарплаты, аренду, расходные материалы, маркетинг, коммунальные платежи, налоги бизнеса, обслуживание долга и резервы.', 'p', 'tiny')
    if depth == 'short':
        ctrl_block = '<details class="more" style="margin:0;border:0;padding:0"><summary>%s</summary><div class="ctrls" style="margin-top:14px">%s</div>%s</details>' % (
            tt('Edit the assumptions · profit share <span data-out="right">50%</span> · <span data-out="ratio">100%</span> distributed · margin <span data-out="margin">22%</span> · 16,000 IDR/USD', ''), ctrls, margin_note)
    else:
        ctrl_block = '<div class="ctrls">%s</div>%s' % (ctrls, margin_note)

    scen = ''
    for p, en, ru in [(15000, 'Scenario A · slower', 'Сценарий A · слабее'), (25000, 'Scenario B · presentation example', ''), (30000, 'Scenario C · stronger', 'Сценарий C · сильнее')]:
        scen += ('<div class="card" data-scen><h4>%s</h4><label class="small" style="display:block">%s'
                 '<input data-in="profit" type="number" inputmode="decimal" value="%d" step="any"></label>'
                 '<div class="small" style="margin-top:14px">%s</div><div class="big" data-out="m"></div>'
                 '<div class="bar"><i></i></div><div class="barlab"><span>%s <b data-out="share"></b></span><span>%s</span></div>'
                 '<div class="row"><span>%s</span><b data-out="a"></b></div>'
                 '<div class="row"><span>%s</span><b data-out="pb"></b></div>'
                 '<div class="row"><span>%s</span><b data-out="s50"></b></div></div>') % (
            t(en, ru), t('Spa net profit per month, USD (assumption)', ''), p,
            t('Partner payout per month', 'Выплата партнёру в месяц'),
            t('of profit to the partner', 'прибыли — партнёру'), t('rest: reserves and other owners', 'остальное: резервы и др. владельцы'),
            t('Per year', 'В год'), t('Simple payback', 'Простая окупаемость'),
            t('Cautious case: 49% right, 80% distributed', ''))
    pane1 = ('<div class="pane" id="%s-p1" role="tabpanel">%s<div class="scen">%s</div>'
             '<p class="tiny" style="margin-top:14px">%s</p></div>') % (
        sid, t('Example inputs, not reported results. Replace them with figures from the accounts reviewed under NDA.',
               'Примерные значения, а не отчётные данные. Замените их цифрами из отчётности, полученной по NDA.', 'p', 'note'), scen,
        t('Partner payout = max(0, distributable profit × share distributed × economic right). Simple payback = entry price ÷ annual payout; it assumes the same payout repeats every year and ignores taxes, fees, timing and exit value. With a zero payout it shows “No calculation”.',
          'Выплата партнёру = max(0; распределяемая прибыль × доля к выплате × экономическое право). Простая окупаемость = цена входа ÷ годовая выплата; предполагается, что выплата повторяется каждый год, без учёта налогов, комиссий, сроков и стоимости выхода. При нулевой выплате — «Без расчёта».'))

    rows = ''.join(('<tr class="tg%s" data-target><td data-h="USD"><input data-in="target" type="number" inputmode="decimal" value="%d" step="any"></td>'
                    '<td class="n" data-h="USD" data-out="dist"></td><td class="n" data-h="USD" data-out="revusd"></td><td class="n" data-h="IDR" data-out="revidr"></td></tr>')
                   % (' sel' if v == 12500 else '', v) for v in (7500, 10000, 12500))
    pane2 = ('<div class="pane" id="%s-p2" role="tabpanel" hidden>%s<div class="simgrid"><div><div class="tw"><table class="stack"><thead><tr>'
             '<th>%s</th><th class="n">%s</th><th class="n">%s</th><th class="n">%s</th></tr></thead><tbody>%s</tbody></table></div>'
             '<p class="tiny" style="margin-top:12px">%s</p></div>'
             '<div class="chart"><h4>%s</h4><p class="sub">%s</p><svg data-chart="bridge" role="img" aria-label="Revenue to partner payout"></svg></div></div></div>') % (
        sid, t('Work backwards from a monthly payout target to the turnover Ubud would need. Targets are hypothetical inputs. Click a row to see its bridge.',
               'Расчёт в обратную сторону: от целевой ежемесячной выплаты партнёру к выручке, которая понадобилась бы салону. Цели — гипотетические значения. Нажмите на строку, чтобы увидеть её разбивку.', 'p', 'note'),
        t('Monthly payout target', 'Целевая выплата в месяц'), t('Profit needed before distribution', 'Нужная прибыль до выплаты'),
        t('Revenue needed, USD', 'Нужная выручка, USD'), t('Revenue needed, IDR', 'Нужная выручка, IDR'), rows,
        t('Required profit = target ÷ (share distributed × economic right). Required revenue = required profit ÷ distributable margin.',
          'Нужная прибыль = цель ÷ (доля к выплате × экономическое право). Нужная выручка = нужная прибыль ÷ распределяемая маржа.'),
        t('From monthly revenue to the partner', 'От месячной выручки к партнёру'),
        t('Selected row · editable assumptions', 'Выбранная строка · редактируемые допущения'))

    tabs = [('p1', 'How much would the partner receive?', 'Сколько получил бы партнёр?'),
            ('p2', 'What would Ubud need to turn over?', 'Какую выручку должен сделать салон?')]
    pane3 = ''
    if depth == 'full':
        tabs.append(('p3', '12 months and stress test', '12 месяцев и стресс-тест'))
        mixed = [7500, 7500, 12500, 12500, 12500, 12500, 12500, 12500, 15000, 15000, 15000, 15000]
        ne = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        nr = ['Янв', 'Фев', 'Мар', 'Апр', 'Май', 'Июн', 'Июл', 'Авг', 'Сен', 'Окт', 'Ноя', 'Дек']
        mrows = ''.join(('<tr data-month><td data-h="">%s</td><td class="n" data-h="USD"><input type="number" inputmode="decimal" value="%d" step="any"></td>'
                         '<td class="n" data-h="USD" data-out="dist"></td><td class="n" data-h="IDR" data-out="revidr"></td></tr>') % (t(e, r), v)
                        for e, r, v in zip(ne, nr, mixed))
        pane3 = ('<div class="pane" id="%s-p3" role="tabpanel" hidden>'
                 '<div class="presets"><button type="button" data-preset="mixed" class="on">%s</button><button type="button" data-preset="p6">USD 7,500 × 12</button>'
                 '<button type="button" data-preset="p8">USD 12,500 × 12</button><button type="button" data-preset="p10">USD 15,000 × 12</button><button type="button" data-preset="stress">%s</button></div>'
                 '<div class="note" data-stress hidden>%s</div>'
                 '<div class="totals" style="margin:0 0 16px"><div class="card">%s<div class="big" data-out="ytotal"></div></div>'
                 '<div class="card">%s<div class="big" data-out="ypb"></div><div class="small">%s <b data-out="price"></b></div></div>'
                 '<div class="card">%s<div class="big" style="font-size:22px" data-out="yrev"></div></div></div>'
                 '<div class="simgrid"><div class="chart"><h4>%s</h4><p class="sub">%s</p><svg data-chart="months" role="img" aria-label="Monthly payouts"></svg>'
                 '<div class="legend"><span><i style="background:#405B4A"></i>USD 7,500</span><span><i style="background:#263A30"></i>USD 12,500</span><span><i style="background:#B29A70"></i>USD 15,000</span></div></div>'
                 '<div class="tw"><table class="stack"><thead><tr><th>%s</th><th class="n">%s</th><th class="n">%s</th><th class="n">%s</th></tr></thead><tbody>%s</tbody></table></div></div>'
                 '<p class="tiny" style="margin-top:12px">%s</p></div>') % (
            sid, t('Mixed example', 'Смешанный пример'), t('Stress: loss, zero payout', 'Стресс: убыток, выплата ноль'),
            t('Stress scenario: the business makes a loss (for example, distributable profit of −USD 3,000 a month). The payout formula floors at zero, so the partner receives nothing that year, and a loss may require reserves or additional capital.',
              'Стресс-сценарий: бизнес убыточен (например, распределяемая прибыль −3 000 USD в месяц). Формула выплаты не опускается ниже нуля, поэтому партнёр в этот год не получает ничего, а убыток может потребовать резервов или дополнительного капитала.'),
            eb('Simulated annual payout', 'Смоделированная выплата за год'), eb('Simple payback', 'Простая окупаемость'), t('at an entry price of', 'при цене входа'),
            eb('Average monthly revenue needed', 'Средняя нужная выручка в месяц'),
            t('Partner payout by month', 'Выплата партнёру по месяцам'), t('Editable · illustrative order', 'Можно менять · порядок условный'),
            t('Month', 'Месяц'), t('Partner payout', 'Выплата партнёру'), t('Profit needed', 'Нужная прибыль'), t('Revenue needed', 'Нужная выручка'), mrows,
            t('Mixed example: 2 months at USD 7,500, 6 at USD 12,500 and 4 at USD 15,000 = USD 150,000 simulated per year, an average of USD 12,500 a month as in the presentation example. The order of the months means nothing. All values are editable.', ''))
    tabbar = ''.join('<button type="button" role="tab" aria-selected="%s" aria-controls="%s-%s"><b>%d</b>%s</button>' % ('true' if i == 0 else 'false', sid, p, i + 1, t(en, ru))
                     for i, (p, en, ru) in enumerate(tabs))
    return '<div class="sim rv" data-sim id="%s"><div class="tabs" role="tablist">%s</div><div class="pane" style="padding-bottom:0">%s</div>%s%s%s</div>' % (
        sid, tabbar, ctrl_block, pane1, pane2, pane3)


# ---------------------------------------------------------------- market comparison

COMPS = [
    ('Premium salon, Canggu / Pererenan', 'Премиальный салон, Чангу / Перерэнан', 'IDR 5,100 M', 318750, 'IDR 1,400 M', 87500,
     '100% sale. Founded 2024. Compare scope, lease terms and rights with a 49% stake in Ubud.',
     'Продажа 100%. Основан в 2024 г. Сравнить объём сделки, условия аренды и права с долей 49% в Убуде.', 'BaliCapitalConnect'),
    ('Spa and restaurant, Ubud', 'Спа и ресторан, Убуд', 'IDR 9,600 M', 600000, 'IDR 2,000 M', 125000,
     'Full purchase. Founded 2025. Includes a second line of business.', 'Покупка целиком. Основан в 2025 г. Включает второй бизнес.', 'BaliCapitalConnect'),
    ('Premium wellness business, Bali', 'Премиальный wellness-бизнес, Бали', 'IDR 30,000 M', 1875000, 'IDR 9,184 M', 574000,
     '100% sale. Founded 2013. The profit figure is projected EBITDA.', 'Продажа 100%. Основан в 2013 г. Прибыль — прогнозная EBITDA.', 'BaliCapitalConnect'),
    ('Operating salon, Batu Bolong', 'Работающий салон, Бату Болонг', 'IDR 913 M', 57063, 'IDR 129 M', 8063,
     'Founded 2024. Check the lease and the recent weakness the seller declares.', 'Основан в 2024 г. Проверить аренду и заявленное продавцом недавнее снижение.', 'BaliCapitalConnect'),
    ('Wine bar, Ubud', 'Винный бар, Убуд', 'IDR 1,400 M', 87500, 'IDR 918 M', 57375,
     'Founded 2022. Review the lease renewal and reconcile the declared figures.', 'Основан в 2022 г. Проверить продление аренды и сверить заявленные цифры.', 'BaliCapitalConnect'),
    ('Finished villa, Singakerta, Ubud', 'Готовая вилла, Сингакерта, Убуд', 'IDR 4,500 M', 281250, None, None,
     'Long-term leasehold. Review permits and costs before estimating any cash flow.', 'Долгосрочная аренда (leasehold). Проверить разрешения и расходы до оценки денежного потока.', 'Bali Villa Sales'),
]


def usd(v):
    return 'USD {:,}'.format(v)


def comp_chart():
    """Horizontal bars: asking price ÷ declared annual profit (×), seller listings."""
    data = [(en, ru, p / f, i == 2) for i, (en, ru, _, p, _, f, _, _, _) in enumerate(COMPS) if f]
    data.sort(key=lambda x: x[2])
    W, rowh, left, mx = 640, 46, 250, 8.0
    h = rowh * len(data) + 40
    s = ''
    for k in range(0, 9, 2):
        x = left + (W - left - 40) * k / mx
        s += '<line x1="%.1f" x2="%.1f" y1="0" y2="%d" stroke="#ecebe6"/><text x="%.1f" y="%d" font-size="11" fill="#5F665F" text-anchor="middle">%d×</text>' % (x, x, h - 26, x, h - 8, k)
    for i, (en, ru, m, proj) in enumerate(data):
        y = i * rowh + 8
        w = (W - left - 40) * m / mx
        near = en.startswith('Premium salon') or en.startswith('Spa and')
        col = '#263A30' if near else '#C9C7BE'
        s += ('<text x="0" y="%d" font-size="12.5" fill="#1C241F">%s</text>'
              '<rect class="b" x="%d" y="%d" width="%.1f" height="22" fill="%s"/>'
              '<text x="%.1f" y="%d" font-size="12.5" font-weight="600" fill="#1C241F">%.1f×%s</text>') % (
            y + 15, tt(en, ru), left, y, w, col, left + w + 8, y + 16, m, ' *' if proj else '')
    return ('<div class="chart rv"><h4>%s</h4><p class="sub">%s</p><svg viewBox="0 0 %d %d" role="img" aria-label="Price to declared profit">%s</svg>'
            '<div class="legend"><span><i style="background:#263A30"></i>%s</span><span><i style="background:#C9C7BE"></i>%s</span><span>* %s</span></div></div>') % (
        t('Asking price ÷ declared annual profit', 'Цена ÷ заявленная годовая прибыль'),
        t('Seller listings, whole businesses, reviewed 9 Dec 2026', 'Объявления продавцов, бизнес целиком, 9.12.2026'), W, h, s,
        t('closest by activity', 'ближайшие по деятельности'), t('other references', 'прочие ориентиры'), t('projected EBITDA', 'прогнозная EBITDA'))


def comparison():
    rows = ('<tr class="hl"><td data-h="">%s<span class="src">%s</span></td><td class="n" data-h="Price">USD 250,000</td><td class="n" data-h="Profit">%s</td><td class="wide" data-h="">%s</td></tr>' % (
        t('THE FACES Ubud · proposed stake', 'THE FACES Ubud · предлагаемая доля'), t('Published offer', 'Опубликованное предложение'), t('Under NDA', 'По NDA'),
        t('Up to 49% of shares and up to 50% of profit in an operating spa; brand and management stay with the founders. Implied 100% value at the asking price: USD 510,204.',
          'До 49% акций и до 50% прибыли работающего спа; бренд и управление остаются у основателей. Подразумеваемая стоимость 100% по запрашиваемой цене: 510 204 USD.')))
    for en, ru, pidr, pusd, fidr, fusd, nen, nru, src in COMPS:
        prof = ('%s ≈ <b>%s</b>' % (fidr, usd(fusd))) if fusd else t('No public figure', 'Нет публичных данных')
        rows += ('<tr><td data-h="">%s<span class="src">%s</span></td><td class="n" data-h="Price">%s ≈ <b>%s</b></td><td class="n" data-h="Profit">%s</td>'
                 '<td class="wide" data-h="">%s</td></tr>') % (
            t(en, ru), t('Seller listing · %s · reviewed 9 Dec 2026' % src, 'Объявление продавца · %s · 9.12.2026' % src), pidr, usd(pusd), prof, t(nen, nru))
    return ('<div class="tw rv"><table class="stack"><thead><tr><th>%s</th><th class="n">%s</th><th class="n">%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="tiny" style="margin-top:12px">%s</p>') % (
        t('Reference', 'Объект'), t('Published price', 'Цена в объявлении'), t('Declared annual profit', 'Заявленная годовая прибыль'),
        t('What would change the comparison', 'Что меняет сравнение'), rows,
        t('Listings reviewed on 9 December 2026. USD at an assumed 16,000 IDR/USD, for comparison only. Profit figures are sellers’ statements about the whole business, not verified. A minority stake, a 100% purchase and an operator with brand rights buy different packages: do not compare a competitor’s whole-business profit with the simulated payout of a stake.',
          'Объявления просмотрены 9 декабря 2026 г. Пересчёт в USD по допущению 16 000 IDR/USD — только для сравнения. Прибыль — заявления продавцов о бизнесе целиком, не проверены. Миноритарная доля, покупка 100% и оператор с правами на бренд — разные пакеты: не сравнивайте прибыль всего бизнеса конкурента со смоделированной выплатой по доле.'))


def price_test():
    return ('<div class="g3">'
            '<div class="card rv">%s<div class="stat" style="border:0;padding:0"><b>≈ 3.6×</b></div><p class="small">%s</p></div>'
            '<div class="card rv">%s<div class="stat" style="border:0;padding:0"><b>4.8×</b></div><p class="small">%s</p></div>'
            '<div class="card feat rv">%s<div class="stat" style="border:0;padding:0"><b>USD 128k–168k</b></div><p class="small">%s</p></div>'
            '</div><p class="tiny" style="margin-top:12px">%s</p>') % (
        eb('Premium salon, Canggu', 'Салон, Чангу'), t('USD 318,750 asked ÷ USD 87,500 declared annual profit', '318 750 USD ÷ 87 500 USD заявленной годовой прибыли'),
        eb('Spa and restaurant, Ubud', 'Спа и ресторан, Убуд'), t('USD 600,000 asked ÷ USD 125,000 declared annual profit', '600 000 USD ÷ 125 000 USD заявленной годовой прибыли'),
        eb('Profit the implied value would need', 'Нужная прибыль'),
        t('USD 510,204 ÷ 4.8 to ÷ 3.6: comparable, sustainable annual profit for 100% of Ubud that the two listings’ multiples would require.',
          '510 204 USD ÷ 4,8 … ÷ 3,6: сопоставимая устойчивая годовая прибыль 100% салона, которую требовали бы мультипликаторы двух объявлений.'),
        t('A price test based on two seller listings, not a valuation. The accounts under NDA are what confirm or reject it.',
          'Проверка цены по двум объявлениям продавцов, а не оценка. Подтвердить или опровергнуть её может только отчётность по NDA.'))


# ---------------------------------------------------------------- form

def form(pid, title_en, title_ru, sub_en, sub_ru, btn_en, btn_ru):
    return ('<div class="form rv" data-lead="%s"><h3>%s</h3><p class="small">%s</p>'
            '<label>%s<select name="horizon">%s</select></label>'
            '<label>%s<textarea name="question" placeholder="%s"></textarea></label>'
            '<div class="fslot"></div>'
            '<form class="own" novalidate><label>%s<input name="name" autocomplete="name" required></label>'
            '<label>E-mail<input name="email" type="email" autocomplete="email" required></label>'
            '<div class="err" aria-live="polite"></div><button class="btn" type="submit" style="width:100%%">%s</button></form>'
            '<div class="ready" aria-live="polite"><p class="st small" style="margin:0"></p><div class="acts">'
            '<a class="btn" data-send="mail" href="#">E-mail</a><a class="btn o" data-send="wa" href="#" target="_blank" rel="noopener">WhatsApp</a>'
            '<button type="button" class="btn o" data-send="copy">%s</button></div></div>'
            '<div class="thanks" aria-live="polite"><p class="st small" style="margin:0"></p><div class="acts"><a class="btn" href="#" data-call>%s</a></div></div>'
            '<div class="trust">%s%s%s</div><div class="chatline"><p class="small" style="margin:14px 0 10px">%s</p><div class="acts" style="margin:0">%s</div></div></div>') % (
        pid, t(title_en, title_ru), t(sub_en, sub_ru), t('Investment horizon', 'Горизонт инвестиций'),
        opt('0-3', 'Within 3 months', 'В течение 3 месяцев') + opt('3-6', '3–6 months', '3–6 месяцев', True) + opt('6-12', '6–12 months', '6–12 месяцев') + opt('explore', 'Just exploring', 'Пока изучаю'),
        t('Question (optional)', 'Вопрос (необязательно)'), tt('What would you like to know first?', 'Что вы хотели бы узнать в первую очередь?'),
        t('Name', 'Имя'), t(btn_en, btn_ru), t('Copy message', 'Скопировать'), t('Book your call', 'Записаться на звонок'),
        t('Personal reply, usually < 24 h', 'Личный ответ, обычно < 24 ч'), t('No intermediaries', 'Без посредников'), t('Figures only under NDA', 'Цифры — только по NDA'),
        tt('Prefer to chat? We answer on WhatsApp and Telegram.', ''), chat_btns())


WA_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'
TG_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M21.9 4.3 18.7 19.5c-.2 1-.9 1.3-1.8.8l-4.9-3.6-2.4 2.3c-.3.3-.5.5-1 .5l.3-5 9.2-8.3c.4-.4-.1-.6-.6-.2L6.2 13.1l-4.9-1.5c-1-.3-1.1-1 .2-1.5l19.1-7.4c.9-.3 1.6.2 1.3 1.6z"/></svg>'


def chat_btns():
    return ('<a class="btn wa" href="https://wa.me/6282147087927" data-wa data-cta="whatsapp" target="_blank" rel="noopener">%s<span>%s</span></a>'
            '<a class="btn tg" href="https://t.me/thefaces2025" data-cta="telegram" target="_blank" rel="noopener">%s<span>%s</span></a>') % (
        WA_SVG, tt('Write on WhatsApp', ''), TG_SVG, tt('Message on Telegram', ''))


def illus():
    cases = [('lo', 'Lower case', 'USD 7,500', 'USD 15,000', 'USD 90,000', tt('≈ 2.8 years', '')),
             ('mid', 'Presentation example', 'USD 12,500', 'USD 25,000', 'USD 150,000', tt('≈ 1.7 years', '')),
             ('hi', 'Higher case', 'USD 15,000', 'USD 30,000', 'USD 180,000', tt('≈ 1.4 years', ''))]
    cards = ''
    for k, lab, m, prof, yr, pb in cases:
        cards += ('<div class="case %s"><h4>%s</h4><b>%s</b><span class="per">%s</span>'
                  '<dl><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd></dl></div>') % (
            k, tt(lab, ''), m, tt('you receive per month', ''), tt('Spa net profit / month', ''), prof,
            tt('Per year', 'В год'), yr, tt('USD 250,000 recovered in', ''), pb)
    return ('<section class="illus"><div class="c"><span class="eb">%s</span><p class="ill-sub">%s</p><div class="cases">%s</div>'
            '<div class="worst">%s</div>'
            '<div class="ill-foot"><p class="tiny">%s</p><div class="acts" style="margin:0"><a class="btn l" href="#model" data-cta="illus">%s <span class="ar">→</span></a>%s</div></div></div></section>') % (
        tt('Illustrative calculation · THE FACES partner presentation', ''),
        tt('Three simple cases at a 50% profit share and the USD 250,000 entry price.', ''), cards,
        tt('Worst case: a month with a loss means USD 0 for the partner that month, and reserves or extra capital may be needed.', ''),
        tt('Illustrative calculation from THE FACES partner presentation, not a forecast. Profit varies from month to month and is not guaranteed; capital can be lost. The real figures are in the accounts, shared under an NDA.', ''),
        tt('Try it in the simulator', ''), chat_btns())


# ---------------------------------------------------------------- simple calculator (one slider) and research links
def easy_calc(sid):
    return ('<div class="ez rv" data-ez data-price="250000" data-share="0.5" id="%s">'
            '<div class="ez-top"><label for="%s-r">%s</label><output data-ez="profit">USD 10,000</output></div>'
            '<input class="ez-r" type="range" id="%s-r" min="0" max="30000" step="500" value="10000">'
            '<div class="ez-scale"><span>0</span><span>USD 30,000</span></div>'
            '<div class="ez-out"><div><b data-ez="month">USD 5,000</b>%s</div><div><b data-ez="year">USD 60,000</b>%s</div>'
            '<div class="ez-pb"><b data-ez="pb">4.2</b>%s</div></div>'
            '<div class="ez-bar" aria-hidden="true"><i data-ez="fill"></i><em style="left:30%%"></em></div>'
            '<div class="ez-ticks" aria-hidden="true"><span>0</span><span style="left:30%%">3</span><span style="left:50%%">5</span><span style="left:100%%">10+</span></div>'
            '<p class="ez-note">%s <b data-ez="need">USD 13,900</b>.</p>'
            '<p class="tiny">%s</p></div>') % (
        sid, sid, t('Drag: spa net profit per month (your assumption)', 'Перетащите: чистая прибыль спа в месяц (ваше допущение)'), sid,
        t('you would receive per month (50%)', 'вы получаете в месяц (50%)', 'span'),
        t('per year', 'в год', 'span'),
        t('years to recover USD 250,000', 'лет, чтобы вернуть 250 000 USD', 'span'),
        t('For a 3-year payback the spa would need a net profit of about', 'Для окупаемости за 3 года спа должен зарабатывать чистыми около'),
        t('An assumption you choose, not a forecast or reported results. 50% profit share, USD 250,000 entry price, before the partner’s taxes. A month with a loss means USD 0. The real figures are in the accounts, shared under an NDA. Capital can be lost.',
          'Допущение, которое выбираете вы, — не прогноз и не отчётные данные. Доля прибыли 50%, цена входа 250 000 USD, до налогов партнёра. Убыточный месяц означает 0 USD. Реальные цифры — в отчётности под NDA. Капитал может быть потерян.'))


RESEARCH = [('Official website', 'Официальный сайт', 'thefacesbali.com', 'https://thefacesbali.com/'),
            ('Instagram', 'Instagram', '@thefacesubud', 'https://www.instagram.com/thefacesubud/'),
            ('Founders’ video · English', 'Видео основателей · English', 'YouTube', 'https://www.youtube.com/watch?v=M43ffm_eK9o'),
            ('Founders’ video · Russian', 'Видео основателей · на русском', 'YouTube', 'https://www.youtube.com/watch?v=uaOdDmGgYvE'),
            ('THE FACES Ubud on Google Maps', 'THE FACES Ubud на Google Maps', 'Google Maps', 'https://www.google.com/maps/search/?api=1&amp;query=The+Faces+Spa+Ubud+Jl.+Raya+Lungsiakan'),
            ('THE FACES Partners', 'THE FACES Partners', 'thefacespeace.com', 'https://thefacespeace.com/')]


def research():
    cards = ''.join('<a class="rs" href="%s" target="_blank" rel="noopener" data-cta="research_%d"><span>%s</span><b>%s</b><i aria-hidden="true">↗</i></a>' % (u, i, t(en, ru), lab)
                    for i, (en, ru, lab, u) in enumerate(RESEARCH))
    return ('<div class="research rv">%s%s%s<div class="rs-grid">%s</div></div>') % (
        eb('Check us yourself', 'Проверьте нас сами'), t('Look at the company before you write to us.', 'Посмотрите на компанию до того, как писать нам.', 'h3'),
        t('Our website, our Instagram, the founders’ video and the spa on the map: all public, all real.', 'Наш сайт, Instagram, видео основателей и спа на карте — всё публично и по-настоящему.', 'p', 'small'), cards)


def plans():
    fl = [('plan-ground.jpg', 'Ground floor · 79 m²', 'Первый этаж · 79 м²'), ('plan-upper.jpg', 'Second floor · 90 m²', 'Второй этаж · 90 м²')]
    cards = ''.join('<a class="pl" href="%s/img/%s" target="_blank" rel="noopener" data-cta="plan_%d"><img src="%s/img/%s" alt="%s" loading="lazy"><span>%s <i aria-hidden="true">↗</i></span></a>'
                    % (A, f, i, A, f, tt(en, ru), t(en, ru)) for i, (f, en, ru) in enumerate(fl))
    return '<div class="plans rv">%s%s<div class="pl-g">%s</div>%s</div>' % (
        t('Floor plans of both floors', 'Планы обоих этажей', 'h3'),
        t('From the 2023 interior design project. Tap a plan to open it full size.', 'Из дизайн-проекта интерьера 2023 года. Нажмите на план, чтобы открыть его целиком.', 'p', 'small'), cards,
        t('Labels in Russian, from the designer’s drawings. The layout today may differ in details; the measured plans are in the investor pack.',
          'Подписи на русском — из чертежей дизайнера. Сегодняшняя расстановка может отличаться в деталях; обмерные планы — в пакете для инвестора.', 'p', 'tiny'))


def call_btn(cls='btn o'):
    return '<a class="%s" href="#" data-call>%s</a>' % (cls, t('Book a private call', 'Записаться на звонок'))


# ---------------------------------------------------------------- pages
PAGES = {}


def page(slug, ten, tru, den, dru, body):
    PAGES.setdefault(slug, {})[CUR] = {'title': tt(ten, tru), 'desc': tt(den, dru), 'body': body}


def wrap(slug, ten, tru, inner):
    return '<div id="tful" data-page="%s" data-lang="%s"%s><div class="draft">%s</div>%s</div>' % (
        slug, CUR, ' dir="rtl"' if CUR == 'ar' else '', tt('Draft for review · not published', 'Черновик для проверки · не опубликовано'), inner)


def lifestyle():
    pid = 'ubud-lifestyle'
    ten, tru = 'A stake in a Bali spa that’s already open · THE FACES Ubud', 'Доля в уже работающем спа на Бали · THE FACES Ubud'
    h = top('Private call', 'Звонок', 'contact')
    h += ('<section class="hero"><div class="bg" style="background-image:url(%s/img/lounge-guests.jpg)"></div><div class="shade"></div><div class="c in">'
          '<div class="g2" style="align-items:end"><div>%s%s%s<div class="acts"><a class="btn l" href="#today" data-cta="hero">%s <span class="ar">→</span></a>%s</div>'
          '<div class="chips"><span class="chip">%s</span><span class="chip">%s</span><span class="chip">%s</span></div></div><div class="noprint" style="justify-self:end;width:min(320px,100%%)">%s</div></div>%s</div></section>') % (
        A, eb('THE FACES Ubud · Bali', 'THE FACES Ubud · Бали'),
        t('A stake in a Bali spa that’s <span class="gold">already open.</span>', 'Доля в спа на Бали, который <span class="gold">уже работает.</span>', 'h1'),
        t('See how THE FACES Ubud operates today, what the proposed stake includes and how a share of profit would be calculated.',
          'Посмотрите, как THE FACES Ubud работает сегодня, что входит в предлагаемую долю и как рассчитывалась бы доля прибыли.', 'p', 'lead'),
        t('Explore the Ubud opportunity', 'Узнать о возможности в Убуде'), call_btn('btn ow') + chat_btns(),
        t('Open and operating', 'Открыт и работает'), t('Visit before you decide', 'Можно приехать до решения'), t('Run day to day by THE FACES', 'Ежедневно управляет THE FACES'),
        video_tour('16-second tour · THE FACES Ubud', 'Тур за 16 секунд · THE FACES Ubud'), kpis(KPI_BASE_F()))
    h += snav([('today', 'Today', 'Сегодня'), ('skip', 'What you skip', 'Что не нужно'), ('keep', 'Your decisions', 'Ваши решения'),
               ('model', 'Model', 'Модель'), ('founders', 'Founders', 'Основатели'), ('faq', 'FAQ', 'Вопросы'), ('contact', 'Visit or call', 'Визит / звонок')])
    h += ('<section class="sec" id="today"><div class="c"><div class="g2"><div class="rv">%s%s%s%s</div>'
          '<div class="ph-grid rv">%s%s%s</div></div><div style="margin-top:46px">%s</div>%s</div></section>') % (
        eb('01 · Today', '01 · Сегодня'), t('An operating spa, not a plan.', 'Работающий спа, а не проект.', 'h2'),
        t('THE FACES Ubud is a beauty and wellness spa in Kedewatan, Ubud. The space is built and equipped, the team is in place and guests are booked every day.',
          'THE FACES Ubud — бьюти- и wellness-спа в Кедеватане, Убуд. Помещение построено и оборудовано, команда работает, гости записываются каждый день.', 'p', 'lead'),
        t('Bali is the setting, not the promise: what you can assess here is a working business you can walk into, meet the team and see in operation.',
          'Бали — это контекст, а не обещание: оценивать здесь можно работающий бизнес, в который можно зайти, познакомиться с командой и увидеть его в работе.', 'p'),
        img('tea-room.jpg', 'Tea ritual room', 'Tea ritual room', 'Чайная комната'), img('lounge-gold.jpg', 'Lounge', 'Lounge', 'Лаунж'),
        img('tea-jars.jpg', 'Five-element teas', 'Five-element teas', 'Чаи пяти стихий'), gallery([GAL[2], ('tea-pour.jpg', 'Tea', 'After the treatment', 'После процедуры'),
                                                                                                 ('head-spa.jpg', 'Head spa', 'Head spa ritual', 'Хед-спа ритуал'), GAL[3]]) + plans(), facts_note())
    skip = [('Finding and negotiating a site', 'Поиск и аренда помещения'), ('Design and build-out', 'Дизайн и строительство'),
            ('Licences and setup', 'Лицензии и запуск'), ('Hiring and training a team', 'Набор и обучение команды'), ('The first months of finding guests', 'Первые месяцы поиска гостей')]
    h += ('<section class="sec alt" id="skip"><div class="c g2"><div class="rv">%s%s%s</div><div class="card rv"><h3>%s</h3><ul class="ticks cross">%s</ul>%s</div></div></section>') % (
        eb('02 · What you skip', '02 · Что не придётся делать'),
        t('Opening a spa is a project. Joining one is a decision.', 'Открыть спа — это проект. Войти в работающий — это решение.', 'h2'),
        t('A new opening goes through site, build-out, permits and hiring before the first guest. THE FACES Ubud has already done those steps. What remains to assess is how the business performs and what the partnership agreement gives you.',
          'Новое открытие проходит через поиск помещения, стройку, разрешения и набор персонала ещё до первого гостя. THE FACES Ubud эти шаги уже прошёл. Остаётся оценить, как работает бизнес и что даёт партнёрское соглашение.', 'p', 'lead'),
        t('Steps already behind the Ubud spa', 'Этапы, которые у спа в Убуде уже позади'), ''.join(t(a, b, 'li') for a, b in skip),
        t('The business still carries operating risk: results vary month to month.', 'Операционный риск остаётся: результаты меняются от месяца к месяцу.', 'p', 'tiny'))
    dec = [('Price, percentage and profit share', 'Цена, процент доли и доля прибыли', 'pub'), ('Monthly report: what it contains', 'Ежемесячный отчёт: что в нём', 'agr'),
           ('Your vote on key decisions (budget, debt, new outlets)', 'Ваш голос по ключевым решениям (бюджет, долг, новые точки)', 'agr'),
           ('Distribution policy and reserves', 'Политика выплат и резервы', 'agr'), ('Exit: sale of your stake, first refusal, buy-back', 'Выход: продажа доли, преимущественное право, выкуп', 'agr')]
    rows = ''.join('<tr><td class="wide" data-h="">%s</td><td data-h="">%s</td></tr>' % (t(a, b), badge(s)) for a, b, s in dec)
    h += ('<section class="sec" id="keep"><div class="c g2"><div class="rv">%s%s%s</div><div class="rv"><div class="tw"><table class="stack"><tbody>%s</tbody></table></div>%s</div></div></section>') % (
        eb('03 · What the partner keeps', '03 · Что остаётся за партнёром'),
        t('You don’t run the spa. You keep the decisions that matter.', 'Спа управлять не нужно. Важные решения остаются за вами.', 'h2'),
        t('The founders keep the brand and run daily operations. The partnership agreement is where your rights are written: what you see every month, what you vote on and how you can exit.',
          'Бренд и ежедневное управление остаются у основателей. Ваши права фиксируются в соглашении: что вы видите каждый месяц, по каким вопросам голосуете и как можете выйти.', 'p', 'lead'),
        rows, t('“To agree” means not yet published: it is set in the agreement.', '«Согласовать» — пока не опубликовано: фиксируется в соглашении.', 'p', 'tiny'))
    h += ('<section class="sec alt" id="model"><div class="c"><div class="rv">%s%s%s</div>%s<p class="tiny" style="margin-top:14px">%s</p></div></section>') % (
        eb('04 · A simple model', '04 · Простая модель'), t('How a share of profit would turn into a payment.', 'Как доля прибыли превращалась бы в выплату.', 'h2'),
        t('Three example months. Change any figure and see how a slower month changes the result. These are assumptions, not reported results.',
          'Три примерных месяца. Измените любую цифру и посмотрите, как более слабый месяц меняет результат. Это допущения, а не отчётные данные.', 'p', 'lead'),
        easy_calc('sim-life'), t('A payout is not designed to cover living costs, and a stake does not give residency or a visa.', 'Выплата не рассчитана на покрытие расходов на жизнь, а доля не даёт резидентства или визы.'))
    h += '<section class="sec" id="founders"><div class="c">%s%s%s</div></section>' % (founders(), media() + research(), steps())
    h += '<section class="sec alt" id="faq"><div class="c">%s%s%s</div></section>' % (eb('Questions', 'Вопросы'), t('Before you write to us', 'Прежде чем написать', 'h2'), faq(FAQ_COMMON))
    h += ('<section class="sec dark" id="contact"><div class="c g2" style="align-items:start"><div class="rv">%s%s%s<ul class="ticks" style="margin-top:20px">%s</ul><div class="acts">%s</div></div>%s</div></section>') % (
        eb('05 · Visit or call', '05 · Визит или звонок'), t('Come as a guest. Or start with a private call.', 'Приезжайте как гость. Или начните с личного звонка.', 'h2'),
        t('You can book a treatment, meet the team and see the spa in operation before any decision. If you are not in Bali yet, we start with a 30-minute call with the founders.',
          'До любого решения можно прийти на процедуру, познакомиться с командой и увидеть спа в работе. Если вы ещё не на Бали, начнём с 30-минутного звонка с основателями.', 'p'),
        t('A visit as a guest, or a live video walk-through', 'Визит в роли гостя или видеопрогулка онлайн', 'li') + t('The full terms and accounts after an NDA', 'Полные условия и отчётность после NDA', 'li'),
        call_btn('btn ow') + chat_btns(),
        form(pid, 'Plan a visit or a call', 'Визит или звонок', 'Tell us when you are in Bali, or ask for a call first.', 'Напишите, когда будете на Бали, или попросите сначала звонок.', 'Send my request', 'Отправить запрос'))
    h += foot('Explore the opportunity', 'Узнать подробнее', 'today')
    page(pid, ten, tru, 'See how THE FACES Ubud operates today and how a proposed stake works.', 'Как THE FACES Ubud работает сегодня и как устроена предлагаемая доля.', wrap(pid, ten, tru, h))


def investor():
    pid = 'ubud-investor'
    ten, tru = 'Assess a 49% stake in an operating Ubud spa · THE FACES', 'Оценка доли 49% в работающем спа в Убуде · THE FACES'
    h = top('Financial pack', 'Финансовый пакет', 'pack')
    h += ('<section class="hero"><div class="bg" style="background-image:url(%s/img/tea-room-wide.jpg);opacity:.35"></div><div class="shade" style="background:linear-gradient(90deg,rgba(10,20,15,.96),rgba(10,20,15,.85))"></div><div class="c in"><div class="g2" style="align-items:center"><div>%s%s%s<div class="acts">%s%s</div></div>'
          '<div class="card" style="background:rgba(255,255,255,.05);border-color:rgba(255,255,255,.16)"><div class="g2" style="gap:22px">'
          '<div class="stat"><b>USD 250,000</b>%s</div><div class="stat"><b>%s</b>%s</div><div class="stat"><b>%s</b>%s</div><div class="stat"><b>USD 510,204</b>%s</div></div>'
          '<div class="bar" style="margin-top:22px;background:rgba(255,255,255,.12)"><i style="width:49%%;background:#B29A70"></i></div><div class="barlab" style="color:rgba(255,255,255,.6)"><span>49%%</span><span>100%%</span></div>'
          '<p class="tiny" style="margin-top:14px;color:rgba(255,255,255,.6)">%s</p></div></div></div></section>') % (
        A, eb('THE FACES Ubud · deal summary', 'THE FACES Ubud · кратко о сделке'),
        t('Assess a 49% stake in an operating Ubud spa.', 'Оцените долю 49% в работающем спа в Убуде.', 'h1'),
        t('Review the proposed USD 250,000 entry price, the implied equity value and the operating profit needed to support it.',
          'Изучите предлагаемую цену входа 250 000 USD, подразумеваемую стоимость капитала и операционную прибыль, которая нужна, чтобы её обосновать.', 'p', 'lead'),
        '<a class="btn l" href="#pack" data-cta="hero">%s <span class="ar">→</span></a>' % t('Request the financial pack', 'Запросить финансовый пакет'),
        ('<a class="btn ow" href="#test" data-cta="hero_test">%s</a>' % t('See the price test', 'Проверка цены')) + chat_btns(),
        t('proposed entry price', 'предлагаемая цена входа'), t('up to 49%', 'до 49%'), t('of the shares', 'акций'),
        t('up to 50%', 'до 50%'), t('of profit, per final terms', 'прибыли, по итоговым условиям'),
        t('implied 100% equity value at the asking price', 'подразумеваемая стоимость 100% по запрашиваемой цене'),
        t('Published terms; implied value = 250,000 ÷ 49%, not an independent valuation.', 'Опубликованные условия; подразумеваемая стоимость = 250 000 ÷ 49%, не независимая оценка.'))
    h += snav([('scope', 'Price & rights', 'Цена и права'), ('test', 'Market', 'Рынок'), ('model', 'Cash flow', 'Денежный поток'),
               ('asset', 'The asset', 'Объект'), ('pack', 'Documents', 'Документы'), ('faq', 'FAQ', 'Вопросы')])
    h += ('<section class="sec" id="scope"><div class="c">%s%s<div class="g2" style="align-items:start;margin-top:26px"><div>%s</div><div>%s<div class="g4 keep" style="margin-top:22px">%s</div>%s</div></div></div></section>') % (
        eb('01 · Price, scope and rights', '01 · Цена, объём и права'), t('What USD 250,000 buys, as published.', 'Что покупают 250 000 USD — по опубликованным данным.', 'h2'),
        terms_table(), implied(), ''.join('<div class="stat"><b>%s</b>%s</div>' % (v, t(en, ru)) for v, en, ru in KPI_BASE_F()[2:] + [('Kedewatan', 'Ubud, Bali', 'Убуд, Бали')]), facts_note())
    h += ('<section class="sec alt" id="test"><div class="c"><div class="rv">%s%s%s</div><div style="margin-bottom:26px">%s<div style="margin-top:30px">%s</div></div>%s</div></section>') % (
        eb('02 · Market', '02 · Рынок'),
        t('Bali market comparison', 'Сравнение с рынком Бали', 'h2'),
        t('Similar entry prices can buy very different things: 100% of a newer salon, a business with a second line, or a minority stake in an operating spa whose brand and management stay with the founders.',
          'Похожая цена входа может покупать очень разное: 100% молодого салона, бизнес со вторым направлением или миноритарную долю в работающем спа, где бренд и управление остаются у основателей.', 'p', 'lead'),
        comp_chart(), '<h3 class="rv">%s</h3>%s' % (t('Price test with the two closest listings', 'Проверка цены по двум ближайшим объявлениям'), price_test()), comparison())
    h += ('<section class="sec" id="model"><div class="c"><div class="rv">%s%s%s</div>%s</div></section>') % (
        eb('03 · Cash flow model', '03 · Модель денежного потока'), t('From Ubud’s sales to a partner payment, month by month.', 'От продаж салона к выплате партнёру — по месяцам.', 'h2'),
        t('One slider: choose a monthly profit for the spa and see your share and the payback time. Then check it against the accounts.',
          'Один ползунок: выберите месячную прибыль спа и посмотрите свою долю и срок окупаемости. Затем сверьте с отчётностью.', 'p', 'lead'), easy_calc('sim-inv'))
    h += ('<section class="sec alt" id="asset"><div class="c"><div class="g2"><div class="rv">%s%s%s</div><div class="rv">%s</div></div><div style="margin-top:40px">%s</div></div></section>') % (
        eb('04 · The asset', '04 · Объект'), t('What you would own a part of.', 'Часть чего вы будете владеть.', 'h2'),
        t('A two-floor beauty and wellness spa in Kedewatan, Ubud: reception and lounge, treatment rooms, a tea ritual room and a head spa. Visit it as a guest before the NDA.',
          'Двухэтажный бьюти- и wellness-спа в Кедеватане, Убуд: ресепшн и лаунж, процедурные кабинеты, чайная комната и хед-спа. До NDA его можно посетить как гость.', 'p', 'lead'),
        video_tour('Inside THE FACES Ubud', 'Внутри THE FACES Ubud'), gallery(GAL) + plans())
    docs = [('Sales by month (24 months)', 'Продажи по месяцам (24 месяца)'), ('Cash and bank statements', 'Остатки и банковские выписки'), ('Payroll', 'Фонд оплаты труда'),
            ('Lease: term, rent, renewal', 'Аренда: срок, ставка, продление'), ('Debt and other liabilities', 'Долг и прочие обязательства'), ('Reserves and payout history', 'Резервы и история выплат'),
            ('Tax filings', 'Налоговая отчётность'), ('Company: PT PMA deed, AHU, NIB, shareholder list', 'Компания: устав PT PMA, AHU, NIB, список акционеров'),
            ('Licences', 'Лицензии'), ('Draft partner rights: reporting, votes, distributions, exit', 'Проект прав партнёра: отчётность, голосование, выплаты, выход')]
    h += ('<section class="sec dark" id="pack"><div class="c g2" style="align-items:start"><div class="rv">%s%s%s<div class="g2" style="gap:6px 22px;margin-top:16px;align-items:start"><ul class="ticks">%s</ul><ul class="ticks">%s</ul></div>%s</div>%s</div><div class="c">%s</div></section>') % (
        eb('05 · Documents under NDA', '05 · Документы по NDA'), t('Request the financial pack.', 'Запросите финансовый пакет.', 'h2'),
        t('The official offer states that financial statements, monthly sales, profit and tax documents are available for private review under an NDA. These are the items to ask for.',
          'В официальном предложении указано, что финансовая отчётность, ежемесячные продажи, прибыль и налоговые документы доступны для закрытого просмотра по NDA. Вот что стоит запросить.', 'p'),
        ''.join(t(a, b, 'li') for a, b in docs[:5]), ''.join(t(a, b, 'li') for a, b in docs[5:]),
        t('We have not reviewed these documents ourselves and make no statement about profitability.', 'Мы сами эти документы не проверяли и не делаем заявлений о прибыльности.', 'p', 'note'),
        form(pid, 'Request the financial pack', 'Запрос финансового пакета', 'We send the NDA first, then the documents.', 'Сначала мы отправим NDA, затем документы.', 'Request the pack', 'Запросить пакет'), steps())
    h += '<section class="sec" id="faq"><div class="c">%s%s%s</div></section>' % (founders() + media() + research(), '<div style="height:40px"></div>', faq(FAQ_COMMON))
    h += foot('Request the financial pack', 'Запросить пакет', 'pack')
    page(pid, ten, tru, 'The proposed USD 250,000 entry price, the implied equity value and the profit needed to support it.', 'Предлагаемая цена входа 250 000 USD, подразумеваемая стоимость капитала и прибыль, нужная для её обоснования.', wrap(pid, ten, tru, h))


def operating():
    pid = 'ubud-operating-partner'
    ten, tru = 'A spa partnership with operations run by THE FACES · Ubud', 'Партнёрство в спа, управление — THE FACES · Убуд'
    h = top('Investor role', 'Роль партнёра', 'contact')
    h += ('<section class="hero"><div class="bg" style="background-image:url(%s/img/massage.jpg)"></div><div class="shade" style="background:rgba(10,20,15,.84)"></div><div class="c in">%s%s%s'
          '<div class="flow" style="margin-top:38px"><div class="node"><b>%s</b>%s</div><div class="arr">→</div><div class="node"><b>%s</b>%s</div><div class="arr">→</div><div class="node"><b>%s</b>%s</div></div>'
          '<div class="acts">%s%s</div>%s</div></section>') % (
        A, eb('THE FACES Ubud · silent partner', 'THE FACES Ubud · пассивный партнёр'),
        t('A proposed spa partnership with day-to-day operations run by THE FACES.', 'Партнёрство в спа, где ежедневное управление ведёт THE FACES.', 'h1'),
        t('See which responsibilities stay with the team and which decisions, reporting rights and distribution terms belong in the partnership agreement.',
          'Посмотрите, какие обязанности остаются за командой, а какие решения, права на отчётность и условия выплат должны быть прописаны в партнёрском соглашении.', 'p', 'lead'),
        t('Team', 'Команда'), t('runs the spa every day', 'управляет спа каждый день', 'p', 'small'), t('Monthly report', 'Ежемесячный отчёт'), t('sales, costs, profit', 'продажи, расходы, прибыль', 'p', 'small'),
        t('Partner', 'Партнёр'), t('reviews, votes, receives', 'изучает, голосует, получает', 'p', 'small'),
        '<a class="btn l" href="#contact" data-cta="hero">%s <span class="ar">→</span></a>' % t('Discuss the investor role', 'Обсудить роль партнёра'),
        ('<a class="btn ow" href="#gov" data-cta="hero_gov">%s</a>' % t('See the governance questions', 'Вопросы управления')) + chat_btns(), kpis(KPI_BASE_F()))
    h += snav([('team', 'Team', 'Команда'), ('gov', 'Who decides', 'Кто решает'), ('report', 'Reporting', 'Отчётность'), ('model', 'Payouts', 'Выплаты'),
               ('faq', 'FAQ', 'Вопросы'), ('contact', 'Private call', 'Звонок')])
    ops = [('Treatments, guests and service standards', 'Процедуры, гости и стандарты сервиса'), ('Hiring, training and scheduling', 'Найм, обучение и графики'),
           ('Purchasing and stock', 'Закупки и склад'), ('Marketing and bookings', 'Маркетинг и бронирования'), ('Bookkeeping and monthly reporting', 'Бухгалтерия и ежемесячная отчётность')]
    h += ('<section class="sec" id="team"><div class="c"><div class="g2"><div class="rv">%s%s%s<ul class="ticks">%s</ul></div><div class="ph-grid rv">%s%s%s</div></div>%s</div></section>') % (
        eb('01 · Team and daily operations', '01 · Команда и ежедневная работа'), t('The team runs the spa. That is the core of the proposal.', 'Спа управляет команда. Это суть предложения.', 'h2'),
        t('The founders keep the brand and the management. The team in Ubud handles the daily work:', 'Бренд и управление остаются у основателей. Команда в Убуде ведёт ежедневную работу:', 'p'),
        ''.join(t(a, b, 'li') for a, b in ops), img('tea-room-wide.jpg', 'Welcome room', 'Welcome room', 'Зона приёма'),
        img('face-massage.jpg', 'Face massage', 'Treatments', 'Процедуры'), img('brand-towel.jpg', 'THE FACES', 'Brand standards', 'Стандарты бренда'), plans() + founders() + media() + research())
    gov = [('Daily operations', 'Ежедневная работа', 'pub', 'Run by THE FACES', 'Ведёт THE FACES'),
           ('Annual budget and large spending', 'Годовой бюджет и крупные расходы', 'agr', 'Who approves, above which amount', 'Кто утверждает и с какой суммы'),
           ('Hiring of key managers', 'Найм ключевых менеджеров', 'agr', 'Information or approval right', 'Право на информацию или на согласие'),
           ('Debt and guarantees', 'Долг и гарантии', 'agr', 'Partner consent required?', 'Нужно ли согласие партнёра'),
           ('Reinvestment and reserves', 'Реинвестиции и резервы', 'agr', 'Policy and minimum reserve', 'Политика и минимальный резерв'),
           ('Management fee to THE FACES', 'Вознаграждение THE FACES за управление', 'agr', 'Whether there is one, and how it is calculated', 'Есть ли оно и как считается'),
           ('Additional capital', 'Дополнительный капитал', 'agr', 'Who contributes; dilution if a partner does not', 'Кто вносит; разводнение, если партнёр не вносит'),
           ('Monthly financial report', 'Ежемесячный финансовый отчёт', 'pub', 'Published; contents and audit right to agree', 'Опубликовано; содержание и аудит — согласовать'),
           ('Profit share and distributions', 'Доля прибыли и выплаты', 'pub', 'Up to 50% monthly, subject to performance and agreement', 'До 50% ежемесячно, по результатам и соглашению'),
           ('Exit and transfer of the stake', 'Выход и передача доли', 'agr', 'First refusal, buy-back, tag-along', 'Преимущественное право, выкуп, tag-along')]
    npub = sum(1 for g in gov if g[2] == 'pub')
    rows = ''.join('<tr><td data-h="">%s</td><td data-h="">%s</td><td class="wide" data-h="">%s</td></tr>' % (t(a, b), badge(s), t(c, d)) for a, b, s, c, d in gov)
    h += ('<section class="sec alt" id="gov"><div class="c"><div class="rv">%s%s%s</div><div class="g4 keep rv" style="margin-bottom:22px"><div class="stat"><b>%d</b>%s</div><div class="stat"><b>%d</b>%s</div></div>'
          '<div class="tw rv"><table class="stack"><thead><tr><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div>%s</div></section>') % (
        eb('02 · Who decides what', '02 · Кто что решает'),
        t('Before a minority stake: who approves spending, and how you see the numbers.', 'До покупки миноритарной доли: кто утверждает расходы и как вы видите цифры.', 'h2'),
        t('Some points are published. Most governance rights are not yet: they must be written into the partnership agreement. Use this list in the conversation.',
          'Часть условий опубликована. Большинство прав управления — пока нет: их нужно прописать в соглашении. Используйте этот список в разговоре.', 'p', 'lead'),
        npub, t('topics published', 'пунктов опубликовано'), len(gov) - npub, t('topics to agree in the contract', 'пунктов согласовать в договоре'),
        t('Topic', 'Вопрос'), t('Status', 'Статус'), t('To confirm in the agreement', 'Что подтвердить в соглашении'), rows,
        t('Nothing marked “To agree” is a contractual right until it is signed.', 'Ничто с пометкой «Согласовать» не является правом по договору до подписания.', 'p', 'tiny'))
    rep = [('Sales by service and by month', 'Продажи по услугам и месяцам'), ('Costs: payroll, rent, products, marketing', 'Расходы: зарплаты, аренда, материалы, маркетинг'),
           ('Profit before and after reserves', 'Прибыль до и после резервов'), ('Amount distributed and to whom', 'Выплаченная сумма и кому'), ('Cash at month end', 'Остаток денег на конец месяца')]
    h += ('<section class="sec" id="report"><div class="c g2"><div class="rv">%s%s%s</div><div class="card rv"><h3>%s</h3><ul class="ticks">%s</ul>%s</div></div></section>') % (
        eb('03 · Reporting', '03 · Отчётность'), t('A monthly report you can actually read.', 'Ежемесячный отчёт, который действительно можно читать.', 'h2'),
        t('The official offer describes a monthly financial report. Ask to see a past month’s report, redacted if needed, before you sign.',
          'Официальное предложение описывает ежемесячный финансовый отчёт. До подписания попросите отчёт за прошлый месяц, при необходимости со скрытыми данными.', 'p', 'lead'),
        t('What a useful report contains', 'Что должно быть в полезном отчёте'), ''.join(t(a, b, 'li') for a, b in rep),
        t('Suggested contents to request; the final format is set in the agreement.', 'Рекомендуемое содержание; итоговый формат — в соглашении.', 'p', 'tiny'))
    h += ('<section class="sec alt" id="model"><div class="c"><div class="rv">%s%s%s</div>%s</div></section>') % (
        eb('04 · Payouts and reserves', '04 · Выплаты и резервы'), t('A profitable month and a cash distribution are not the same.', 'Прибыльный месяц и денежная выплата — не одно и то же.', 'h2'),
        t('Part of the profit can be kept as reserves for repairs, slower seasons or debt. Drag the slider to see what a given monthly profit would mean for you.',
          'Часть прибыли может оставаться в резерве на ремонт, слабые сезоны или долг. Передвиньте ползунок и посмотрите, что значит для вас та или иная месячная прибыль.', 'p', 'lead'), easy_calc('sim-op'))
    h += '<section class="sec" id="faq"><div class="c">%s%s%s</div></section>' % (eb('Questions', 'Вопросы'), t('Silent partner questions', 'Вопросы пассивного партнёра', 'h2'), faq(FAQ_COMMON[2:] + FAQ_COMMON[:2]))
    h += ('<section class="sec dark" id="contact"><div class="c g2" style="align-items:start"><div class="rv">%s%s%s<div class="acts">%s</div></div>%s</div><div class="c">%s</div></section>') % (
        eb('05 · Private call', '05 · Личный звонок'), t('Discuss the investor role with the founders.', 'Обсудите роль партнёра с основателями.', 'h2'),
        t('30 minutes with Anna and Evgenii Dubinin: how the spa is run, what would be in the agreement and what is still open.',
          '30 минут с Анной и Евгением Дубиниными: как управляется спа, что войдёт в соглашение и что ещё открыто.', 'p'), call_btn('btn ow') + chat_btns(),
        form(pid, 'Discuss the investor role', 'Обсудить роль партнёра', 'Tell us which governance points matter most to you.', 'Напишите, какие вопросы управления для вас важнее всего.', 'Send my request', 'Отправить запрос'), steps())
    h += foot('Discuss the investor role', 'Обсудить роль партнёра', 'contact')
    page(pid, ten, tru, 'Which responsibilities stay with the team and which rights belong in the partnership agreement.', 'Какие обязанности остаются за командой, а какие права должны быть в партнёрском соглашении.', wrap(pid, ten, tru, h))


def family():
    pid = 'ubud-family'
    ten, tru = 'An Ubud business you can evaluate together · THE FACES', 'Бизнес в Убуде, который можно оценить вместе · THE FACES'
    h = top('Family briefing', 'Семейная встреча', 'contact')
    sheet = ('<div class="sheet rv" id="sheet">%s<h3>THE FACES Ubud</h3><dl>'
             '<dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>USD 250,000</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd>'
             '<dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd></dl>'
             '<div class="acts noprint"><button type="button" class="btn" data-print>%s</button><button type="button" class="btn o" data-share>%s</button></div>%s</div>') % (
        eb('One-page fact sheet', 'Справка на одну страницу'),
        t('What', 'Что'), t('Operating beauty and wellness spa, Kedewatan, Ubud · ≈169 m², two floors', 'Работающий бьюти- и wellness-спа, Кедеватан, Убуд · ≈169 м², два этажа'),
        t('Entry price', 'Цена входа'), t('Stake', 'Доля'), t('Up to 49% of the shares · up to 50% of profit (final terms)', 'До 49% акций · до 50% прибыли (итоговые условия)'),
        t('Operated by', 'Управляет'), t('THE FACES; brand and management stay with the founders', 'THE FACES; бренд и управление остаются у основателей'),
        t('You receive', 'Вы получаете'), t('Monthly report; monthly share of profit, subject to performance and the agreement', 'Ежемесячный отчёт; ежемесячная доля прибыли — по результатам и соглашению'),
        t('Track record', 'Опыт'), t('~3 years in Ubud; founders in Bali since 2013', '~3 года в Убуде; основатели на Бали с 2013 г.'),
        t('Before deciding', 'До решения'), t('Visit, NDA, accounts, lease, company documents, your lawyer', 'Визит, NDA, отчётность, аренда, документы компании, ваш юрист'),
        t('Print or save as PDF', 'Печать или PDF'), t('Share with family', 'Поделиться с семьёй'), SRC_OFFICIAL_F())
    h += ('<section class="hero light fam"><div class="c in"><div class="g2 fam-g"><div>%s%s%s<div class="acts">%s%s</div>%s</div>%s</div></div></section>') % (
        eb('THE FACES Ubud · for couples and families', 'THE FACES Ubud · для пар и семей'),
        t('An Ubud business investment you can evaluate together.', 'Бизнес в Убуде, который можно оценить вместе.', 'h1'),
        t('Review what the stake includes, how decisions and payouts could work, and what to clarify before your family commits capital.',
          'Посмотрите, что входит в долю, как могли бы работать решения и выплаты и что прояснить, прежде чем ваша семья вложит капитал.', 'p', 'lead'),
        '<a class="btn" href="#contact" data-cta="hero">%s <span class="ar">→</span></a>' % t('Arrange a private family briefing', 'Назначить семейную встречу'),
        ('<a class="btn o" href="#compare" data-cta="hero_compare">%s</a>' % t('Compare what your capital buys', 'Сравнить варианты')) + chat_btns(),
        '<div class="ph-grid" style="margin-top:34px;grid-template-columns:1fr 1fr">%s%s</div>' % (img('tea-room.jpg', 'Tea room', 'Tea ritual room', 'Чайная комната', lazy=False), img('lounge-gold.jpg', 'Lounge', 'Lounge', 'Лаунж', lazy=False)),
        sheet)
    h += snav([('rights', 'Rights', 'Права'), ('compare', 'Compare', 'Сравнение'), ('model', 'A year', 'Год'), ('see', 'See it', 'Посмотреть'),
               ('faq', 'FAQ', 'Вопросы'), ('contact', 'Briefing', 'Встреча')])
    h += ('<section class="sec alt" id="rights"><div class="c"><div class="rv">%s%s</div><div class="g2" style="align-items:start;margin-top:22px">'
          '<div class="card rv"><h3>%s</h3><ul class="ticks">%s</ul></div><div class="card rv"><h3>%s</h3><ul class="ticks">%s</ul></div></div>%s</div></section>') % (
        eb('01 · Rights and obligations', '01 · Права и обязанности'), t('What a minority stake gives, and what it asks.', 'Что даёт миноритарная доля и чего она требует.', 'h2'),
        t('What the stake gives (as published)', 'Что даёт доля (по опубликованным данным)'),
        ''.join(t(a, b, 'li') for a, b in [('Up to 49% of the shares', 'До 49% акций'), ('Up to 50% of profit, monthly, per the final terms', 'До 50% прибыли ежемесячно, по итоговым условиям'),
                                            ('A monthly financial report', 'Ежемесячный финансовый отчёт'), ('A business you can visit at any time', 'Бизнес, который можно посетить в любое время')]),
        t('What to clarify (to agree)', 'Что прояснить (согласовать)'),
        ''.join(t(a, b, 'li') for a, b in [('Who in the family holds the stake, and through which structure', 'Кто в семье владеет долей и через какую структуру'),
                                            ('Votes on budget, debt and reinvestment', 'Голос по бюджету, долгу и реинвестициям'),
                                            ('Additional capital: who contributes if the business needs it', 'Дополнительный капитал: кто вносит, если понадобится'),
                                            ('Exit: how and to whom the stake can be sold', 'Выход: как и кому можно продать долю')]),
        t('A minority stake in a private company is not easy to sell. No exit or protection of capital is promised.',
          'Миноритарную долю в частной компании продать непросто. Выход и сохранность капитала не гарантируются.', 'p', 'note'))
    cards = [(' feat', 'Stake', 'Доля', 'THE FACES Ubud', 'THE FACES Ubud', 'USD 250,000', 'Up to 49% of an operating spa; operated by THE FACES; monthly report.',
              'До 49% работающего спа; управляет THE FACES; ежемесячный отчёт.', 'accounts under NDA', 'отчётность по NDA', 'tea-room-wide.jpg', 'Yes', 'Да', 'No', 'Нет'),
             ('', 'Full business', 'Бизнес целиком', 'Premium salon, Canggu', 'Премиальный салон, Чангу', 'USD 318,750', '100% of a salon founded in 2024; you run it or hire a manager.',
              '100% салона, основанного в 2024 г.; управляете сами или нанимаете менеджера.', 'seller declares ≈ USD 87,500 a year', 'продавец заявляет ≈ 87 500 USD в год', None, 'No', 'Нет', 'Yes', 'Да'),
             ('', 'Leasehold villa', 'Вилла в аренду', 'Singakerta, Ubud', 'Сингакерта, Убуд', 'USD 281,250', 'Long-term lease right on a finished villa; rental depends on permits and management.',
              'Долгосрочное право аренды готовой виллы; сдача зависит от разрешений и управления.', 'no public figure', 'публичных данных нет', None, '—', '—', 'Partly', 'Частично')]
    ch = ''
    for f, a, ar, b, br, p, d, dr, e, er, im, op, opr, you, your in cards:
        ch += ('<div class="card hov rv%s">%s<h3>%s</h3><div class="stat" style="border:0;padding:0"><b>%s</b></div><p class="small" style="margin-top:8px">%s</p>'
               '<div class="row" style="display:flex;justify-content:space-between;border-top:1px dashed var(--line);padding-top:8px;font-size:13px"><span>%s</span><b>%s</b></div>'
               '<div class="row" style="display:flex;justify-content:space-between;border-top:1px dashed var(--line);padding-top:8px;font-size:13px"><span>%s</span><b>%s</b></div>'
               '<div class="row" style="display:flex;justify-content:space-between;border-top:1px dashed var(--line);padding-top:8px;font-size:13px"><span>%s</span><b style="text-align:right">%s</b></div></div>') % (
            f, eb(a, ar), t(b, br), p, t(d, dr), t('Operated by a team for you', 'Управляет команда'), t(op, opr), t('You run it yourself', 'Управляете сами'), t(you, your),
            t('Cash-flow evidence', 'Подтверждение потока'), t(e, er))
    h += ('<section class="sec" id="compare"><div class="c"><div class="rv">%s%s%s</div><div class="g3" style="margin-top:22px">%s</div>'
          '<details class="more"><summary>%s</summary><div style="margin-top:16px" class="g2">%s<div></div></div><div style="margin-top:16px">%s</div></details></div></section>') % (
        eb('02 · Three ways to place capital in Bali', '02 · Три способа вложить капитал на Бали'),
        t('Bali market comparison', 'Сравнение с рынком Бали', 'h2'),
        t('Similar money, different rights. Compare the cost, the cash-flow evidence and the questions to ask.', 'Похожие суммы, разные права. Сравните стоимость, подтверждение денежного потока и вопросы.', 'p', 'lead'),
        ch, t('See all six market references and the price-to-profit chart', 'Все шесть ориентиров и график цена/прибыль'), comp_chart(), comparison())
    h += ('<section class="sec alt" id="model"><div class="c"><div class="rv">%s%s%s</div>%s<div class="g2" style="margin-top:30px;align-items:start">'
          '<div class="card rv"><h3>%s</h3><p class="small">%s</p></div><div class="card rv"><h3>%s</h3><p class="small">%s</p></div></div></div></section>') % (
        eb('03 · A year, reserves and exit', '03 · Год, резервы и выход'), t('An annual example to discuss at the kitchen table.', 'Годовой пример, чтобы обсудить всей семьёй.', 'h2'),
        t('Three example months, multiplied by twelve. Edit the figures together; they are assumptions, not results.', 'Три примерных месяца, умноженные на двенадцать. Меняйте цифры вместе; это допущения, а не результаты.', 'p', 'lead'),
        easy_calc('sim-fam'),
        t('If the family needs liquidity', 'Если семье понадобятся деньги'),
        t('Payouts can vary or stop. Selling a minority stake depends on a buyer and on the exit rights in the agreement (first refusal, buy-back, tag-along), which are still to be negotiated.',
          'Выплаты могут меняться или прекращаться. Продажа миноритарной доли зависит от покупателя и прав на выход в соглашении (преимущественное право, выкуп, tag-along), которые ещё предстоит согласовать.'),
        t('If the business needs more capital', 'Если бизнесу понадобится капитал'),
        t('Repairs, a slow season or debt may require reserves or new money. Ask who contributes, and what happens to your percentage if you do not.',
          'Ремонт, слабый сезон или долг могут потребовать резервов или новых вложений. Спросите, кто вносит деньги и что происходит с вашим процентом, если вы не вносите.'))
    h += ('<section class="sec" id="see"><div class="c"><div class="g2"><div class="rv">%s%s%s</div>%s</div><div style="margin-top:40px">%s</div><div style="margin-top:56px">%s</div></div></section>') % (
        eb('04 · See it together', '04 · Посмотрите вместе'), t('A place your family can walk into.', 'Место, куда ваша семья может прийти.', 'h2'),
        t('Book a treatment together, meet the team and see the rooms. Then decide with the accounts in front of you.',
          'Запишитесь на процедуру вместе, познакомьтесь с командой и посмотрите кабинеты. А решение принимайте, держа перед глазами отчётность.', 'p', 'lead'),
        video_tour('THE FACES Ubud', 'THE FACES Ubud'), gallery(GAL) + plans(), founders() + media() + research())
    qs = [('Who in our family will hold the stake?', 'Кто в нашей семье будет владельцем доли?'), ('What do we see every month?', 'Что мы будем видеть каждый месяц?'),
          ('What do we vote on?', 'По каким вопросам мы голосуем?'), ('How much is kept as reserves?', 'Сколько остаётся в резерве?'),
          ('What if we need the money back?', 'Что, если нам понадобятся деньги?'), ('What if the spa needs more capital?', 'Что, если спа понадобится капитал?')]
    h += '<section class="sec alt" id="faq"><div class="c">%s%s%s</div></section>' % (eb('Questions', 'Вопросы'), t('Common questions', 'Частые вопросы', 'h2'), faq(FAQ_COMMON))
    h += ('<section class="sec dark" id="contact"><div class="c g2" style="align-items:start"><div class="rv">%s%s%s<ul class="ticks" style="margin-top:18px">%s</ul><div class="acts">%s</div></div>%s</div></section>') % (
        eb('05 · Private family briefing', '05 · Семейная встреча'), t('Put the questions on the table, together.', 'Задайте эти вопросы вместе.', 'h2'),
        t('A private briefing with the founders, by video or at the spa in Ubud. Bring the questions below.', 'Личная встреча с основателями — по видео или в спа в Убуде. Возьмите с собой эти вопросы.', 'p'),
        ''.join(t(a, b, 'li') for a, b in qs), call_btn('btn ow') + chat_btns(),
        form(pid, 'Arrange a private family briefing', 'Назначить семейную встречу', 'Tell us who will join and when suits you.', 'Напишите, кто будет участвовать и когда вам удобно.', 'Send my request', 'Отправить запрос'))
    h += foot('Arrange a family briefing', 'Назначить встречу', 'contact')
    page(pid, ten, tru, 'What the stake includes, how decisions and payouts could work, and what to clarify before your family commits capital.', 'Что входит в долю, как могли бы работать решения и выплаты и что прояснить до вложения семейного капитала.', wrap(pid, ten, tru, h))


# ---------------------------------------------------------------- output

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&display=swap&subset=cyrillic" rel="stylesheet">')
EXTRA_FONT = {'ar': 'Noto+Sans+Arabic', 'zh': 'Noto+Sans+SC', 'ja': 'Noto+Sans+JP', 'th': 'Noto+Sans+Thai'}


def font_links(lang):
    x = FONTS
    if lang in EXTRA_FONT:
        x += '<link href="https://fonts.googleapis.com/css2?family=%s:wght@300;400;500;600&display=swap" rel="stylesheet">' % EXTRA_FONT[lang]
    return x


def langsel(cur, href):
    return ''.join('<option value="%s" data-l="%s"%s>%s</option>' % (href(l), l, ' selected' if l == cur else '', LANG_NAMES[l]) for l in LANGS)


def render_all():
    global CUR
    for l in LANGS:
        CUR = l
        lifestyle()
        investor()
        operating()
        family()
    CUR = 'en'


def build_static():
    for slug, by in PAGES.items():
        for l, p in by.items():
            d = os.path.join(D, slug) if l == 'en' else os.path.join(D, slug, l)
            base = '../assets' if l == 'en' else '../../assets'
            up = '' if l == 'en' else '../'
            href = lambda x, up=up: (up or './') if x == 'en' else up + x + '/'
            body = p['body'].replace(A, base).replace('%%LANGSEL%%', langsel(l, href))
            os.makedirs(d, exist_ok=True)
            html = ('<!doctype html><html lang="%s"%s><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                    '<meta name="robots" content="noindex,nofollow"><title>%s</title><meta name="description" content="%s">%s'
                    '<link rel="stylesheet" href="%s/site.css"></head><body class="tful-body">%s<script src="%s/app.js"></script><script src="%s/wa-gate.js"></script></body></html>') % (
                l, ' dir="rtl"' if l == 'ar' else '', p['title'], p['desc'].replace('"', '&quot;'), font_links(l), base, body, base, base)
            open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
    links = ''.join('<a class="card hov" style="text-decoration:none" href="%s/"><span class="eb">/%s/</span><h3 style="margin:0">%s</h3><p class="small">%s</p></a>' % (
        s_, s_, by['en']['title'].split(' · ')[0], ' · '.join('<a href="%s/%s">%s</a>' % (s_, '' if l == 'en' else l + '/', l.upper()) for l in LANGS)) for s_, by in PAGES.items())
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
            '<title>THE FACES Ubud · landing drafts</title>%s<link rel="stylesheet" href="assets/site.css"></head><body class="tful-body"><div id="tful" data-page="index">'
            '<section class="sec"><div class="c"><span class="eb">Drafts · 10 languages</span><h2>THE FACES Ubud · 4 landings</h2><div class="g4">%s</div></div></section></div></body></html>') % (FONTS, links)
    open(os.path.join(D, 'index.html'), 'w', encoding='utf-8').write(html)


def build_plugin():
    if os.path.isdir(PLUG):
        shutil.rmtree(PLUG)
    os.makedirs(os.path.join(PLUG, 'pages'))
    shutil.copytree(os.path.join(D, 'assets'), os.path.join(PLUG, 'assets'))
    meta = {'langs': LANGS, 'names': LANG_NAMES, 'fonts': EXTRA_FONT, 'pages': {}}
    for slug, by in PAGES.items():
        meta['pages'][slug] = {}
        for l, p in by.items():
            open(os.path.join(PLUG, 'pages', '%s.%s.html' % (slug, l)), 'w', encoding='utf-8').write(p['body'])
            meta['pages'][slug][l] = {'title': p['title'], 'desc': p['desc']}
    json.dump(meta, open(os.path.join(PLUG, 'pages', 'pages.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    shutil.copy(os.path.join(D, 'plugin-src', 'thefaces-ubud-landings.php'), PLUG)
    u49 = os.path.join(D, '..', 'PEGAR-the-faces-ubud-venta.html')   # page 5: the Ubud 49% page
    if os.path.exists(u49):
        shutil.copy(u49, os.path.join(PLUG, 'pages', 'ubud49.html'))
    q = os.path.join(D, '..', 'quiet')   # Quiet Luxury design (python3 ../quiet/build_quiet.py first)
    if os.path.isdir(os.path.join(q, 'out', 'pages')):
        shutil.copytree(os.path.join(q, 'out', 'pages'), os.path.join(PLUG, 'pages', 'quiet'))
        os.makedirs(os.path.join(PLUG, 'assets', 'quiet'))
        for f in ('quiet.css', 'quiet.js'):
            shutil.copy(os.path.join(q, f), os.path.join(PLUG, 'assets', 'quiet', f))
        shutil.copytree(os.path.join(q, 'img'), os.path.join(PLUG, 'assets', 'quiet', 'img'))
        shutil.copytree(os.path.join(q, 'video'), os.path.join(PLUG, 'assets', 'quiet', 'video'))
    shutil.copy(os.path.join(D, 'plugin-src', 'readme.txt'), PLUG)
    z = os.path.join(PLUG, '..', 'thefaces-ubud-landings.zip')
    if os.path.exists(z):
        os.remove(z)
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        for r, _, fs in os.walk(PLUG):
            for f in fs:
                full = os.path.join(r, f)
                zf.write(full, os.path.relpath(full, os.path.join(PLUG, '..')))
    print('plugin:', os.path.relpath(z, D), '%.1f MB' % (os.path.getsize(z) / 1e6))


if __name__ == '__main__':
    shutil.copy(os.path.join(D, '..', 'whatsapp-fix', 'wa_gate.js'), os.path.join(D, 'assets', 'wa-gate.js'))   # qualification window before WhatsApp
    import sys
    if 'strings' in sys.argv:   # dump the English source strings for translators
        global_cur = CUR
        lifestyle(); investor(); operating(); family()
        os.makedirs(os.path.join(D, 'i18n'), exist_ok=True)
        json.dump(SEEN, open(os.path.join(D, 'i18n', 'strings.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print(len(SEEN), 'strings')
        raise SystemExit
    load_tr()
    missing = {l: [x for x in SEEN if x not in TR.get(l, {})] for l in TR}
    render_all()
    build_static()
    if os.path.exists(os.path.join(D, 'plugin-src', 'thefaces-ubud-landings.php')):
        build_plugin()
    for l in LANGS:
        if l not in ('en', 'ru') and l not in TR:
            print('WARNING: no translation file for', l, '(falls back to English)')
    print('ok')
