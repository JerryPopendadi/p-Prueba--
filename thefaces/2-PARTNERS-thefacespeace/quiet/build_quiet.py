# -*- coding: utf-8 -*-
"""THE FACES · Quiet Luxury redesign (phase 1: the main Google Ads page, English).

  python3 build_quiet.py      -> out/ubud49.en.html  (fragment for the plugin)  +  out/preview/ubud49/index.html

Only real THE FACES photos. No invented figures, returns or testimonials.
"""
import os
import shutil

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, 'out')

WA = 'https://wa.me/6282147087927'
TG = 'https://t.me/thefaces2025'
MAIL = 'info@thefacespeace.com'
YT_EN = 'https://www.youtube.com/watch?v=M43ffm_eK9o'
YT_RU = 'https://www.youtube.com/watch?v=uaOdDmGgYvE'
LEGAL = ('Information on this page is indicative only. It is not a public offer, an offer of securities or financial advice. '
         'Final terms are set only in a signed agreement after due diligence and only where the applicable law allows. '
         'Profit varies from month to month, is not guaranteed, and capital can be lost.')
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&amp;family=Manrope:wght@300;400;500;600&amp;display=swap&amp;subset=cyrillic" rel="stylesheet">')


def page(I):
    """I = base url of the images folder."""
    def img(n, alt, cls='', lazy=True):
        return '<img src="%s/%s.webp" alt="%s"%s%s>' % (I, n, alt, ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"', (' class="%s"' % cls) if cls else '')

    gal = [('tea-room-wide', 'l', 'The tea ritual room'), ('spa-front', 'p', 'The house on Jalan Raya Lungsiakan, Kedewatan'),
           ('lounge-wide', 'p', 'The lounge'), ('chandelier', 'p', 'Hand-made lighting'), ('reception', 'p', 'Reception, open every day'),
           ('ritual-table', 'p', 'Five Elements ritual table'), ('spa-room', 'p', 'Treatment floor'), ('spa-interior', 'p', 'The staircase'), ('tea-jars', 'p', 'Five Elements teas'),
           ('welcome-gift', 'p', 'The welcome'), ('spa-detail', 'p', 'Details in natural materials')]
    gal_html = ''.join('<figure class="%s">%s<figcaption>%s</figcaption></figure>' % (o, img(n, c), c) for n, o, c in gal)

    docs = ['Sales by month, the last 24 months', 'Profit and loss statements', 'Bank statements', 'Payroll and team structure',
            'Lease: term, rent and renewal', 'Tax filings', 'Company documents: PT PMA deed, AHU, NIB, shareholders', 'Licences and permits']
    docs_html = ''.join('<li><span>%02d</span>%s</li>' % (i + 1, d) for i, d in enumerate(docs))

    faces = [('Guests, treatments and service standards', 'Daily'), ('Hiring, training and scheduling of the team', 'Daily'),
             ('Purchasing, stock and maintenance', 'Daily'), ('Marketing, bookings and the brand', 'Daily'), ('Bookkeeping and the monthly report', 'Monthly')]
    partner = [('A monthly financial report', 'Published'), ('Your share of the profit, when there is profit', 'Up to 50%'),
               ('A vote on budget, debt and new outlets', 'In the agreement'), ('Access to the books on request', 'In the agreement'),
               ('Exit terms: sale, first refusal, buy-back', 'In the agreement')]
    li = lambda xs: ''.join('<li>%s<i>%s</i></li>' % (a, b) for a, b in xs)

    steps = [('A private call', '30 minutes with the founders. Your questions, the business, the terms.'),
             ('A visit', 'Come as a guest and see the spa working, or join a live video walk-through.'),
             ('NDA and documents', 'The financial pack is shared after a non-disclosure agreement.'),
             ('Due diligence', 'Accounts, lease, licences and company, reviewed with your own lawyer.'),
             ('Agreement', 'Partner agreement and entry as a shareholder before a notary.')]
    steps_html = ''.join('<li><b>%s</b><h4>%s</h4><p>%s</p></li>' % (['I', 'II', 'III', 'IV', 'V'][i], a, b) for i, (a, b) in enumerate(steps))

    faq = [('What exactly is offered?', 'Up to 49% of the shares in the company that operates THE FACES Ubud, an operating wellness spa in Kedewatan, Ubud, for USD 250,000, with a share of the profit of up to 50% set in the final agreement.'),
           ('Can I see the real figures?', 'Yes. After a call and a non-disclosure agreement you receive the accounts, monthly sales, bank statements, lease and company documents, to review with your own advisers.'),
           ('Do I have to run the spa?', 'No. THE FACES runs the spa every day: team, guests, purchasing, marketing and bookkeeping. Your rights to information and votes are written into the partnership agreement.'),
           ('Can a foreigner own shares in a business in Bali?', 'Yes, through an Indonesian company with foreign shareholders (PT PMA). Your lawyer can verify the structure before you sign.'),
           ('Is a return guaranteed?', 'No. Profit varies with the seasons and from month to month, a month can end with no distribution, and capital can be lost. We prefer to show you the accounts rather than make promises.'),
           ('Can I visit before deciding?', 'Yes, and we recommend it. Book a treatment as a guest, meet the team, then decide with the documents in front of you.')]
    faq_html = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in faq)

    return '''<div id="tq" data-page="ubud49" data-lang="en">
<header class="hd"><div class="w">
  <a class="logo" href="#top" aria-label="THE FACES"><img src="%(I)s/logo-dark.png" alt="THE FACES" width="96" height="48"></a>
  <nav aria-label="Sections"><a href="#opportunity">The opportunity</a><a href="#business">The business</a><a href="#founders">Founders</a><a href="#process">Process</a></nav>
  <div class="r"><select aria-label="Language" id="tq-lang"><option value="en">EN</option></select><a class="btn" href="#enquiry" data-cta="header">Private presentation</a></div>
</div></header>

<section class="hero" id="top">
  <div class="tx">
    <span class="ey">Private business opportunity · Ubud, Bali</span>
    <h1>A distinguished business.<em>A new chapter.</em></h1>
    <p class="lead">Become a co-owner of THE FACES Ubud, an established wellness house in the green north of Ubud, run every day by the team of its founders.</p>
    <div class="figs"><div><b>49%%</b><span>Business ownership</span></div><div><b>$250,000</b><span>Acquisition price</span></div></div>
    <div class="acts"><a class="btn" href="#enquiry" data-cta="hero" data-reason="stake">Request a private presentation</a><a class="tl" href="#enquiry" data-cta="hero_info" data-reason="info">Request financial information</a></div>
    <p class="note">Private enquiries only · Financial information under NDA · Visits by appointment</p>
  </div>
  <figure class="ph">%(hero)s<figcaption>Ubud, Bali</figcaption></figure>
</section>

<section class="sec" id="opportunity"><div class="w">
  <div class="sh rv"><span class="num">I.</span><div><h2>The opportunity, <em>in plain terms.</em></h2><p class="lead">One stake in an operating business. Its brand, its team and its management stay with the founders.</p></div></div>
  <dl class="ledger rv">
    <div class="row"><dt>Ownership</dt><dd>Up to 49%% of the shares</dd><p class="n">In the company that operates THE FACES Ubud.</p></div>
    <div class="row"><dt>Acquisition price</dt><dd>USD 250,000</dd><p class="n">Asking price. Final terms in the signed agreement.</p></div>
    <div class="row"><dt>Profit participation</dt><dd>Up to 50%%, monthly</dd><p class="n">Paid when there is profit, after reserves, with a report.</p></div>
    <div class="row"><dt>Operation</dt><dd>Run by THE FACES</dd><p class="n">Team, guests, marketing and accounts, every day.</p></div>
    <div class="row"><dt>Structure</dt><dd>Indonesian company, PT PMA</dd><p class="n">Shareholding verified by your lawyer before signing.</p></div>
  </dl>
</div></section>

<figure class="band rv">%(palms)s<figcaption>Kedewatan, Ubud</figcaption></figure>

<section class="sec alt" id="business"><div class="w">
  <div class="split">
    <figure class="pic tall rv">%(tea)s<figcaption>The tea ritual room, THE FACES Ubud</figcaption></figure>
    <div class="rv">
      <span class="num">II.</span>
      <h2 style="font-size:clamp(36px,4.4vw,62px);line-height:1.04;margin:18px 0 26px">A house that is <em>already open.</em></h2>
      <p class="lead">THE FACES Ubud has welcomed guests for about three years in Kedewatan, a quiet residential stretch of Ubud between rice fields and villas. It is not a plan on paper: it is a working spa, with its guests, its rituals and its team.</p>
      <p>Two floors, about 169 m², designed around the Five Elements rituals of the house: a lounge, a tea ritual room, treatment rooms, a head spa and a cosmetology room. Open every day from 10:00 to 22:00.</p>
      <div class="facts"><div><b>≈169 m²</b><span>Two floors</span></div><div><b>~3 yrs</b><span>Operating in Ubud</span></div><div><b>10–22</b><span>Open daily</span></div><div><b>2013</b><span>Founders in Bali</span></div></div>
    </div>
  </div>
  <div class="plans rv">
    <div><span class="ey">The floor plans</span><p class="small" style="margin:18px 0 22px">From the 2023 interior design project. Labels in Russian. Tap to enlarge.</p>
      <div class="tabs" role="tablist"><button role="tab" aria-selected="true" aria-controls="pl-g" data-f="ground">Ground floor <span>79 m²</span></button><button role="tab" aria-selected="false" aria-controls="pl-u" data-f="upper">Upper floor <span>90 m²</span></button></div></div>
    <div><div class="plan" id="pl-g" role="tabpanel">%(pg)s</div><div class="plan" id="pl-u" role="tabpanel" hidden>%(pu)s</div></div>
  </div>
</div></section>

<section class="sec" id="story"><div class="w">
  <div class="split rev">
    <figure class="pic rv">%(water)s</figure>
    <div class="rv">
      <span class="num">III.</span>
      <p class="quote" style="margin-top:18px">A Bali house of rituals, built by its founders over more than a decade, <em>one guest at a time.</em></p>
      <p class="lead" style="margin-top:26px">THE FACES began in Bali in 2013. Today the brand has two houses, in Ubud and in Sanur, and a signature of its own: the Five Elements rituals, natural materials and a team trained in-house.</p>
    </div>
  </div>
  <div class="years rv"><div><b>2013</b><p>The founders open their first salon in Bali.</p></div><div><b>Ubud</b><p>THE FACES Ubud opens in Kedewatan, about three years ago.</p></div><div><b>Sanur</b><p>A second house; the brand and management stay with the founders.</p></div></div>
</div></section>

<section class="sec alt" id="space" style="padding-bottom:clamp(70px,9vw,120px)">
  <div class="w"><div class="sh rv"><span class="num">IV.</span><div><h2>The space, <em>as it is today.</em></h2><p class="lead">Real photographs of THE FACES Ubud. No renders.</p></div></div></div>
  <div class="gal rv" tabindex="0" aria-label="Gallery">%(gal)s</div>
  <div class="w"><div class="galnav"><button type="button" data-d="-1" aria-label="Previous">←</button><button type="button" data-d="1" aria-label="Next">→</button><div class="bar"><i></i></div></div></div>
</section>

<section class="sec" id="financials"><div class="w">
  <div class="sh rv"><span class="num">V.</span><div><h2>Documented, <em>not promised.</em></h2><p class="lead">We do not publish figures on a web page. After a private call and a non-disclosure agreement you receive the documents to review with your own advisers.</p></div></div>
  <ul class="docs rv">%(docs)s</ul>
  <p class="caution rv">No return is promised. Profit varies with the seasons, a month can end without a distribution, and capital can be lost. The accounts are what confirm, or not, the price.</p>
  <div class="acts rv" style="margin-top:40px"><a class="btn ghost" href="#enquiry" data-cta="financials" data-reason="info">Request financial information</a></div>
</div></section>

<section class="sec alt" id="model"><div class="w">
  <div class="sh rv"><span class="num">VI.</span><div><h2>How it is run.</h2><p class="lead">The partner owns; the house operates. What each side does, and what is written into the agreement.</p></div></div>
  <div class="model rv"><div><h3>THE FACES</h3><ul>%(faces)s</ul></div><div><h3>The partner</h3><ul>%(partner)s</ul></div></div>
</div></section>

<section class="sec fnd" id="founders"><div class="w">
  <div class="split">
    <figure class="pic rv">%(fnd)s</figure>
    <div class="rv">
      <span class="num">VII.</span>
      <h2 style="font-size:clamp(36px,4.4vw,62px);line-height:1.04;margin:18px 0 26px">Anna and Evgenii Dubinin.</h2>
      <p class="lead">More than twenty years creating and running beauty and wellness concepts. Anna leads the concept, the rituals, the brand and the guest experience; Evgenii leads build-out, the team and operations.</p>
      <p>You speak with them directly. There is no broker and no intermediary.</p>
      <div class="vids"><a class="tl" href="%(yten)s" target="_blank" rel="noopener" data-cta="video_en">Watch the founders · English</a><a class="tl" href="%(ytru)s" target="_blank" rel="noopener" data-cta="video_ru">Смотреть · на русском</a></div>
    </div>
  </div>
</div></section>

<section class="g2p" id="guests"><div class="bg">%(lounge)s</div><div class="w rv">
  <span class="ey">From guest to business partner</span>
  <h2>You have experienced THE FACES. <em>Now discover the opportunity behind the brand.</em></h2>
  <p>Many of the people who ask about this stake first came as guests. If you know the house, you already know half of what matters.</p>
  <a class="btn light" href="#enquiry" data-cta="guest_partner" data-reason="meet">Arrange a private meeting</a>
</div></section>

<section class="sec" id="process"><div class="w">
  <div class="sh rv"><span class="num">VIII.</span><div><h2>The acquisition, <em>step by step.</em></h2><p class="lead">Nothing is paid before the documents are reviewed and the agreement is signed before a notary.</p></div></div>
  <ol class="steps rv">%(steps)s</ol>
</div></section>

<section class="sec alt" id="faq"><div class="w">
  <div class="sh rv"><span class="num">IX.</span><div><h2>Questions.</h2></div></div>
  <div class="faq rv">%(faq)s</div>
</div></section>

<section class="sec enq" id="enquiry"><div class="w"><div class="grid">
  <aside class="rv">
    <span class="num">X.</span>
    <h2 style="font-size:clamp(36px,4.4vw,62px);line-height:1.04;margin:18px 0 26px">A private <em>enquiry.</em></h2>
    <p>Three short steps. We reply personally, usually within 24 hours, with a time for a call with the founders.</p>
    <div class="contact">
      <a href="%(wa)s" target="_blank" rel="noopener"><span>WhatsApp</span>+62 821 4708 7927</a>
      <a href="%(tg)s" target="_blank" rel="noopener"><span>Telegram</span>@thefaces2025</a>
      <a href="mailto:%(mail)s" data-cta="email"><span>E-mail</span>%(mail)s</a>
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
      <p class="small"><a class="mail" href="mailto:%(mail)s">%(mail)s</a></p></div>
  </div>
</div></div></section>

<footer class="ft"><div class="w">
  <div class="top"><img src="%(I)s/logo-white.png" alt="THE FACES" width="96" height="48"><div class="links"><a href="#opportunity">Opportunity</a><a href="#business">Business</a><a href="#process">Process</a><a href="/privacy-policy/">Privacy</a></div></div>
  <p class="legal">THE FACES PARTNERS · Bali, Indonesia. %(legal)s</p>
</div></footer>

<div class="mbar"><a href="%(wa)s" target="_blank" rel="noopener">WhatsApp</a><a href="#enquiry" data-cta="mbar" data-reason="stake">Private enquiry</a></div>
</div>''' % dict(I=I, hero=img('hero-terraces', 'Rice terraces near Ubud, Bali', lazy=False), tea=img('tea-room', 'Tea ritual room at THE FACES Ubud'),
                 pg=img('plan-ground', 'Ground floor plan, THE FACES Ubud'), pu=img('plan-upper', 'Upper floor plan, THE FACES Ubud'),
                 water=img('lounge-sofa', 'The lounge at THE FACES Ubud'), gal=gal_html, docs=docs_html, faces=li(faces), partner=li(partner),
                 palms=img('palms', 'Palm-lined road in Kedewatan, Ubud'), fnd=img('founders', 'Anna and Evgenii Dubinin'), lounge=img('sunrise', ''), steps=steps_html, faq=faq_html,
                 wa=WA, tg=TG, mail=MAIL, yten=YT_EN, ytru=YT_RU, legal=LEGAL)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    frag = page('%%Q%%/img')
    open(os.path.join(OUT, 'ubud49.en.html'), 'w', encoding='utf-8').write(frag)
    pv = os.path.join(OUT, 'preview', 'ubud49')
    os.makedirs(pv, exist_ok=True)
    for f in ('quiet.css', 'quiet.js'):
        shutil.copy(os.path.join(D, f), os.path.join(OUT, 'preview', f))
    if os.path.isdir(os.path.join(OUT, 'preview', 'img')):
        shutil.rmtree(os.path.join(OUT, 'preview', 'img'))
    shutil.copytree(os.path.join(D, 'img'), os.path.join(OUT, 'preview', 'img'))
    shutil.copy(os.path.join(D, '..', 'whatsapp-fix', 'wa_gate.js'), os.path.join(OUT, 'preview', 'wa-gate.js'))
    html = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex"><title>THE FACES Ubud · Private business opportunity</title>%s'
            '<link rel="stylesheet" href="../quiet.css"><style>body{margin:0}</style></head><body>%s'
            '<script src="../quiet.js"></script><script src="../wa-gate.js"></script></body></html>') % (FONTS, page('../img'))
    open(os.path.join(pv, 'index.html'), 'w', encoding='utf-8').write(html)
    print('ok', len(frag))
