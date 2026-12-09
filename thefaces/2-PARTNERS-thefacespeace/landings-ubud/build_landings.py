# -*- coding: utf-8 -*-
"""THE FACES PARTNERS · four Ubud landings (EN default + RU), one simulator model, shared assets.

  python3 build_landings.py      -> ubud-lifestyle/, ubud-investor/, ubud-operating-partner/, ubud-family/, index.html

Pages are drafts (noindex) until the financial, legal and contact-channel checks are done.
"""
import os

D = os.path.dirname(os.path.abspath(__file__))
A = '../assets'


def t(en, ru, tag='span', cls='', attrs=''):
    c = (' ' + cls) if cls else ''
    return '<%s class="l-en%s"%s>%s</%s><%s class="l-ru%s"%s>%s</%s>' % (tag, c, attrs, en, tag, tag, c, attrs, ru, tag)


def opt(value, en, ru, sel=False):
    return '<option value="%s" data-en="%s" data-ru="%s"%s>%s</option>' % (value, en, ru, ' selected' if sel else '', en)


# ---------------------------------------------------------------- shared blocks

DISCLAIMER = t(
    'Information only. Not a public offer and not an offer of securities. Simulator figures are editable assumptions, not forecasts or reported results. '
    'Profit varies, distributions can be zero and capital can be lost. Terms are set only in a signed agreement after due diligence and only where permitted by the applicable law.',
    'Только для информации. Не публичная оферта и не предложение ценных бумаг. Цифры в калькуляторе — редактируемые допущения, а не прогноз и не отчётные данные. '
    'Прибыль меняется, выплаты могут быть нулевыми, капитал может быть потерян. Условия фиксируются только в подписанном соглашении после проверки и только там, где это допускает применимое право.', 'p', 'tiny')

SRC_OFFICIAL = t('Source: THE FACES Ubud offer page (thefacespeace.com) and salon page (thefacesbali.com), as published. Not independently verified.',
                 'Источник: страница предложения THE FACES Ubud (thefacespeace.com) и страница салона (thefacesbali.com), как опубликовано. Независимо не проверялось.', 'span', 'src')


def head(pid, ten, tru, desc):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex,nofollow"><title>%s</title><meta name="title-en" content="%s"><meta name="title-ru" content="%s">'
            '<meta name="description" content="%s">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&display=swap&subset=cyrillic" rel="stylesheet">'
            '<link rel="stylesheet" href="%s/site.css"></head><body data-page="%s">'
            '<div class="draft">%s</div>') % (ten, ten, tru, desc, A, pid,
                                              t('Draft for review · not published', 'Черновик для проверки · не опубликовано'))


def top(cta_en, cta_ru, target):
    return ('<header class="top"><div class="c"><a class="brand" href="#"><img src="%s/img/logo-dark.png" alt="THE FACES"><small>PARTNERS</small></a>'
            '<div class="topr"><div class="lang" role="group" aria-label="Language"><button data-l="en" aria-pressed="true">EN</button>'
            '<button data-l="ru" aria-pressed="false">RU</button></div>'
            '<a class="btn" href="#%s" data-cta="top">%s</a></div></div></header>') % (A, target, t(cta_en, cta_ru))


def foot(sticky_en, sticky_ru, target):
    return ('<footer class="foot"><div class="c"><img src="%s/img/logo-white.png" alt="THE FACES">'
            '<p>THE FACES PARTNERS · Ubud, Bali · info@thefacespeace.com · WhatsApp +62 821 4708 7927 · Telegram @thefaces2025</p>%s'
            '<p class="tiny">%s</p></div></footer>'
            '<div class="sticky"><a class="btn" href="#%s" data-cta="sticky">%s</a></div>'
            '<script src="%s/app.js"></script></body></html>') % (
        A, DISCLAIMER,
        t('Market references are seller listings reviewed on 9 December 2026; IDR converted at an assumed 16,000 IDR/USD.',
          'Рыночные ориентиры — объявления продавцов, просмотренные 9 декабря 2026 г.; пересчёт по допущению 16 000 IDR/USD.'),
        target, t(sticky_en, sticky_ru), A)


FACTS = [
    ('≈ 169 m²', 'two floors, equipped', 'два этажа, с оборудованием'),
    ('~3', 'years operating in Ubud', 'года работы в Убуде'),
    ('2013', "founders' first salon in Bali", 'первый салон основателей на Бали'),
    ('Kedewatan', 'Ubud, Bali', 'Убуд, Бали'),
]


def facts(dark=False):
    cells = ''.join('<div class="stat"><b>%s</b>%s</div>' % (v, t(en, ru)) for v, en, ru in FACTS)
    return ('<div class="g4 keep">%s</div><p class="tiny" style="margin-top:14px">%s %s</p>') % (
        cells,
        t('The ~3 years refer to this Ubud location; 2013 refers to the founders’ track record in Bali.',
          '«~3 года» — это возраст салона в Убуде; 2013 — опыт основателей на Бали.'), SRC_OFFICIAL)


def terms_table():
    rows = [
        (t('Proposed entry price (published)', 'Предлагаемая цена входа (опубликована)'), 'USD 300,000', t('Asking price, negotiable terms set in the agreement', 'Запрашиваемая цена; условия — в соглашении')),
        (t('Shares', 'Доля в капитале'), t('up to 49%', 'до 49%'), t('Equity percentage', 'Процент акций')),
        (t('Profit share', 'Доля прибыли'), t('up to 50%', 'до 50%'), t('A separate percentage, subject to the final terms', 'Отдельный процент, по итоговым условиям')),
        (t('Distributions', 'Выплаты'), t('monthly', 'ежемесячно'), t('Subject to performance and to the agreement', 'Зависят от результатов и соглашения')),
        (t('Reporting', 'Отчётность'), t('monthly financial report', 'ежемесячный финансовый отчёт'), t('Scope to be set in the agreement', 'Объём — в соглашении')),
        (t('Brand and management', 'Бренд и управление'), t('stay with the founders', 'остаются у основателей'), t('THE FACES runs daily operations', 'Операционную работу ведёт THE FACES')),
    ]
    tr = ''.join('<tr><td data-h="%s">%s</td><td class="n" data-h="%s">%s</td><td class="wide" data-h="">%s</td></tr>' % ('', a, '', b, c) for a, b, c in rows)
    return ('<div class="tw"><table class="stack"><thead><tr><th>%s</th><th class="n">%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div>%s'
            % (t('Term', 'Условие'), t('Published', 'Опубликовано'), t('Note', 'Комментарий'), tr, SRC_OFFICIAL))


def implied():
    return ('<div class="card"><span class="eb">%s</span><div class="stat" style="border:0;padding:0"><b>USD 612,245</b></div>'
            '<p class="small" style="margin-top:10px">%s</p></div>') % (
        t('Implied value at the asking price', 'Подразумеваемая стоимость по запрашиваемой цене'),
        t('USD 300,000 ÷ 49% = the value of 100% of Ubud’s equity implied by the asking price. It is not an independent valuation, not a price for 100% and not a value of the THE FACES brand or group.',
          '300 000 USD ÷ 49% = стоимость 100% капитала салона в Убуде, которая следует из запрашиваемой цены. Это не независимая оценка, не цена 100% и не стоимость бренда или группы THE FACES.'))


# ---------------------------------------------------------------- simulator

def ctrl(name, en, ru, value, kind='input', options=None):
    lab = '<em>%s</em>%s' % (t('Editable assumption', 'Редактируемое допущение'), t(en, ru))
    if kind == 'select':
        return '<label>%s<select data-in="%s">%s</select></label>' % (lab, name, ''.join(options))
    return '<label>%s<input data-in="%s" type="number" inputmode="decimal" value="%s" step="any"></label>' % (lab, name, value)


