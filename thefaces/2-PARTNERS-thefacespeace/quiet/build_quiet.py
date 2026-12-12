# -*- coding: utf-8 -*-
"""THE FACES · Quiet Luxury redesign. Five pages in English, each aimed at one kind of partner.

  python3 build_quiet.py
    -> out/pages/<slug>.en.html   fragments for the WordPress plugin (%%Q%% = assets/quiet, %%LANGSEL%% = language menu)
    -> out/pages/pages.json       titles and descriptions
    -> out/preview/<slug>/index.html   static previews

Only real THE FACES photos. No invented figures, returns or testimonials. No profit or revenue figures.
"""
import json
import os
import re
import shutil

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, 'out')

WA = 'https://wa.me/6282147087927'
TG = 'https://t.me/thefaces2025'
MAIL = 'info@thefacespeace.com'
YT_EN = 'M43ffm_eK9o'
YT_RU = 'uaOdDmGgYvE'
LEGAL = ('Information on this page is indicative only. It is not a public offer, an offer of securities or financial advice. '
         'Final terms are set only in a signed agreement after due diligence and only where the applicable law allows. '
         'Profit varies from month to month, is not guaranteed, and capital can be lost.')
FONTS_URL = 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Manrope:wght@300;400;500;600&display=swap&subset=cyrillic'
ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII']

I = '%%Q%%/img'