def simulator(depth, sid):
    ctrls = ''.join([
        ctrl('right', 'Partner’s economic right', 'Экономическое право партнёра', '', 'select',
             [opt('49', '49% (shares)', '49% (доля в капитале)', True), opt('50', '50% (sensitivity, subject to contract)', '50% (чувствительность, по договору)')]),
        ctrl('ratio', 'Share of profit distributed, %', 'Доля прибыли к выплате, %', 80),
        ctrl('margin', 'Distributable margin on revenue, %', 'Распределяемая маржа от выручки, %', 22),
        ctrl('fx', 'Exchange rate, IDR per USD', 'Курс, IDR за 1 USD', 16000),
        ctrl('price', 'Entry price tested', 'Тестируемая цена входа', '', 'select',
             [opt('300000', 'USD 300,000 (published)', '300 000 USD (опубликовано)', True),
              opt('250000', 'USD 250,000 (test)', '250 000 USD (тест)'), opt('200000', 'USD 200,000 (test)', '200 000 USD (тест)')]),
    ])
    margin_note = t('The margin should already cover salaries, rent, consumables, marketing, utilities, business taxes, debt service and reserves.',
                    'Маржа должна уже учитывать зарплаты, аренду, расходные материалы, маркетинг, коммунальные платежи, налоги бизнеса, обслуживание долга и резервы.', 'p', 'tiny')
    if depth == 'short':
        ctrl_block = '<details class="more" style="margin:0 0 18px;border:0;padding:0"><summary>%s</summary><div class="ctrls" style="margin-top:14px">%s</div>%s</details>' % (
            t('Edit the assumptions (49% · 80% distributed · 22% margin · 16,000 IDR/USD)', 'Изменить допущения (49% · 80% к выплате · маржа 22% · 16 000 IDR/USD)'), ctrls, margin_note)
    else:
        ctrl_block = '<div class="ctrls">%s</div>%s' % (ctrls, margin_note)

    scen = ''
    for k, (p, en, ru) in enumerate([(6000, 'Scenario A', 'Сценарий A'), (8000, 'Scenario B', 'Сценарий B'), (10000, 'Scenario C', 'Сценарий C')]):
        scen += ('<div class="card" data-scen><h4>%s</h4><label class="small" style="display:block">%s'
                 '<input data-in="profit" type="number" inputmode="decimal" value="%d" step="any" style="width:100%%;margin-top:6px;padding:10px;border:1px solid var(--line);font:500 15px Montserrat,Arial,sans-serif"></label>'
                 '<div class="small" style="margin-top:12px">%s</div><div class="big" data-out="m"></div>'
                 '<div class="row"><span>%s</span><b data-out="a"></b></div>'
                 '<div class="row"><span>%s</span><b data-out="pb"></b></div>'
                 '<div class="row"><span>%s</span><b data-out="s50"></b></div></div>') % (
            t(en, ru), t('Salon’s monthly distributable profit, USD (assumption)', 'Распределяемая прибыль салона в месяц, USD (допущение)'), p,
            t('Partner payout per month', 'Выплата партнёру в месяц'),
            t('Per year', 'В год'), t('Simple payback', 'Простая окупаемость'),
            t('Sensitivity: 50% right, 100% distributed', 'Чувствительность: 50% и 100% к выплате'))
    pane1 = ('<div class="pane" id="%s-p1" role="tabpanel">%s<div class="scen">%s</div>'
             '<p class="tiny" style="margin-top:14px">%s</p></div>') % (
        sid, t('Example inputs, not reported results. Replace them with figures from the accounts reviewed under NDA.',
               'Примерные значения, а не отчётные данные. Замените их цифрами из отчётности, полученной по NDA.', 'p', 'note'),
        scen,
        t('Partner payout = max(0, distributable profit × share distributed × economic right). Simple payback = entry price ÷ annual payout; it assumes the same payout repeats every year and ignores taxes, fees, timing and exit value. With a zero payout it shows “No calculation”.',
          'Выплата партнёру = max(0; распределяемая прибыль × доля к выплате × экономическое право). Простая окупаемость = цена входа ÷ годовая выплата; предполагается, что выплата повторяется каждый год, без учёта налогов, комиссий, сроков и стоимости выхода. При нулевой выплате — «Без расчёта».'))

    rows = ''.join(('<tr data-target><td data-h="%s"><input data-in="target" type="number" inputmode="decimal" value="%d" step="any"></td>'
                    '<td class="n" data-h="%s" data-out="dist"></td><td class="n" data-h="%s" data-out="revusd"></td><td class="n" data-h="%s" data-out="revidr"></td></tr>')
                   % ('USD', v, 'USD', 'USD', 'IDR', ) for v in (6000, 8000, 10000))
    pane2 = ('<div class="pane" id="%s-p2" role="tabpanel" hidden>%s<div class="tw"><table class="stack"><thead><tr>'
             '<th>%s</th><th class="n">%s</th><th class="n">%s</th><th class="n">%s</th></tr></thead><tbody>%s</tbody></table></div>'
             '<p class="tiny" style="margin-top:12px">%s</p></div>') % (
        sid, t('Work backwards from a monthly payout target to the turnover Ubud would need. Targets are hypothetical inputs.',
               'Расчёт в обратную сторону: от целевой ежемесячной выплаты партнёру к выручке, которая понадобилась бы салону. Цели — гипотетические значения.', 'p', 'note'),
        t('Monthly payout target to the partner', 'Целевая выплата партнёру в месяц'),
        t('Distributable profit needed before distribution', 'Нужная распределяемая прибыль до выплаты'),
        t('Monthly revenue needed, USD', 'Нужная выручка в месяц, USD'), t('Monthly revenue needed, IDR', 'Нужная выручка в месяц, IDR'), rows,
        t('Required profit = target ÷ (share distributed × economic right). Required revenue = required profit ÷ distributable margin.',
          'Нужная прибыль = цель ÷ (доля к выплате × экономическое право). Нужная выручка = нужная прибыль ÷ распределяемая маржа.'))

    tabs = [('p1', 'How much would the partner receive?', 'Сколько получил бы партнёр?'),
            ('p2', 'What would Ubud need to turn over?', 'Какую выручку должен сделать салон?')]
    pane3 = ''
    if depth == 'full':
        tabs.append(('p3', '12 months and stress test', '12 месяцев и стресс-тест'))
        names_en = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        names_ru = ['Янв', 'Фев', 'Мар', 'Апр', 'Май', 'Июн', 'Июл', 'Авг', 'Сен', 'Окт', 'Ноя', 'Дек']
        mixed = [6000, 6000, 8000, 8000, 8000, 8000, 8000, 8000, 8000, 10000, 10000, 10000]
        mrows = ''.join(('<tr data-month><td data-h="">%s</td><td class="n" data-h="USD"><input type="number" inputmode="decimal" value="%d" step="any"></td>'
                         '<td class="n" data-h="USD" data-out="dist"></td><td class="n" data-h="IDR" data-out="revidr"></td></tr>') % (t(e, r), v)
                        for e, r, v in zip(names_en, names_ru, mixed))
        pane3 = ('<div class="pane" id="%s-p3" role="tabpanel" hidden>'
                 '<div class="presets">'
                 '<button data-preset="mixed" class="on">%s</button><button data-preset="p6">USD 6,000 × 12</button>'
                 '<button data-preset="p8">USD 8,000 × 12</button><button data-preset="p10">USD 10,000 × 12</button><button data-preset="stress">%s</button></div>'
                 '<div class="note" data-stress hidden>%s</div>'
                 '<div class="tw" style="margin-top:12px"><table class="stack"><thead><tr><th>%s</th><th class="n">%s</th><th class="n">%s</th><th class="n">%s</th></tr></thead><tbody>%s</tbody></table></div>'
                 '<div class="totals"><div class="card"><span class="eb">%s</span><div class="big" style="font-size:30px;font-weight:300" data-out="ytotal"></div></div>'
                 '<div class="card"><span class="eb">%s <b data-out="price"></b></span><div class="big" style="font-size:30px;font-weight:300" data-out="ypb"></div></div>'
                 '<div class="card"><span class="eb">%s</span><div class="big" style="font-size:22px;font-weight:300" data-out="yrev"></div></div></div>'
                 '<p class="tiny" style="margin-top:12px">%s</p></div>') % (
            sid, t('Mixed example', 'Смешанный пример'), t('Stress: loss, zero payout', 'Стресс: убыток, выплата ноль'),
            t('Stress scenario: the business makes a loss (for example, distributable profit of −USD 3,000 a month). The payout formula floors at zero, so the partner receives nothing that year, and a loss may require reserves or additional capital.',
              'Стресс-сценарий: бизнес убыточен (например, распределяемая прибыль −3 000 USD в месяц). Формула выплаты не опускается ниже нуля, поэтому партнёр в этот год не получает ничего, а убыток может потребовать резервов или дополнительного капитала.'),
            t('Month', 'Месяц'), t('Partner payout', 'Выплата партнёру'), t('Profit needed', 'Нужная прибыль'), t('Revenue needed', 'Нужная выручка'), mrows,
            t('Simulated annual payout', 'Смоделированная выплата за год'), t('Simple payback at', 'Простая окупаемость при цене'),
            t('Average monthly revenue needed', 'Средняя нужная выручка в месяц'),
            t('The mixed example (2 months at USD 6,000, 7 at USD 8,000 and 3 at USD 10,000 = USD 98,000 simulated per year) is illustrative; the month order means nothing. All values are editable.',
              'Смешанный пример (2 месяца по 6 000 USD, 7 по 8 000 и 3 по 10 000 = 98 000 USD смоделированной выплаты за год) — иллюстрация; порядок месяцев ничего не значит. Все значения можно изменить.'))
    tabbar = ''.join('<button role="tab" aria-selected="%s" aria-controls="%s-%s">%s</button>' % ('true' if i == 0 else 'false', sid, p, t(en, ru))
                     for i, (p, en, ru) in enumerate(tabs))
    return '<div class="sim" data-sim id="%s"><div class="tabs" role="tablist">%s</div><div class="pane" style="padding-bottom:0">%s</div>%s%s%s</div>' % (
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


def comparison():
    rows = ''
    for en, ru, pidr, pusd, fidr, fusd, nen, nru, src in COMPS:
        prof = ('%s ≈ <b>%s</b>' % (fidr, usd(fusd))) if fusd else t('No public figure', 'Нет публичных данных')
        rows += ('<tr><td data-h="">%s<span class="src">%s</span></td><td class="n" data-h="%s">%s ≈ <b>%s</b></td><td class="n" data-h="%s">%s</td>'
                 '<td class="wide" data-h="">%s</td></tr>') % (
            t(en, ru), t('Seller listing · %s · reviewed 9 Dec 2026' % src, 'Объявление продавца · %s · просмотрено 9.12.2026' % src),
            'Price', pidr, usd(pusd), 'Profit', prof, t(nen, nru))
    rows = ('<tr class="hl"><td data-h="">%s<span class="src">%s</span></td><td class="n" data-h="Price">USD 300,000</td><td class="n" data-h="Profit">%s</td><td class="wide" data-h="">%s</td></tr>' % (
        t('THE FACES Ubud · proposed stake', 'THE FACES Ubud · предлагаемая доля'), t('Published offer', 'Опубликованное предложение'),
        t('Under NDA', 'По NDA'),
        t('Up to 49% of shares and up to 50% of profit in an operating spa; brand and management stay with the founders. Implied 100% value at the asking price: USD 612,245.',
          'До 49% акций и до 50% прибыли работающего спа; бренд и управление остаются у основателей. Подразумеваемая стоимость 100% по запрашиваемой цене: 612 245 USD.'))) + rows
    return ('<div class="tw"><table class="stack"><thead><tr><th>%s</th><th class="n">%s</th><th class="n">%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="tiny" style="margin-top:12px">%s</p>') % (
        t('Reference', 'Объект'), t('Published price', 'Цена в объявлении'), t('Declared annual profit', 'Заявленная годовая прибыль'),
        t('What would change the comparison', 'Что меняет сравнение'), rows,
        t('Listings reviewed on 9 December 2026. USD at an assumed 16,000 IDR/USD for comparison only. Profit figures are sellers’ statements about the whole business, not verified. A minority stake, a 100% purchase and an operator with brand rights buy different packages: do not compare a competitor’s whole-business profit with the simulated payout of a stake.',
          'Объявления просмотрены 9 декабря 2026 г. Пересчёт в USD по допущению 16 000 IDR/USD — только для сравнения. Прибыль — заявления продавцов о бизнесе целиком, не проверены. Миноритарная доля, покупка 100% и оператор с правами на бренд — это разные пакеты: не сравнивайте прибыль всего бизнеса конкурента со смоделированной выплатой по доле.'))


def price_test():
    return ('<div class="g3">'
            '<div class="card"><span class="eb">%s</span><div class="stat" style="border:0;padding:0"><b>≈ 3.6×</b></div><p class="small">%s</p></div>'
            '<div class="card"><span class="eb">%s</span><div class="stat" style="border:0;padding:0"><b>4.8×</b></div><p class="small">%s</p></div>'
            '<div class="card" style="border-color:var(--gold)"><span class="eb">%s</span><div class="stat" style="border:0;padding:0"><b>USD 128k–168k</b></div><p class="small">%s</p></div>'
            '</div><p class="tiny" style="margin-top:12px">%s</p>') % (
        t('Premium salon, Canggu', 'Салон, Чангу'), t('USD 318,750 asked ÷ USD 87,500 declared annual profit', '318 750 USD ÷ 87 500 USD заявленной годовой прибыли'),
        t('Spa and restaurant, Ubud', 'Спа и ресторан, Убуд'), t('USD 600,000 asked ÷ USD 125,000 declared annual profit', '600 000 USD ÷ 125 000 USD заявленной годовой прибыли'),
        t('Profit the implied value would need', 'Прибыль, нужная для подразумеваемой стоимости'),
        t('USD 612,245 ÷ 4.8 to ÷ 3.6: comparable, sustainable annual profit for 100% of Ubud that the two listings’ multiples would require.',
          '612 245 USD ÷ 4,8 … ÷ 3,6: сопоставимая устойчивая годовая прибыль 100% салона, которую требовали бы мультипликаторы двух объявлений.'),
        t('A price test based on two seller listings, not a valuation. The accounts under NDA are what confirm or reject it.',
          'Проверка цены по двум объявлениям продавцов, а не оценка. Подтвердить или опровергнуть её может только отчётность по NDA.'))


# ---------------------------------------------------------------- form

def form(pid, title_en, title_ru, sub_en, sub_ru, btn_en, btn_ru):
    return ('<form class="form" data-lead="%s" novalidate><h3>%s</h3><p class="small">%s</p>'
            '<label>%s<input name="name" autocomplete="name" required></label>'
            '<label>E-mail<input name="email" type="email" autocomplete="email" required></label>'
            '<label>%s<select name="horizon">%s</select></label>'
            '<label>%s<textarea name="question" data-ph-en="%s" data-ph-ru="%s"></textarea></label>'
            '<div class="err" aria-live="polite"></div>'
            '<button class="btn" type="submit" style="width:100%%">%s</button>'
            '<div class="ready" aria-live="polite"><p class="st small" style="margin:0"></p><div class="acts">'
            '<a class="btn" data-send="mail" href="#">E-mail</a><a class="btn o" data-send="wa" href="#" target="_blank" rel="noopener">WhatsApp</a>'
            '<button type="button" class="btn o" data-send="copy">%s</button></div></div>'
            '<p class="tiny" style="margin:14px 0 0">%s</p></form>') % (
        pid, t(title_en, title_ru), t(sub_en, sub_ru), t('Name', 'Имя'), t('Investment horizon', 'Горизонт инвестиций'),
        opt('0-3', 'Within 3 months', 'В течение 3 месяцев') + opt('3-6', '3–6 months', '3–6 месяцев', True) + opt('6-12', '6–12 months', '6–12 месяцев') + opt('explore', 'Just exploring', 'Пока изучаю'),
        t('Question (optional)', 'Вопрос (необязательно)'),
        'What would you like to know first?', 'Что вы хотели бы узнать в первую очередь?',
        t(btn_en, btn_ru), t('Copy message', 'Скопировать'),
        t('We reply personally. Your details are used only to answer this enquiry.', 'Мы отвечаем лично. Данные используются только для ответа на этот запрос.'))


def call_btn(cls='btn o'):
    return '<a class="%s" href="#" data-call>%s</a>' % (cls, t('Book a private call', 'Записаться на звонок'))


def hero(img, eb, h1, lead, ctas, chips='', light=False, pos='center'):
    if light:
        return '<section class="hero light"><div class="c in">%s%s%s%s%s</div></section>' % (eb, h1, lead, ctas, chips)
    return ('<section class="hero"><div class="bg" style="background-image:url(%s/img/%s);background-position:%s"></div><div class="shade"></div>'
            '<div class="c in">%s%s%s%s%s</div></section>') % (A, img, pos, eb, h1, lead, ctas, chips)


def write(slug, html):
    os.makedirs(os.path.join(D, slug), exist_ok=True)
    open(os.path.join(D, slug, 'index.html'), 'w', encoding='utf-8').write(html)


# ================================================================ 1 · LIFESTYLE

def lifestyle():
    pid = 'ubud-lifestyle'
    h = head(pid, 'A stake in a Bali spa that’s already open · THE FACES Ubud', 'Доля в уже работающем спа на Бали · THE FACES Ubud',
             'See how THE FACES Ubud operates today and how a proposed stake works.')
    h += top('Private call', 'Звонок', 'contact')
    h += hero('spa-lounge.jpg', t('THE FACES Ubud · Bali', 'THE FACES Ubud · Бали', 'span', 'eb'),
              t('A stake in a Bali spa that’s <em style="font-style:normal;color:var(--goldL)">already open.</em>', 'Доля в спа на Бали, который <em style="font-style:normal;color:var(--goldL)">уже работает.</em>', 'h1'),
              t('See how THE FACES Ubud operates today, what the proposed stake includes and how a share of profit would be calculated.',
                'Посмотрите, как THE FACES Ubud работает сегодня, что входит в предлагаемую долю и как рассчитывалась бы доля прибыли.', 'p', 'lead'),
              '<div class="acts"><a class="btn l" href="#today" data-cta="hero">%s</a>%s</div>' % (t('Explore the Ubud opportunity', 'Узнать о возможности в Убуде'), call_btn('btn ow')),
              '<div class="chips"><span class="chip">%s</span><span class="chip">%s</span><span class="chip">%s</span></div>' % (
                  t('Open and operating', 'Открыт и работает'), t('Visit before you decide', 'Можно приехать до решения'), t('Run day to day by THE FACES', 'Ежедневно управляет THE FACES')))
    # operating salon
    h += ('<section class="sec" id="today"><div class="c g2"><div>%s%s%s%s<div style="margin-top:28px">%s</div></div>'
          '<div class="ph-grid"><img src="%s/img/spa-interior.jpg" alt="THE FACES Ubud interior" loading="lazy"><img src="%s/img/spa-room.jpg" alt="Treatment room" loading="lazy"><img src="%s/img/spa-front.jpg" alt="Entrance" loading="lazy"></div></div></section>') % (
        t('01 · Today', '01 · Сегодня', 'span', 'eb'),
        t('An operating spa, not a plan.', 'Работающий спа, а не проект.', 'h2'),
        t('THE FACES Ubud is a beauty and wellness spa in Kedewatan, Ubud. The space is built and equipped, the team is in place and guests are booked every day.',
          'THE FACES Ubud — бьюти- и wellness-спа в Кедеватане, Убуд. Помещение построено и оборудовано, команда работает, гости записываются каждый день.', 'p', 'lead'),
        t('Bali is the setting, not the promise: what you can assess here is a working business you can walk into, meet the team and see in operation.',
          'Бали — это контекст, а не обещание: оценивать здесь можно работающий бизнес, в который можно зайти, познакомиться с командой и увидеть его в работе.', 'p'),
        facts(), A, A, A)
    # what you skip
    skip = [('Finding and negotiating a site', 'Поиск и аренда помещения'), ('Design and build-out', 'Дизайн и строительство'),
            ('Licences and setup', 'Лицензии и запуск'), ('Hiring and training a team', 'Набор и обучение команды'),
            ('The first months of finding guests', 'Первые месяцы поиска гостей')]
    h += ('<section class="sec alt"><div class="c g2"><div>%s%s%s</div><div class="card"><h3>%s</h3><ul class="ticks cross">%s</ul>%s</div></div></section>') % (
        t('02 · What you skip', '02 · Что не придётся делать', 'span', 'eb'),
        t('Opening a spa is a project. Joining one is a decision.', 'Открыть спа — это проект. Войти в работающий — это решение.', 'h2'),
        t('A new opening goes through site, build-out, permits and hiring before the first guest. THE FACES Ubud has already done those steps. What remains to assess is how the business performs and what the partnership agreement gives you.',
          'Новое открытие проходит через поиск помещения, стройку, разрешения и набор персонала ещё до первого гостя. THE FACES Ubud эти шаги уже прошёл. Остаётся оценить, как работает бизнес и что даёт партнёрское соглашение.', 'p', 'lead'),
        t('Steps already behind the Ubud spa', 'Этапы, которые у спа в Убуде уже позади'),
        ''.join(t(a, b, 'li') for a, b in skip),
        t('The business still carries operating risk: results vary month to month.', 'Операционный риск остаётся: результаты меняются от месяца к месяцу.', 'p', 'tiny'))
    # partner decisions
    dec = [('Price, percentage and profit share', 'Цена, процент доли и доля прибыли', 'pub'),
           ('Monthly report: what it contains', 'Ежемесячный отчёт: что в нём', 'agr'),
           ('Your vote on key decisions (budget, debt, new outlets)', 'Ваш голос по ключевым решениям (бюджет, долг, новые точки)', 'agr'),
           ('Distribution policy and reserves', 'Политика выплат и резервы', 'agr'),
           ('Exit: sale of your stake, first refusal, buy-back', 'Выход: продажа доли, преимущественное право, обратный выкуп', 'agr')]
    rows = ''.join('<tr><td class="wide" data-h="">%s</td><td data-h="">%s</td></tr>' % (
        t(a, b), '<span class="badge %s">%s</span>' % (s, t('Published', 'Опубликовано') if s == 'pub' else t('To agree', 'Согласовать'))) for a, b, s in dec)
    h += ('<section class="sec"><div class="c g2"><div>%s%s%s</div><div><div class="tw"><table class="stack"><tbody>%s</tbody></table></div>%s</div></div></section>') % (
        t('03 · What the partner keeps', '03 · Что остаётся за партнёром', 'span', 'eb'),
        t('You don’t run the spa. You keep the decisions that matter.', 'Спа управлять не нужно. Важные решения остаются за вами.', 'h2'),
        t('The founders keep the brand and run daily operations. The partnership agreement is where your rights are written: what you see every month, what you vote on and how you can exit.',
          'Бренд и ежедневное управление остаются у основателей. Ваши права фиксируются в партнёрском соглашении: что вы видите каждый месяц, по каким вопросам голосуете и как можете выйти.', 'p', 'lead'),
        rows, t('“To agree” means not yet published: it is set in the agreement.', '«Согласовать» — пока не опубликовано: фиксируется в соглашении.', 'p', 'tiny'))
    # short simulator
    h += ('<section class="sec alt" id="model"><div class="c">%s%s%s%s<p class="tiny" style="margin-top:14px">%s</p></div></section>') % (
        t('04 · A simple model', '04 · Простая модель', 'span', 'eb'),
        t('How a share of profit would turn into a payment.', 'Как доля прибыли превращалась бы в выплату.', 'h2'),
        t('Three example months. Change any figure and see how a slower month changes the result. These are assumptions, not reported results.',
          'Три примерных месяца. Измените любую цифру и посмотрите, как более слабый месяц меняет результат. Это допущения, а не отчётные данные.', 'p', 'lead'),
        simulator('short', 'sim-life'),
        t('A payout does not cover living costs by design, and a stake does not give residency or a visa.', 'Выплата не рассчитана на покрытие расходов на жизнь, а доля не даёт резидентства или визы.'))
    # visit or call
    h += ('<section class="sec dark" id="contact"><div class="c g2"><div>%s%s%s<ul class="ticks" style="margin-top:20px">%s</ul><div class="acts">%s</div></div>%s</div></section>') % (
        t('05 · Visit or call', '05 · Визит или звонок', 'span', 'eb'),
        t('Come as a guest. Or start with a private call.', 'Приезжайте как гость. Или начните с личного звонка.', 'h2'),
        t('You can book a treatment, meet the team and see the spa in operation before any decision. If you are not in Bali yet, we start with a 30-minute call with the founders, Anna and Evgenii Dubinin.',
          'До любого решения можно прийти на процедуру, познакомиться с командой и увидеть спа в работе. Если вы ещё не на Бали, начнём с 30-минутного звонка с основателями — Анной и Евгением Дубиниными.', 'p'),
        t('A visit as a guest, or a live video walk-through', 'Визит в роли гостя или видеопрогулка в реальном времени', 'li') + t('The full terms and accounts after an NDA', 'Полные условия и отчётность после NDA', 'li'),
        call_btn('btn ow'),
        form(pid, 'Plan a visit or a call', 'Визит или звонок', 'Tell us when you are in Bali, or ask for a call first.', 'Напишите, когда будете на Бали, или попросите сначала звонок.',
             'Prepare my request', 'Подготовить запрос'))
    h += foot('Explore the opportunity', 'Узнать подробнее', 'today')
    write(pid, h)


# ================================================================ 2 · INVESTOR

def investor():
    pid = 'ubud-investor'
    h = head(pid, 'Assess a 49% stake in an operating Ubud spa · THE FACES', 'Оценка доли 49% в работающем спа в Убуде · THE FACES',
             'The proposed USD 300,000 entry price, the implied equity value and the profit needed to support it.')
    h += top('Financial pack', 'Финансовый пакет', 'pack')
    h += ('<section class="hero" style="background:var(--deep)"><div class="c in"><div class="g2" style="align-items:start"><div>%s%s%s<div class="acts">%s%s</div></div>'
          '<div class="card" style="background:rgba(255,255,255,.04);border-color:rgba(255,255,255,.16)"><div class="g2" style="gap:22px">'
          '<div class="stat"><b>USD 300,000</b>%s</div><div class="stat"><b>%s</b>%s</div><div class="stat"><b>%s</b>%s</div><div class="stat"><b>USD 612,245</b>%s</div></div>'
          '<p class="tiny" style="margin-top:16px;color:rgba(255,255,255,.6)">%s</p></div></div></div></section>') % (
        t('THE FACES Ubud · deal summary', 'THE FACES Ubud · кратко о сделке', 'span', 'eb'),
        t('Assess a 49% stake in an operating Ubud spa.', 'Оцените долю 49% в работающем спа в Убуде.', 'h1'),
        t('Review the proposed USD 300,000 entry price, the implied equity value and the operating profit needed to support it.',
          'Изучите предлагаемую цену входа 300 000 USD, подразумеваемую стоимость капитала и операционную прибыль, которая нужна, чтобы её обосновать.', 'p', 'lead'),
        '<a class="btn l" href="#pack" data-cta="hero">%s</a>' % t('Request the financial pack', 'Запросить финансовый пакет'),
        '<a class="btn ow" href="#test" data-cta="hero_test">%s</a>' % t('See the price test', 'Проверка цены'),
        t('proposed entry price', 'предлагаемая цена входа'), t('up to 49%', 'до 49%'), t('of the shares', 'акций'),
        t('up to 50%', 'до 50%'), t('of profit, per final terms', 'прибыли, по итоговым условиям'),
        t('implied 100% equity value at the asking price', 'подразумеваемая стоимость 100% капитала по запрашиваемой цене'),
        t('Published terms; implied value = 300,000 ÷ 49%, not an independent valuation.', 'Опубликованные условия; подразумеваемая стоимость = 300 000 ÷ 49%, не независимая оценка.'))
    # scope & rights
    h += ('<section class="sec"><div class="c">%s%s<div class="g2" style="align-items:start;margin-top:26px"><div>%s</div><div>%s<div style="margin-top:22px">%s</div></div></div></div></section>') % (
        t('01 · Price, scope and rights', '01 · Цена, объём и права', 'span', 'eb'),
        t('What USD 300,000 buys, as published.', 'Что покупают 300 000 USD — по опубликованным данным.', 'h2'),
        terms_table(), implied(), facts())
    # comparables + price test
    h += ('<section class="sec alt" id="test"><div class="c">%s%s%s%s<h3 style="margin-top:44px">%s</h3>%s</div></section>') % (
        t('02 · Market', '02 · Рынок', 'span', 'eb'), '<h2>Bali market comparison</h2>',
        t('Similar entry prices can buy very different things: 100% of a newer salon, a business with a second line, or a minority stake in an operating spa whose brand and management stay with the founders.',
          'Похожая цена входа может покупать очень разное: 100% молодого салона, бизнес со вторым направлением или миноритарную долю в работающем спа, где бренд и управление остаются у основателей.', 'p', 'lead'),
        comparison(), t('Price test with the two closest listings', 'Проверка цены по двум ближайшим объявлениям'), price_test())
    # simulator full
    h += ('<section class="sec" id="model"><div class="c">%s%s%s%s</div></section>') % (
        t('03 · Cash flow model', '03 · Модель денежного потока', 'span', 'eb'),
        t('From Ubud’s sales to a partner payment, month by month.', 'От продаж салона к выплате партнёру — по месяцам.', 'h2'),
        t('One model, preloaded with a complete scenario. Every parameter is an editable assumption. Test it, then test it against the accounts.',
          'Одна модель с полностью заполненным сценарием. Каждый параметр — редактируемое допущение. Проверьте модель, а затем сверьте с отчётностью.', 'p', 'lead'),
        simulator('full', 'sim-inv'))
    # documents under NDA
    docs = [('Sales by month (24 months)', 'Продажи по месяцам (24 месяца)'), ('Cash and bank statements', 'Остатки и банковские выписки'),
            ('Payroll', 'Фонд оплаты труда'), ('Lease: term, rent, renewal', 'Аренда: срок, ставка, продление'),
            ('Debt and other liabilities', 'Долг и прочие обязательства'), ('Reserves and payout history', 'Резервы и история выплат'),
            ('Tax filings', 'Налоговая отчётность'), ('Company structure: PT PMA deed, AHU, NIB, shareholder list', 'Структура компании: устав PT PMA, AHU, NIB, список акционеров'),
            ('Licences', 'Лицензии'), ('Draft partner rights: reporting, votes, distributions, exit', 'Проект прав партнёра: отчётность, голосование, выплаты, выход')]
    h += ('<section class="sec dark" id="pack"><div class="c g2" style="align-items:start"><div>%s%s%s<div class="g2" style="gap:6px 22px;margin-top:16px"><ul class="ticks">%s</ul><ul class="ticks">%s</ul></div>%s</div>%s</div></section>') % (
        t('04 · Documents under NDA', '04 · Документы по NDA', 'span', 'eb'),
        t('Request the financial pack.', 'Запросите финансовый пакет.', 'h2'),
        t('The official offer states that financial statements, monthly sales, profit and tax documents are available for private review under an NDA. These are the items to ask for.',
          'В официальном предложении указано, что финансовая отчётность, ежемесячные продажи, прибыль и налоговые документы доступны для закрытого просмотра по NDA. Вот что стоит запросить.', 'p'),
        ''.join(t(a, b, 'li') for a, b in docs[:5]), ''.join(t(a, b, 'li') for a, b in docs[5:]),
        t('We have not reviewed these documents ourselves and make no statement about profitability. The conversation with the founders comes after.',
          'Мы сами эти документы не проверяли и не делаем заявлений о прибыльности. Разговор с основателями — следующий шаг.', 'p', 'note'),
        form(pid, 'Request the financial pack', 'Запрос финансового пакета', 'We send the NDA first, then the documents.', 'Сначала мы отправим NDA, затем документы.',
             'Prepare my request', 'Подготовить запрос'))
    h += foot('Request the financial pack', 'Запросить пакет', 'pack')
    write(pid, h)


# ================================================================ 3 · OPERATING (SILENT) PARTNER

def operating():
    pid = 'ubud-operating-partner'
    h = head(pid, 'A spa partnership with operations run by THE FACES · Ubud', 'Партнёрство в спа, управление — THE FACES · Убуд',
             'Which responsibilities stay with the team and which rights belong in the partnership agreement.')
    h += top('Investor role', 'Роль партнёра', 'contact')
    h += ('<section class="hero"><div class="bg" style="background-image:url(%s/img/spa-room.jpg)"></div><div class="shade" style="background:rgba(10,20,15,.82)"></div><div class="c in">%s%s%s'
          '<div class="flow" style="margin-top:38px"><div class="node"><b>%s</b>%s</div><div class="arr">→</div><div class="node"><b>%s</b>%s</div><div class="arr">→</div><div class="node"><b>%s</b>%s</div></div>'
          '<div class="acts">%s%s</div></div></section>') % (
        A, t('THE FACES Ubud · silent partner', 'THE FACES Ubud · пассивный партнёр', 'span', 'eb'),
        t('A proposed spa partnership with day-to-day operations run by THE FACES.', 'Партнёрство в спа, где ежедневное управление ведёт THE FACES.', 'h1'),
        t('See which responsibilities stay with the team and which decisions, reporting rights and distribution terms belong in the partnership agreement.',
          'Посмотрите, какие обязанности остаются за командой, а какие решения, права на отчётность и условия выплат должны быть прописаны в партнёрском соглашении.', 'p', 'lead'),
        t('Team', 'Команда'), t('runs the spa every day', 'управляет спа каждый день', 'p', 'small'),
        t('Monthly report', 'Ежемесячный отчёт'), t('sales, costs, profit', 'продажи, расходы, прибыль', 'p', 'small'),
        t('Partner', 'Партнёр'), t('reviews, votes, receives', 'изучает, голосует, получает', 'p', 'small'),
        '<a class="btn l" href="#contact" data-cta="hero">%s</a>' % t('Discuss the investor role', 'Обсудить роль партнёра'),
        '<a class="btn ow" href="#gov" data-cta="hero_gov">%s</a>' % t('See the governance questions', 'Вопросы управления'))
    # team & daily ops
    ops = [('Treatments, guests and service standards', 'Процедуры, гости и стандарты сервиса'), ('Hiring, training and scheduling', 'Найм, обучение и графики'),
           ('Purchasing and stock', 'Закупки и склад'), ('Marketing and bookings', 'Маркетинг и бронирования'), ('Bookkeeping and monthly reporting', 'Бухгалтерия и ежемесячная отчётность')]
    h += ('<section class="sec"><div class="c g2"><div>%s%s%s<ul class="ticks">%s</ul></div><img class="photo" src="%s/img/spa-interior.jpg" alt="THE FACES Ubud" loading="lazy"></div></section>') % (
        t('01 · Team and daily operations', '01 · Команда и ежедневная работа', 'span', 'eb'),
        t('The team runs the spa. That is the core of the proposal.', 'Спа управляет команда. Это суть предложения.', 'h2'),
        t('The founders keep the brand and the management. The team in Ubud handles the daily work:', 'Бренд и управление остаются у основателей. Команда в Убуде ведёт ежедневную работу:', 'p'),
        ''.join(t(a, b, 'li') for a, b in ops), A)
    # governance matrix
    gov = [('Daily operations', 'Ежедневная работа', 'pub', 'Run by THE FACES', 'Ведёт THE FACES'),
           ('Annual budget and large spending', 'Годовой бюджет и крупные расходы', 'agr', 'Who approves, above which amount', 'Кто утверждает и с какой суммы'),
           ('Hiring of key managers', 'Найм ключевых менеджеров', 'agr', 'Information or approval right', 'Право на информацию или на согласие'),
           ('Debt and guarantees', 'Долг и гарантии', 'agr', 'Partner consent required?', 'Нужно ли согласие партнёра'),
           ('Reinvestment and reserves', 'Реинвестиции и резервы', 'agr', 'Policy and minimum reserve', 'Политика и минимальный резерв'),
           ('Management fee to THE FACES', 'Вознаграждение THE FACES за управление', 'agr', 'Whether there is one, and how it is calculated', 'Есть ли оно и как считается'),
           ('Additional capital', 'Дополнительный капитал', 'agr', 'Who contributes, dilution if a partner does not', 'Кто вносит и разводнение, если партнёр не вносит'),
           ('Monthly financial report', 'Ежемесячный финансовый отчёт', 'pub', 'Published; contents and audit right to agree', 'Опубликовано; содержание и право на аудит — согласовать'),
           ('Profit share and distributions', 'Доля прибыли и выплаты', 'pub', 'Up to 50% monthly, subject to performance and agreement', 'До 50% ежемесячно, по результатам и соглашению'),
           ('Exit and transfer of the stake', 'Выход и передача доли', 'agr', 'First refusal, buy-back, tag-along', 'Преимущественное право, выкуп, tag-along')]
    rows = ''.join('<tr><td data-h="">%s</td><td data-h="">%s</td><td class="wide" data-h="">%s</td></tr>' % (
        t(a, b), '<span class="badge %s">%s</span>' % (s, t('Published', 'Опубликовано') if s == 'pub' else t('To agree', 'Согласовать')), t(c, d)) for a, b, s, c, d in gov)
    h += ('<section class="sec alt" id="gov"><div class="c">%s%s%s<div class="tw"><table class="stack"><thead><tr><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div>%s</div></section>') % (
        t('02 · Who decides what', '02 · Кто что решает', 'span', 'eb'),
        t('Before a minority stake: who approves spending, and how you see the numbers.', 'До покупки миноритарной доли: кто утверждает расходы и как вы видите цифры.', 'h2'),
        t('Some points are published. Most governance rights are not yet: they must be written into the partnership agreement. Use this list in the conversation.',
          'Часть условий опубликована. Большинство прав управления — пока нет: их нужно прописать в партнёрском соглашении. Используйте этот список в разговоре.', 'p', 'lead'),
        t('Topic', 'Вопрос'), t('Status', 'Статус'), t('To confirm in the agreement', 'Что подтвердить в соглашении'), rows,
        t('Nothing on this list marked “To agree” is a contractual right until it is signed.', 'Ничто с пометкой «Согласовать» не является договорным правом до подписания.', 'p', 'tiny'))
    # reporting
    rep = [('Sales by service and by month', 'Продажи по услугам и месяцам'), ('Costs: payroll, rent, products, marketing', 'Расходы: зарплаты, аренда, материалы, маркетинг'),
           ('Profit before and after reserves', 'Прибыль до и после резервов'), ('Amount distributed and to whom', 'Выплаченная сумма и кому'), ('Cash at month end', 'Остаток денег на конец месяца')]
    h += ('<section class="sec"><div class="c g2"><div>%s%s%s</div><div class="card"><h3>%s</h3><ul class="ticks">%s</ul>%s</div></div></section>') % (
        t('03 · Reporting', '03 · Отчётность', 'span', 'eb'),
        t('A monthly report you can actually read.', 'Ежемесячный отчёт, который действительно можно читать.', 'h2'),
        t('The official offer describes a monthly financial report. Ask to see a past month’s report, redacted if needed, before you sign.',
          'Официальное предложение описывает ежемесячный финансовый отчёт. До подписания попросите показать отчёт за прошлый месяц, при необходимости со скрытыми данными.', 'p', 'lead'),
        t('What a useful report contains', 'Что должно быть в полезном отчёте'), ''.join(t(a, b, 'li') for a, b in rep),
        t('Suggested contents to request; the final format is set in the agreement.', 'Рекомендуемое содержание для запроса; итоговый формат — в соглашении.', 'p', 'tiny'))
    # payouts & reserves
    h += ('<section class="sec alt" id="model"><div class="c">%s%s%s%s</div></section>') % (
        t('04 · Payouts and reserves', '04 · Выплаты и резервы', 'span', 'eb'),
        t('A profitable month and a cash distribution are not the same.', 'Прибыльный месяц и денежная выплата — не одно и то же.', 'h2'),
        t('Part of the profit can be kept as reserves for repairs, slower seasons or debt. Change “share of profit distributed” and see what reaches the partner.',
          'Часть прибыли может оставаться в резерве на ремонт, слабые сезоны или долг. Измените «долю прибыли к выплате» и посмотрите, что доходит до партнёра.', 'p', 'lead'),
        simulator('short', 'sim-op'))
    h += ('<section class="sec dark" id="contact"><div class="c g2"><div>%s%s%s<div class="acts">%s</div></div>%s</div></section>') % (
        t('05 · Private call', '05 · Личный звонок', 'span', 'eb'),
        t('Discuss the investor role with the founders.', 'Обсудите роль партнёра с основателями.', 'h2'),
        t('30 minutes with Anna and Evgenii Dubinin: how the spa is run, what would be in the agreement and what is still open.',
          '30 минут с Анной и Евгением Дубиниными: как управляется спа, что войдёт в соглашение и что ещё открыто.', 'p'),
        call_btn('btn ow'),
        form(pid, 'Discuss the investor role', 'Обсудить роль партнёра', 'Tell us which governance points matter most to you.', 'Напишите, какие вопросы управления для вас важнее всего.',
             'Prepare my request', 'Подготовить запрос'))
    h += foot('Discuss the investor role', 'Обсудить роль партнёра', 'contact')
    write(pid, h)


# ================================================================ 4 · FAMILY

def family():
    pid = 'ubud-family'
    h = head(pid, 'An Ubud business you can evaluate together · THE FACES', 'Бизнес в Убуде, который можно оценить вместе · THE FACES',
             'What the stake includes, how decisions and payouts could work, and what to clarify before your family commits capital.')
    h += top('Family briefing', 'Семейная встреча', 'contact')
    sheet = ('<div class="sheet" id="sheet"><span class="eb">%s</span><h3>THE FACES Ubud</h3><dl>'
             '<dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>USD 300,000</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd>'
             '<dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd></dl>'
             '<div class="acts noprint"><button class="btn" data-print>%s</button><button class="btn o" data-share>%s</button></div>%s</div>') % (
        t('One-page fact sheet', 'Справка на одну страницу'),
        t('What', 'Что'), t('Operating beauty and wellness spa, Kedewatan, Ubud · ≈169 m², two floors', 'Работающий бьюти- и wellness-спа, Кедеватан, Убуд · ≈169 м², два этажа'),
        t('Entry price', 'Цена входа'), t('Stake', 'Доля'), t('Up to 49% of the shares · up to 50% of profit (final terms)', 'До 49% акций · до 50% прибыли (итоговые условия)'),
        t('Operated by', 'Управляет'), t('THE FACES; brand and management stay with the founders', 'THE FACES; бренд и управление остаются у основателей'),
        t('You receive', 'Вы получаете'), t('Monthly report; monthly share of profit, subject to performance and the agreement', 'Ежемесячный отчёт; ежемесячная доля прибыли — по результатам и соглашению'),
        t('Track record', 'Опыт'), t('~3 years in Ubud; founders in Bali since 2013', '~3 года в Убуде; основатели на Бали с 2013 г.'),
        t('Before deciding', 'До решения'), t('Visit, NDA, accounts, lease, company documents, your lawyer', 'Визит, NDA, отчётность, аренда, документы компании, ваш юрист'),
        t('Print or save as PDF', 'Печать или PDF'), t('Share with family', 'Поделиться с семьёй'), SRC_OFFICIAL)
    h += ('<section class="hero light"><div class="c in g2" style="align-items:center"><div>%s%s%s<div class="acts">%s%s</div></div>%s</div></section>') % (
        t('THE FACES Ubud · for couples and families', 'THE FACES Ubud · для пар и семей', 'span', 'eb'),
        t('An Ubud business investment you can evaluate together.', 'Бизнес в Убуде, который можно оценить вместе.', 'h1'),
        t('Review what the stake includes, how decisions and payouts could work, and what to clarify before your family commits capital.',
          'Посмотрите, что входит в долю, как могли бы работать решения и выплаты и что прояснить, прежде чем ваша семья вложит капитал.', 'p', 'lead'),
        '<a class="btn" href="#contact" data-cta="hero">%s</a>' % t('Arrange a private family briefing', 'Назначить семейную встречу'),
        '<a class="btn o" href="#compare" data-cta="hero_compare">%s</a>' % t('Compare what your capital buys', 'Сравнить варианты'), sheet)
    # rights & obligations
    h += ('<section class="sec alt"><div class="c">%s%s<div class="g2" style="align-items:start;margin-top:22px">'
          '<div class="card"><h3>%s</h3><ul class="ticks">%s</ul></div><div class="card"><h3>%s</h3><ul class="ticks">%s</ul></div></div>%s</div></section>') % (
        t('01 · Rights and obligations', '01 · Права и обязанности', 'span', 'eb'),
        t('What a minority stake gives, and what it asks.', 'Что даёт миноритарная доля и чего она требует.', 'h2'),
        t('What the stake gives (as published)', 'Что даёт доля (по опубликованным данным)'),
        ''.join(t(a, b, 'li') for a, b in [('Up to 49% of the shares', 'До 49% акций'), ('Up to 50% of profit, monthly, per the final terms', 'До 50% прибыли ежемесячно, по итоговым условиям'),
                                            ('A monthly financial report', 'Ежемесячный финансовый отчёт'), ('A business you can visit at any time', 'Бизнес, который можно посетить в любое время')]),
        t('What to clarify (to agree)', 'Что прояснить (согласовать)'),
        ''.join(t(a, b, 'li') for a, b in [('Who in the family holds the stake, and through which structure', 'Кто в семье владеет долей и через какую структуру'),
                                            ('Votes on budget, debt and reinvestment', 'Голос по бюджету, долгу и реинвестициям'),
                                            ('Additional capital: who contributes if the business needs it', 'Дополнительный капитал: кто вносит, если он понадобится'),
                                            ('Exit: how and to whom the stake can be sold', 'Выход: как и кому можно продать долю')]),
        t('A minority stake in a private company is not easy to sell. No exit or protection of capital is promised.',
          'Миноритарную долю в частной компании продать непросто. Выход и сохранность капитала не гарантируются.', 'p', 'note'))
    # three-column comparison
    h += ('<section class="sec" id="compare"><div class="c">%s<h2>Bali market comparison</h2>%s<div class="g3" style="margin-top:22px">%s</div>'
          '<details class="more"><summary>%s</summary><div style="margin-top:16px">%s</div></details></div></section>') % (
        t('02 · Three ways to place capital in Bali', '02 · Три способа вложить капитал на Бали', 'span', 'eb'),
        t('Similar money, different rights. Compare the cost, the cash-flow evidence and the questions to ask.',
          'Похожие суммы, разные права. Сравните стоимость, подтверждение денежного потока и вопросы, которые стоит задать.', 'p', 'lead'),
        ''.join('<div class="card"%s><span class="eb">%s</span><h3>%s</h3><div class="stat" style="border:0;padding:0"><b>%s</b></div><p class="small">%s</p><p class="small"><b>%s</b> %s</p></div>' % x for x in [
            (' style="border-color:var(--gold)"', t('Stake', 'Доля'), 'THE FACES Ubud', 'USD 300,000',
             t('Up to 49% of an operating spa; operated by THE FACES; monthly report.', 'До 49% работающего спа; управляет THE FACES; ежемесячный отчёт.'),
             t('Cash-flow evidence:', 'Подтверждение денежного потока:'), t('accounts under NDA.', 'отчётность по NDA.')),
            ('', t('Full business', 'Бизнес целиком'), t('Premium salon, Canggu', 'Премиальный салон, Чангу'), 'USD 318,750',
             t('100% of a salon founded in 2024; you run it or hire a manager.', '100% салона, основанного в 2024 г.; управляете сами или нанимаете менеджера.'),
             t('Cash-flow evidence:', 'Подтверждение денежного потока:'), t('seller declares ≈ USD 87,500 a year (listing, 9 Dec 2026).', 'продавец заявляет ≈ 87 500 USD в год (объявление, 9.12.2026).')),
            ('', t('Leasehold villa', 'Вилла в аренду'), t('Singakerta, Ubud', 'Сингакерта, Убуд'), 'USD 281,250',
             t('Long-term lease right on a finished villa; rental depends on permits and management.', 'Долгосрочное право аренды готовой виллы; сдача зависит от разрешений и управления.'),
             t('Cash-flow evidence:', 'Подтверждение денежного потока:'), t('no public figure.', 'публичных данных нет.'))]),
        t('See all six market references', 'Все шесть рыночных ориентиров'), comparison())
    # annual example, reserves, exit
    h += ('<section class="sec alt" id="model"><div class="c">%s%s%s%s<div class="g2" style="margin-top:30px;align-items:start">'
          '<div class="card"><h3>%s</h3><p class="small">%s</p></div><div class="card"><h3>%s</h3><p class="small">%s</p></div></div></div></section>') % (
        t('03 · A year, reserves and exit', '03 · Год, резервы и выход', 'span', 'eb'),
        t('An annual example to discuss at the kitchen table.', 'Годовой пример, чтобы обсудить его всей семьёй.', 'h2'),
        t('Three example months, multiplied by twelve. Edit the figures together; they are assumptions, not results.',
          'Три примерных месяца, умноженные на двенадцать. Меняйте цифры вместе; это допущения, а не результаты.', 'p', 'lead'),
        simulator('short', 'sim-fam'),
        t('If the family needs liquidity', 'Если семье понадобятся деньги'),
        t('Payouts can vary or stop. Selling a minority stake depends on a buyer and on the exit rights in the agreement (first refusal, buy-back, tag-along), which are still to be negotiated.',
          'Выплаты могут меняться или прекращаться. Продажа миноритарной доли зависит от покупателя и от прав на выход в соглашении (преимущественное право, выкуп, tag-along), которые ещё предстоит согласовать.'),
        t('If the business needs more capital', 'Если бизнесу понадобится капитал'),
        t('Repairs, a slow season or debt may require reserves or new money. Ask who contributes, and what happens to your percentage if you do not.',
          'Ремонт, слабый сезон или долг могут потребовать резервов или новых вложений. Спросите, кто вносит деньги и что происходит с вашим процентом, если вы не вносите.'))
    # questions + contact
    qs = [('Who in our family will hold the stake?', 'Кто в нашей семье будет владельцем доли?'), ('What do we see every month?', 'Что мы будем видеть каждый месяц?'),
          ('What do we vote on?', 'По каким вопросам мы голосуем?'), ('How much is kept as reserves?', 'Сколько остаётся в резерве?'),
          ('What if we need the money back?', 'Что, если нам понадобятся деньги?'), ('What if the spa needs more capital?', 'Что, если спа понадобится капитал?')]
    h += ('<section class="sec dark" id="contact"><div class="c g2" style="align-items:start"><div>%s%s%s<ul class="ticks" style="margin-top:18px">%s</ul><div class="acts">%s</div></div>%s</div></section>') % (
        t('04 · Private family briefing', '04 · Семейная встреча', 'span', 'eb'),
        t('Put the questions on the table, together.', 'Задайте эти вопросы вместе.', 'h2'),
        t('A private briefing with the founders, by video or at the spa in Ubud. Bring the questions below.',
          'Личная встреча с основателями — по видео или в спа в Убуде. Возьмите с собой эти вопросы.', 'p'),
        ''.join(t(a, b, 'li') for a, b in qs), call_btn('btn ow'),
        form(pid, 'Arrange a private family briefing', 'Назначить семейную встречу', 'Tell us who will join and when suits you.', 'Напишите, кто будет участвовать и когда вам удобно.',
             'Prepare my request', 'Подготовить запрос'))
    h += foot('Arrange a family briefing', 'Назначить встречу', 'contact')
    write(pid, h)


def index():
    links = [('ubud-lifestyle', 'Bali life and time freedom', 'Жизнь на Бали и свобода времени'),
             ('ubud-investor', 'Experienced investor', 'Опытный инвестор'),
             ('ubud-operating-partner', 'Silent partner', 'Пассивный партнёр'),
             ('ubud-family', 'Couples and families', 'Пары и семьи')]
    h = head('index', 'THE FACES Ubud · landing drafts', 'THE FACES Ubud · черновики страниц', 'Draft index')
    h += top('Contact', 'Связаться', 'x')
    h += '<section class="sec"><div class="c"><span class="eb">Drafts</span><h2>THE FACES Ubud · 4 landings</h2><div class="g4">%s</div></div></section>' % ''.join(
        '<a class="card" style="text-decoration:none" href="%s/"><span class="eb">/%s/</span><h3>%s</h3></a>' % (s, s, t(en, ru)) for s, en, ru in links)
    h += foot('Contact', 'Связаться', 'x')
    open(os.path.join(D, 'index.html'), 'w', encoding='utf-8').write(h.replace('href="../assets', 'href="assets').replace('src="../assets', 'src="assets').replace('url(../assets', 'url(assets'))


if __name__ == '__main__':
    lifestyle()
    investor()
    operating()
    family()
    index()
    print('ok')