def img(n, alt, lazy=True):
    return '<img src="%s/%s.webp" alt="%s"%s>' % (I, n, alt, ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"')


def H2(a, b=''):
    return '<h2>%s%s</h2>' % (a, (' <em>%s</em>' % b) if b else '')


def sh(title, lead='', em=''):
    return '<div class="sh rv"><span class="num">@N@</span><div>%s%s</div></div>' % (H2(title, em), ('<p class="lead">%s</p>' % lead) if lead else '')


# ---------------------------------------------------------------- shared sections
def s_opportunity(c):
    rows = [('Ownership', 'Up to 49% of the shares', 'In the company that operates THE FACES Ubud.'),
            ('Acquisition price', 'USD 250,000', 'Asking price. Final terms in the signed agreement.'),
            ('Profit participation', 'Up to 50%, monthly', 'Paid when there is profit, after reserves, with a report.'),
            ('Operation', 'Run by THE FACES', 'Team, guests, marketing and accounts, every day.'),
            ('Structure', 'Indonesian company, PT PMA', 'Shareholding verified by your lawyer before signing.')] + c.get('extra_rows', [])
    r = ''.join('<div class="row"><dt>%s</dt><dd>%s</dd><p class="n">%s</p></div>' % x for x in rows)
    return '<section class="sec%s" id="opportunity"><div class="w">%s<dl class="ledger rv">%s</dl>%s</div></section>' % (
        c['alt'], sh(*c.get('opp_h', ('The opportunity,', 'One stake in an operating business. Its brand, its team and its management stay with the founders.', 'in plain terms.'))), r, c.get('opp_after', ''))


def s_band(c):
    return '<figure class="band rv">%s<figcaption>Kedewatan, Ubud</figcaption></figure>' % img('palms', 'Palm-lined road in Kedewatan, Ubud')


def s_business(c):
    return '''<section class="sec%s" id="business"><div class="w">
  <div class="split">
    <figure class="pic tall rv">%s<figcaption>The tea ritual room, THE FACES Ubud</figcaption></figure>
    <div class="rv">
      <span class="num">@N@</span>
      <h2 class="h2b">A house that is <em>already open.</em></h2>
      <p class="lead">THE FACES Ubud has welcomed guests for about three years in Kedewatan, a quiet residential stretch of Ubud between rice fields and villas. It is not a plan on paper: it is a working spa, with its guests, its rituals and its team.</p>
      <p>Two floors, about 169 m², designed around the Five Elements rituals of the house: a lounge, a tea ritual room, treatment rooms, a head spa and a cosmetology room. Open every day from 10:00 to 22:00.</p>
      <div class="facts"><div><b>≈169 m²</b><span>Two floors</span></div><div><b>~3 yrs</b><span>Operating in Ubud</span></div><div><b>10–22</b><span>Open daily</span></div><div><b>2013</b><span>Founders in Bali</span></div></div>
    </div>
  </div>
  <div class="plans rv">
    <div><span class="ey">The floor plans</span><p class="small" style="margin:18px 0 22px">From the 2023 interior design project. Labels in Russian. Tap to enlarge.</p>
      <div class="tabs" role="tablist"><button role="tab" aria-selected="true" aria-controls="pl-g" data-f="ground">Ground floor <span>79 m²</span></button><button role="tab" aria-selected="false" aria-controls="pl-u" data-f="upper">Upper floor <span>90 m²</span></button></div></div>
    <div><div class="plan" id="pl-g" role="tabpanel">%s</div><div class="plan" id="pl-u" role="tabpanel" hidden>%s</div></div>
  </div>
</div></section>''' % (c['alt'], img('tea-room', 'Tea ritual room at THE FACES Ubud'), img('plan-ground', 'Ground floor plan, THE FACES Ubud'), img('plan-upper', 'Upper floor plan, THE FACES Ubud'))


def s_story(c):
    return '''<section class="sec%s" id="story"><div class="w">
  <div class="split rev">
    <figure class="pic rv">%s</figure>
    <div class="rv">
      <span class="num">@N@</span>
      <p class="quote" style="margin-top:18px">A Bali house of rituals, built by its founders over more than a decade, <em>one guest at a time.</em></p>
      <p class="lead" style="margin-top:26px">THE FACES began in Bali in 2013. Today the brand has two houses, in Ubud and in Sanur, and a signature of its own: the Five Elements rituals, natural materials and a team trained in-house.</p>
    </div>
  </div>
  <div class="years rv"><div><b>2013</b><p>The founders open their first salon in Bali.</p></div><div><b>Ubud</b><p>THE FACES Ubud opens in Kedewatan, about three years ago.</p></div><div><b>Sanur</b><p>A second house; the brand and management stay with the founders.</p></div></div>
</div></section>''' % (c['alt'], img('lounge-sofa', 'The lounge at THE FACES Ubud'))


GAL = [('tea-room-wide', 'l', 'The tea ritual room'), ('spa-front', 'p', 'The house on Jalan Raya Lungsiakan, Kedewatan'),
       ('lounge-wide', 'p', 'The lounge'), ('chandelier', 'p', 'Hand-made lighting'), ('reception', 'p', 'Reception, open every day'),
       ('ritual-table', 'p', 'Five Elements ritual table'), ('spa-room', 'p', 'Treatment floor'), ('spa-interior', 'p', 'The staircase'),
       ('tea-jars', 'p', 'Five Elements teas'), ('welcome-gift', 'p', 'The welcome'), ('spa-detail', 'p', 'Details in natural materials')]


def s_space(c):
    g = ''.join('<figure class="%s">%s<figcaption>%s</figcaption></figure>' % (o, img(n, t), t) for n, o, t in GAL)
    return '''<section class="sec%s" id="space" style="padding-bottom:clamp(70px,9vw,120px)">
  <div class="w">%s</div>
  <div class="gal rv" tabindex="0" aria-label="Gallery">%s</div>
  <div class="w"><div class="galnav"><button type="button" data-d="-1" aria-label="Previous">←</button><button type="button" data-d="1" aria-label="Next">→</button><div class="bar"><i></i></div></div></div>
</section>''' % (c['alt'], sh(*c.get('space_h', ('The space,', 'Real photographs of THE FACES Ubud. No renders.', 'as it is today.'))), g)


DOCS = ['Sales by month, the last 24 months', 'Profit and loss statements', 'Bank statements', 'Payroll and team structure',
        'Lease: term, rent and renewal', 'Tax filings', 'Company documents: PT PMA deed, AHU, NIB, shareholders', 'Licences and permits']


def s_financials(c):
    d = ''.join('<li><span>%02d</span>%s</li>' % (i + 1, x) for i, x in enumerate(DOCS))
    return '''<section class="sec%s" id="financials"><div class="w">
  %s
  <ul class="docs rv">%s</ul>
  %s
  <p class="caution rv">No return is promised. Profit varies with the seasons, a month can end without a distribution, and capital can be lost. The accounts are what confirm, or not, the price.</p>
  <div class="acts rv" style="margin-top:40px"><a class="btn ghost" href="#enquiry" data-cta="financials" data-reason="info">Request financial information</a></div>
</div></section>''' % (c['alt'], sh('Documented,', 'We do not publish figures on a web page. After a private call and a non-disclosure agreement you receive the documents to review with your own advisers.', 'not promised.'), d, c.get('fin_extra', ''))


FACES = [('Guests, treatments and service standards', 'Daily'), ('Hiring, training and scheduling of the team', 'Daily'),
         ('Purchasing, stock and maintenance', 'Daily'), ('Marketing, bookings and the brand', 'Daily'), ('Bookkeeping and the monthly report', 'Monthly')]
PARTNER = [('A monthly financial report', 'Published'), ('Your share of the profit, when there is profit', 'Up to 50%'),
           ('A vote on budget, debt and new outlets', 'In the agreement'), ('Access to the books on request', 'In the agreement'),
           ('Exit terms: sale, first refusal, buy-back', 'In the agreement')]


def s_model(c):
    li = lambda xs: ''.join('<li>%s<i>%s</i></li>' % x for x in xs)
    return '<section class="sec%s" id="model"><div class="w">%s<div class="model rv"><div><h3>THE FACES</h3><ul>%s</ul></div><div><h3>The partner</h3><ul>%s</ul></div></div></div></section>' % (
        c['alt'], sh(*c.get('model_h', ('How it is run.', 'The partner owns; the house operates. What each side does, and what is written into the agreement.'))), li(FACES), li(PARTNER))


def s_founders(c):
    return '''<section class="sec%s fnd" id="founders"><div class="w">
  <div class="split">
    <div class="yt rv">
      <button type="button" class="yt-play" data-yt="@YT1@" aria-label="Play the founders' film">%s<span class="pl" aria-hidden="true"></span><span class="cap">The founders, in their own words</span></button>
      <div class="yt-tabs" role="tablist" aria-label="Language of the film"><button type="button" role="tab" aria-selected="true" data-yt-tab="@YT1@">@YTL1@</button><button type="button" role="tab" aria-selected="false" data-yt-tab="@YT2@">@YTL2@</button></div>
    </div>
    <div class="rv">
      <span class="num">@N@</span>
      <h2 class="h2b">Anna and Evgenii Dubinin.</h2>
      <p class="lead">More than twenty years creating and running beauty and wellness concepts. Anna leads the concept, the rituals, the brand and the guest experience; Evgenii leads build-out, the team and operations.</p>
      <p>You speak with them directly. There is no broker and no intermediary.</p>
    </div>
  </div>
</div></section>''' % (c['alt'], img('founders', 'Anna and Evgenii Dubinin'))


def s_inside(c):
    return '''<section class="sec%s" id="inside"><div class="w"><div class="split rev inside">
  <figure class="vid rv"><video data-loop muted loop playsinline preload="none" poster="%%%%Q%%%%/img/house-poster.webp" aria-label="A short film of THE FACES Ubud"><source src="%%%%Q%%%%/video/house.mp4" type="video/mp4"></video>
    <button type="button" class="vp" aria-label="Pause the film"><span></span></button></figure>
  <div class="rv">
    <span class="num">@N@</span>
    <h2 class="h2b">Step inside, <em>without the journey.</em></h2>
    <p class="lead">Twenty quiet seconds in THE FACES Ubud: the lounge, the tea ritual, the welcome at reception and the green of Kedewatan from above.</p>
    <p>Everything you see is real and filmed on site. You are welcome to visit in person before any decision.</p>
  </div>
</div></div></section>''' % c['alt']


def s_rituals(c):
    return '''<section class="sec%s" id="rituals"><div class="w">
  %s
  <figure class="film rv"><video playsinline preload="none" poster="%%%%Q%%%%/img/rituals-poster@RVP@.webp" data-film="rituals"><source src="%%%%Q%%%%/video/rituals-@RV@.mp4" type="video/mp4"></video><button type="button" class="fp" aria-label="Play the film"><span></span></button></figure>
  <div class="elements rv"><span>Earth</span><span>Water</span><span>Fire</span><span>Air</span><span>Love</span></div>
</div></section>''' % (c['alt'], sh('The Five Elements', 'What guests come for, and what makes the house hard to copy: a ritual system built on Earth, Water, Fire, Air and Love.', 'rituals.'))


def s_guests(c):
    return '''<section class="g2p" id="guests"><div class="bg">%s</div><div class="w rv">
  <span class="ey">From guest to business partner</span>
  <h2>You have experienced THE FACES. <em>Now discover the opportunity behind the brand.</em></h2>
  <p>Many of the people who ask about this stake first came as guests. If you know the house, you already know half of what matters.</p>
  <a class="btn light" href="#enquiry" data-cta="guest_partner" data-reason="meet">Arrange a private meeting</a>
</div></section>''' % img('road', '')


STEPS = [('A private call', '30 minutes with the founders. Your questions, the business, the terms.'),
         ('A visit', 'Come as a guest and see the spa working, or join a live video walk-through.'),
         ('NDA and documents', 'The financial pack is shared after a non-disclosure agreement.'),
         ('Due diligence', 'Accounts, lease, licences and company, reviewed with your own lawyer.'),
         ('Agreement', 'Partner agreement and entry as a shareholder before a notary.')]


def s_process(c):
    st = ''.join('<li><b>%s</b><h4>%s</h4><p>%s</p></li>' % (ROMAN[i], a, b) for i, (a, b) in enumerate(STEPS))
    return '<section class="sec%s" id="process"><div class="w">%s<ol class="steps rv">%s</ol></div></section>' % (
        c['alt'], sh('The acquisition,', 'Nothing is paid before the documents are reviewed and the agreement is signed before a notary.', 'step by step.'), st)


FAQ = [('What exactly is offered?', 'Up to 49% of the shares in the company that operates THE FACES Ubud, an operating wellness spa in Kedewatan, Ubud, for USD 250,000, with a share of the profit of up to 50% set in the final agreement.'),
       ('Can I see the real figures?', 'Yes. After a call and a non-disclosure agreement you receive the accounts, monthly sales, bank statements, lease and company documents, to review with your own advisers.'),
       ('Do I have to run the spa?', 'No. THE FACES runs the spa every day: team, guests, purchasing, marketing and bookkeeping. Your rights to information and votes are written into the partnership agreement.'),
       ('Can a foreigner own shares in a business in Bali?', 'Yes, through an Indonesian company with foreign shareholders (PT PMA). Your lawyer can verify the structure before you sign.'),
       ('Is a return guaranteed?', 'No. Profit varies with the seasons and from month to month, a month can end with no distribution, and capital can be lost. We prefer to show you the accounts rather than make promises.'),
       ('Can I visit before deciding?', 'Yes, and we recommend it. Book a treatment as a guest, meet the team, then decide with the documents in front of you.')]


def s_faq(c):
    q = c.get('faq_first', []) + FAQ
    return '<section class="sec%s" id="faq"><div class="w">%s<div class="faq rv">%s</div></div></section>' % (
        c['alt'], sh('Questions.'), ''.join('<details><summary>%s</summary><p>%s</p></details>' % x for x in q))


def s_enquiry(c):
    return '''<section class="sec enq" id="enquiry"><div class="w"><div class="grid">
  <aside class="rv">
    <span class="num">@N@</span>
    <h2 class="h2b">%s</h2>
    <p>%s</p>
    <div class="contact">
      <a href="%s" target="_blank" rel="noopener"><span>WhatsApp</span>+62 821 4708 7927</a>
      <a href="%s" target="_blank" rel="noopener"><span>Telegram</span>@thefaces2025</a>
      <a href="mailto:%s" data-cta="email"><span>E-mail</span>%s</a>
    </div>
  </aside>
  <div class="pf rv">
    <div class="prog" aria-hidden="true"><i></i><i></i><i></i></div>
    <div data-step="1"><p class="stepn">Step 1 of 3</p><h3>What brings you here?</h3><div class="opts">
      <button type="button" class="opt" data-reason-opt="stake">Purchase a business stake</button>
      <button type="button" class="opt" data-reason-opt="info">Request financial information</button>
      <button type="button" class="opt" data-reason-opt="meet">Arrange a private meeting</button>
      <button type="button" class="opt" data-reason-opt="spa">A spa treatment<small>Bookings are made on our spa website</small></button></div></div>
    <div data-step="spa" hidden><h3>Thank you.</h3><p>Treatments are booked on the website of the spa. This page is only about the business stake.</p>
      <div class="acts" style="margin-top:26px"><a class="btn" href="https://thefacesbali.com/" target="_blank" rel="noopener" data-cta="spa_booking">Book a treatment</a></div>
      <button type="button" class="back" data-to="1">← Back</button></div>
    <div data-step="2" hidden><p class="stepn">Step 2 of 3</p><h3>Your indicative acquisition budget.</h3><div class="opts">
      <button type="button" class="opt" data-budget-opt="b1">Up to $250,000</button>
      <button type="button" class="opt" data-budget-opt="b2">$250,000 – $300,000</button>
      <button type="button" class="opt" data-budget-opt="b3">$300,000 – $500,000</button>
      <button type="button" class="opt" data-budget-opt="b4">Above $500,000</button></div>
      <button type="button" class="back" data-to="1">← Back</button></div>
    <div data-step="3" hidden><p class="stepn">Step 3 of 3</p><h3>When do you expect to decide?</h3>
      <div class="chips"><button type="button" class="chip" data-time-opt="t1">Within 3 months</button><button type="button" class="chip" data-time-opt="t2">3–6 months</button><button type="button" class="chip" data-time-opt="t3">6–12 months</button><button type="button" class="chip" data-time-opt="t4">Exploring</button></div>
      <form novalidate>
        <label class="fld"><span>Full name</span><input name="name" autocomplete="name" required></label>
        <div class="two"><label class="fld"><span>E-mail</span><input name="email" type="email" autocomplete="email" required></label>
        <label class="fld"><span>Phone / WhatsApp</span><input name="phone" type="tel" autocomplete="tel" placeholder="+" required></label></div>
        <label class="fld"><span>Country of residence</span><input name="country" autocomplete="country-name" required></label>
        <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
        <p class="err" role="alert"></p>
        <button class="btn" type="submit">Send my private enquiry</button>
        <p class="consent">Your details are used only to reply to this enquiry. <a href="/privacy-policy/">Privacy policy</a>.</p>
      </form>
      <button type="button" class="back" data-to="2">← Back</button></div>
    <div data-step="done" class="done" hidden><h3>Thank you. <em>We will be in touch.</em></h3><p>The founders reply personally, usually within 24 hours. If you prefer, write to us on WhatsApp or Telegram.</p>
      <p class="small"><a class="mail" href="mailto:%s">%s</a></p></div>
  </div>
</div></div></section>''' % (c.get('enq_h', 'A private <em>enquiry.</em>'), c.get('enq_p', 'Three short steps. We reply personally, usually within 24 hours, with a time for a call with the founders.'), WA, TG, MAIL, MAIL, MAIL, MAIL)


# ---------------------------------------------------------------- audience-specific sections
def s_value(c):
    """investor: how the asking price is read. Pure arithmetic on the published price, no profit figures."""
    return '''<section class="sec%s" id="value"><div class="w">
  %s
  <div class="split rv" style="align-items:start">
    <div class="figs big"><div><b>$250,000</b><span>For up to 49%% of the shares</span></div><div><b>≈ $510,000</b><span>Implied value of the whole business</span></div></div>
    <div><p class="lead">USD 250,000 for 49%% implies a value of about USD 510,000 for 100%% of the operating business: its fit-out, its team, its brand licence and its guests.</p>
    <p>That value is the asking price, not a valuation. The accounts under NDA are what should support it: monthly sales, costs, the lease and the profit actually distributed. We prefer that you test it with your own advisers.</p></div>
  </div>
</div></section>''' % (c['alt'], sh('How to read', 'Simple arithmetic on the published price. Every figure behind it comes from the documents, not from this page.', 'the price.'))


def s_sheet(c):
    rows = [('What', 'Operating beauty and wellness spa, Kedewatan, Ubud · ≈169 m², two floors'), ('Price', 'USD 250,000'),
            ('Stake', 'Up to 49% of the shares · up to 50% of profit, final terms in the agreement'),
            ('Operated by', 'THE FACES; brand and management stay with the founders'),
            ('You receive', 'A monthly report; a monthly share of profit, subject to results and the agreement'),
            ('Track record', '~3 years in Ubud; founders in Bali since 2013'),
            ('Before deciding', 'Visit, NDA, accounts, lease, company documents, your own lawyer')]
    dl = ''.join('<div class="row"><dt>%s</dt><dd>%s</dd></div>' % r for r in rows)
    return '''<section class="sec%s" id="summary"><div class="w">
  %s
  <dl class="ledger sheet rv">%s</dl>
  <div class="acts rv" style="margin-top:36px"><button type="button" class="btn ghost" data-print>Print or save as PDF</button><a class="tl" href="#enquiry" data-cta="family_brief" data-reason="meet">Arrange a family briefing</a></div>
</div></section>''' % (c['alt'], sh('One page,', 'Everything essential on a single sheet, to print, save or send to the people who decide with you.', 'to share at home.'), dl)


def s_rights(c):
    rows = [('Monthly report', 'Sales, costs, payroll, profit and the amount distributed, every month.'),
            ('Information', 'Access to the books and bank statements on request.'),
            ('Votes', 'Annual budget, new debt, new outlets, sale of the business.'),
            ('Distributions', 'How profit is shared and what is kept as reserves for repairs and slower seasons.'),
            ('Exit', 'Sale of your stake, first refusal for the other shareholders, buy-back terms.')]
    dl = ''.join('<div class="row"><dt>%s</dt><dd>%s</dd></div>' % r for r in rows)
    return '''<section class="sec%s" id="rights"><div class="w">
  %s
  <dl class="ledger sheet rv">%s</dl>
  <p class="caution rv">These are the points to agree and to write into the partnership agreement; they are confirmed only by the signed document. Ask to see a past monthly report before you sign.</p>
</div></section>''' % (c['alt'], sh('Your rights,', 'The team runs the house. What you see, what you vote on and how you can leave are set in writing.', 'in writing.'), dl)


def s_notres(c):
    return '''<section class="sec%s" id="clear"><div class="w"><div class="split rv" style="align-items:center">
  <figure class="pic">%s</figure>
  <div><span class="num">@N@</span><h2 class="h2b">A share in a business, <em>not a residence.</em></h2>
  <p class="lead">You become a co-owner of the company that runs THE FACES Ubud: its rituals, its team and its guests. It is not a property purchase, it gives no right to live in the premises, and it does not give residency or a visa.</p>
  <p>What it does give is a place in Ubud you can return to as one of its owners, a monthly report, and a share of the profit when there is profit.</p></div>
</div></div></section>''' % (c['alt'], img('chandelier', 'Hand-made lighting at THE FACES Ubud'))


SECTIONS = dict(opportunity=s_opportunity, band=s_band, business=s_business, story=s_story, space=s_space, financials=s_financials,
                model=s_model, founders=s_founders, guests=s_guests, process=s_process, faq=s_faq, enquiry=s_enquiry,
                value=s_value, sheet=s_sheet, rights=s_rights, notres=s_notres, inside=s_inside, rituals=s_rituals)

# ---------------------------------------------------------------- the five pages
PAGES = {
    'ubud49': dict(
        title='THE FACES Ubud · A private business opportunity in Bali',
        desc='Up to 49% of an operating wellness spa in Ubud, Bali, for USD 250,000. Run by THE FACES. Financial information under NDA.',
        nav=[('opportunity', 'The opportunity'), ('business', 'The business'), ('founders', 'Founders'), ('process', 'Process')],
        ey='Private business opportunity · Ubud, Bali', h1='A distinguished business.<em>A new chapter.</em>',
        lead='Become a co-owner of THE FACES Ubud, an established wellness house in the green north of Ubud, run every day by the team of its founders.',
        cta=('stake', 'Request a private presentation'), cta2=('info', 'Request financial information'), photo=('hero-terraces', 'Rice terraces near Ubud, Bali', 'Ubud, Bali'),
        hv='split', order=['opportunity', 'inside', 'band', 'business', 'story', 'rituals', 'space', 'financials', 'model', 'founders', 'guests', 'process', 'faq', 'enquiry']),
    'ubud-investor': dict(
        title='Assess a 49% stake in an operating Ubud spa · THE FACES PARTNERS',
        desc='The asking price, the structure, the documents under NDA and the due diligence for a stake in THE FACES Ubud.',
        nav=[('opportunity', 'Terms'), ('value', 'The price'), ('financials', 'Documents'), ('process', 'Due diligence')],
        ey='For the financially minded partner · Ubud, Bali', h1='An operating business,<em>read through its accounts.</em>',
        lead='Assess a stake in THE FACES Ubud the way you would any acquisition: the price, the structure, the documents and your own due diligence.',
        cta=('info', 'Request financial information'), cta2=('stake', 'Request a private presentation'), photo=('reception', 'Reception at THE FACES Ubud', 'THE FACES Ubud'),
        opp_h=('The terms,', 'What is offered and how it is structured. Everything here is confirmed only in the signed agreement.', 'at a glance.'),
        faq_first=[('How is the USD 250,000 price justified?', 'By the accounts. After the NDA you receive monthly sales, costs, profit and distributions for the last 24 months, plus the lease and company documents, to test the price with your own advisers.')],
        hv='dark', order=['opportunity', 'inside', 'value', 'financials', 'model', 'process', 'business', 'rituals', 'space', 'founders', 'faq', 'enquiry']),
    'ubud-family': dict(
        title='An Ubud business you can evaluate together · THE FACES PARTNERS',
        desc='A share in an established Bali spa a family can visit, understand and follow month by month. Run every day by its founders.',
        nav=[('story', 'The house'), ('summary', 'One-page summary'), ('founders', 'Founders'), ('process', 'Process')],
        ey='For families · Ubud, Bali', h1='A decision worth<em>taking together.</em>',
        lead='A share in an established Bali business that a family can visit, understand and follow month by month, while its founders run it every day.',
        cta=('meet', 'Arrange a private family briefing'), cta2=('info', 'Request financial information'), photo=('lounge-wide', 'The lounge at THE FACES Ubud', 'THE FACES Ubud'),
        enq_h='A private <em>family briefing.</em>', enq_p='Tell us who will be part of the decision. We arrange a call or a visit with the founders for all of you, usually within a few days.',
        faq_first=[('Can my family join the call or the visit?', 'Yes. Many decisions like this are taken by couples or families. We arrange one call or one visit for everyone who decides with you.')],
        hv='rev', order=['story', 'inside', 'business', 'opportunity', 'sheet', 'rituals', 'model', 'founders', 'space', 'process', 'faq', 'enquiry']),
    'ubud-lifestyle': dict(
        title='Become part of a house of rituals in Ubud · THE FACES PARTNERS',
        desc='THE FACES Ubud opens up to 49% of its business to a private partner. A share in an operating spa in Bali, not a residence.',
        nav=[('space', 'The space'), ('story', 'The house'), ('clear', 'What it is'), ('process', 'Process')],
        ey='A house of rituals · Ubud, Bali', h1='Some places you visit.<em>Some you become part of.</em>',
        lead='THE FACES Ubud, a house of rituals in the green north of Ubud, opens up to 49% of its business to a private partner.',
        cta=('meet', 'Arrange a private visit'), cta2=('stake', 'Request a private presentation'), photo=('sunrise', 'Morning over the valleys of Ubud', 'Ubud at sunrise'),
        space_h=('Natural materials,', 'Lime-washed walls, hand-made lighting, rattan and teak. Real photographs of THE FACES Ubud.', 'quiet light.'),
        faq_first=[('Does a stake give me a residence or a visa?', 'No. It is a share in the company that runs the spa. It does not give a residence, the right to live in the premises, residency or a visa.')],
        hv='full', order=['inside', 'rituals', 'space', 'story', 'guests', 'notres', 'business', 'opportunity', 'founders', 'model', 'process', 'faq', 'enquiry']),
    'ubud-operating-partner': dict(
        title='A spa partnership with operations run by THE FACES · Ubud',
        desc='Which responsibilities stay with the THE FACES team and which rights belong to the partner in the agreement.',
        nav=[('model', 'Who does what'), ('rights', 'Your rights'), ('opportunity', 'Terms'), ('process', 'Process')],
        ey='For the hands-off partner · Ubud, Bali', h1='The team runs the house.<em>You hold the rights.</em>',
        lead='A partnership in which THE FACES keeps daily operations, and your information rights, votes and exit terms are written into the agreement.',
        cta=('stake', 'Discuss the partner role'), cta2=('info', 'Request financial information'), photo=('spa-front', 'THE FACES Ubud, Kedewatan', 'THE FACES Ubud'),
        model_h=('Who does what.', 'Day-to-day operations stay with an experienced team. The partner owns, follows and decides on the key matters.'),
        faq_first=[('Who manages the team day to day?', 'THE FACES: hiring, training, schedules, service standards and purchasing. The partner receives the monthly report and votes on the key matters set in the agreement.')],
        hv='center', order=['model', 'rights', 'inside', 'opportunity', 'business', 'rituals', 'founders', 'space', 'process', 'faq', 'enquiry']),
}
SLUG = {'ubud49': 'own-49-of-operating-spa-in-ubud-bali'}
EXTRA_FONT = {'ar': ['Noto+Naskh+Arabic:wght@400;500', 'Noto+Sans+Arabic:wght@400;500'], 'zh': ['Noto+Serif+SC:wght@400;500', 'Noto+Sans+SC:wght@400;500'],
              'ja': ['Noto+Serif+JP:wght@400;500', 'Noto+Sans+JP:wght@400;500'], 'th': ['Noto+Serif+Thai:wght@400;500', 'Noto+Sans+Thai:wght@400;500']}


def page(pid, langsel=True):
    c = PAGES[pid]
    body, k = [], 0
    for s in c['order']:
        c['alt'] = ' alt' if k % 2 else ''
        if s not in ('band', 'guests'):
            k += 1
        body.append(SECTIONS[s](c))
    html = '\n'.join(body)
    n = 0
    while '@N@' in html:
        html = html.replace('@N@', ROMAN[n] + '.', 1)
        n += 1
    nav = ''.join('<a href="#%s">%s</a>' % x for x in c['nav'])
    sel = '<select aria-label="Language">%%LANGSEL%%</select>' if langsel else ''
    ph = c['photo']
    return '''<div id="tq" class="v-%(hv)s" data-page="%(pid)s" data-lang="en">
<header class="hd"><div class="w">
  <a class="logo" href="#top" aria-label="THE FACES"><img src="%(I)s/logo-dark.png" alt="THE FACES" width="96" height="48"></a>
  <nav aria-label="Sections">%(nav)s</nav>
  <div class="r">%(sel)s<a class="btn" href="#enquiry" data-cta="header" data-reason="%(r1)s">Private enquiry</a></div>
</div></header>

<section class="hero h-%(hv)s" id="top">
  <div class="tx">
    <span class="ey">%(ey)s</span>
    <h1>%(h1)s</h1>
    <p class="lead">%(lead)s</p>
    <div class="figs"><div><b>49%%</b><span>Business ownership</span></div><div><b>$250,000</b><span>Acquisition price</span></div></div>
    <div class="acts"><a class="btn" href="#enquiry" data-cta="hero" data-reason="%(r1)s">%(c1)s</a><a class="tl" href="#enquiry" data-cta="hero_2" data-reason="%(r2)s">%(c2)s</a></div>
    <p class="chat">Or write to the founders directly: <a href="%(wa)s" target="_blank" rel="noopener">WhatsApp</a><a href="%(tg)s" target="_blank" rel="noopener">Telegram</a></p>
    <p class="note">Private enquiries only · Financial information under NDA · Visits by appointment</p>
  </div>
  <figure class="ph">%(hero)s<figcaption>%(cap)s</figcaption></figure>
</section>

%(body)s

<footer class="ft"><div class="w">
  <div class="top"><img src="%(I)s/logo-white.png" alt="THE FACES" width="96" height="48"><div class="links">%(nav)s<a href="/privacy-policy/">Privacy</a></div></div>
  <p class="fc"><a href="%(wa)s" target="_blank" rel="noopener">WhatsApp +62 821 4708 7927</a><a href="%(tg)s" target="_blank" rel="noopener">Telegram @thefaces2025</a><a href="mailto:info@thefacespeace.com">info@thefacespeace.com</a></p>
  <p class="legal">THE FACES PARTNERS · Bali, Indonesia. %(legal)s</p>
</div></footer>

<div class="mbar"><a href="%(wa)s" target="_blank" rel="noopener">WhatsApp</a><a href="%(tg)s" target="_blank" rel="noopener">Telegram</a><a href="#enquiry" data-cta="mbar" data-reason="%(r1)s">Private enquiry</a></div>
</div>''' % dict(pid=pid, hv=c['hv'], I=I, nav=nav, sel=sel, ey=c['ey'], h1=c['h1'], lead=c['lead'], r1=c['cta'][0], c1=c['cta'][1], r2=c['cta2'][0], c2=c['cta2'][1],
                 hero=img(ph[0], ph[1], lazy=False), cap=ph[2], body=html, legal=LEGAL, wa=WA, tg=TG)


LANGS = ['en', 'es', 'ru', 'uk', 'ar', 'zh', 'ja', 'th', 'fr', 'de']
YT_LABEL = {'en': 'English', 'ru': 'Русский'}
KEEP = re.compile(r'^([IVX]+\.?|THE FACES|WhatsApp|Telegram|E-mail|EN|←|→|×|@thefaces2025|\+62 [0-9 ]+|[\w.]+@[\w.]+|[0-9.,$≈ %–~²m]+|USD [0-9,]+|Смотреть.*)$')


def texts(frag):
    """Translatable pieces of a page: text between tags and alt / aria-label attributes."""
    out = [' '.join(m.group(1).split()) for m in re.finditer(r'>([^<>]+)<', frag)]
    out += [m.group(2) for m in re.finditer(r'(alt|aria-label)="([^"]+)"', frag)]
    return [t for t in out if t and re.search('[A-Za-z]', t) and '%%' not in t and '@' != t[:1] and not KEEP.match(t)]


def js_strings():
    js = open(os.path.join(D, 'quiet.js'), encoding='utf-8').read()
    return dict(re.findall(r"tx\('([a-z_]+)', '([^']*)'\)", js))


def translate(frag, tr):
    def rep_text(m):
        raw = m.group(1)
        key = ' '.join(raw.split())
        if key in tr and tr[key]:
            lead = raw[:len(raw) - len(raw.lstrip())]
            tail = raw[len(raw.rstrip()):]
            return '>' + lead + tr[key] + tail + '<'
        return m.group(0)
    frag = re.sub(r'>([^<>]+)<', rep_text, frag)
    return re.sub(r'(alt|aria-label)="([^"]+)"', lambda m: '%s="%s"' % (m.group(1), tr.get(m.group(2)) or m.group(2)), frag)


def localise(frag, lang, tr):
    first = YT_RU if lang == 'ru' else YT_EN
    second = YT_EN if first == YT_RU else YT_RU
    out = translate(frag, tr) if lang != 'en' else frag
    out = (out.replace('@YT1@', first).replace('@YT2@', second)
              .replace('@YTL1@', YT_LABEL['ru' if first == YT_RU else 'en']).replace('@YTL2@', YT_LABEL['en' if first == YT_RU else 'ru'])
              .replace('@RV@', 'ru' if lang == 'ru' else 'en').replace('@RVP@', '-ru' if lang == 'ru' else ''))
    out = out.replace('data-lang="en">', 'data-lang="%s" lang="%s"%s>' % (lang, lang, ' dir="rtl"' if lang == 'ar' else ''), 1)
    out = out.replace('<div id="tq" class="v-', '<div id="tq" class="l-%s v-' % lang, 1)
    if lang != 'en':
        js = {k: tr.get(v) or v for k, v in js_strings().items()}
        out = '<script>window.TQ_I18N=%s;</script>\n' % json.dumps(js, ensure_ascii=False) + out
    return out


if __name__ == '__main__':
    import sys
    frags = {pid: page(pid) for pid in PAGES}
    if 'strings' in sys.argv:   # English source strings for the translators
        seen = []
        for pid, c in PAGES.items():
            seen += [c['title'], c['desc']] + texts(frags[pid])
        seen += list(js_strings().values()) + ['English', 'Русский']
        seen = list(dict.fromkeys(seen))
        os.makedirs(os.path.join(D, 'i18n'), exist_ok=True)
        json.dump(seen, open(os.path.join(D, 'i18n', 'strings.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print(len(seen), 'strings')
        raise SystemExit
    pages_dir = os.path.join(OUT, 'pages')
    if os.path.isdir(pages_dir):
        shutil.rmtree(pages_dir)
    os.makedirs(pages_dir)
    pv = os.path.join(OUT, 'preview')
    os.makedirs(pv, exist_ok=True)
    for f in ('quiet.css', 'quiet.js'):
        shutil.copy(os.path.join(D, f), os.path.join(pv, f))
    for sub in ('img', 'video'):
        if os.path.isdir(os.path.join(pv, sub)):
            shutil.rmtree(os.path.join(pv, sub))
        if os.path.isdir(os.path.join(D, sub)):
            shutil.copytree(os.path.join(D, sub), os.path.join(pv, sub))
    shutil.copy(os.path.join(D, '..', 'whatsapp-fix', 'wa_gate.js'), os.path.join(pv, 'wa-gate.js'))
    meta = {pid: {} for pid in PAGES}
    for lang in LANGS:
        tr = {}
        p = os.path.join(D, 'i18n', '%s.json' % lang)
        if lang != 'en':
            if not os.path.exists(p):
                continue
            tr = json.load(open(p, encoding='utf-8'))
        missing = set()
        for pid, c in PAGES.items():
            frag = frags[pid]
            if lang != 'en':
                missing |= {t for t in texts(frag) + [c['title'], c['desc']] if not tr.get(t)}
            out = localise(frag, lang, tr)
            for bad in ('franchise', 'guarantee', 'invest ', 'ROI', '&&'):
                assert bad not in out.replace('not guaranteed', '').replace('guaranteed?', '').replace('Is a return guaranteed', ''), (pid, lang, bad)
            open(os.path.join(pages_dir, '%s.%s.html' % (pid, lang)), 'w', encoding='utf-8').write(out)
            meta[pid][lang] = {'title': tr.get(c['title']) or c['title'], 'desc': tr.get(c['desc']) or c['desc']}
            d = os.path.join(pv, pid, lang)
            os.makedirs(d, exist_ok=True)
            opts = ''.join('<option value="../%s/" data-l="%s"%s>%s</option>' % (l, l, ' selected' if l == lang else '', l.upper()) for l in LANGS)
            html = ('<!doctype html><html lang="%s"%s><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                    '<meta name="robots" content="noindex"><title>%s</title><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
                    '<link href="%s" rel="stylesheet">%s<link rel="stylesheet" href="../../quiet.css"><style>body{margin:0}</style></head><body>%s'
                    '<script src="../../quiet.js"></script><script src="../../wa-gate.js"></script></body></html>') % (
                lang, ' dir="rtl"' if lang == 'ar' else '', meta[pid][lang]['title'], FONTS_URL.replace('&', '&amp;'),
                ('<link href="https://fonts.googleapis.com/css2?family=%s&amp;display=swap" rel="stylesheet">' % '&amp;family='.join(EXTRA_FONT[lang])) if lang in EXTRA_FONT else '',
                out.replace('%%Q%%', '../..').replace('%%LANGSEL%%', opts))
            open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
        print(lang, 'missing %d' % len(missing) if missing else 'complete')
    json.dump(meta, open(os.path.join(pages_dir, 'pages.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('ok', ', '.join(PAGES))
