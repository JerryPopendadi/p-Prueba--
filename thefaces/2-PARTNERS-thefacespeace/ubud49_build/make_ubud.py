"""Builds the Ubud 49% page source (the-faces-ubud-sale.src.html) from the partners landing.
Run from anywhere: python3 make_ubud.py && python3 ../build_pages.py && python3 ../whatsapp-fix/pegar_ubud49.py"""
import os as _os
import re, json, sys, html
sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
from ubud_i18n import T, ORDER

D = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..') + _os.sep
s = open(D + 'the-faces-partners-landing.src.html', encoding='utf-8').read()
E = html.escape
U = 'https://thefacespeace.com/wp-content/uploads/2026/11/'


def grab(pat):
    m = re.search(pat, s, re.S)
    assert m, pat
    return m.group(0)


head = s[:s.index('<div id="tfl"')]
header = grab(r'<header class="top">.*?</header>')
verify = grab(r'<section class="sec ver" id="tfl-verify">.*?</section>')
steps = grab(r'<section class="sec" style="background:#fff;padding-top:80px">.*?</section>')
safe = grab(r'<section class="sec safe">.*?</section>')
fnd = grab(r'<section class="sec fnd">.*?</section>')
faq = grab(r'<section class="sec faq">.*?</section>')
cta = grab(r'<section class="sec cta">.*?</section>')
foot = grab(r'<footer class="foot">.*?</footer>')
mbar = grab(r'<nav class="mbar".*?</nav>')
vidsec = grab(r'<section class="sec vid" id="tfl-video".*?</section>') + '\n\n'
vidsec = vidsec.replace('<button type="button" aria-hidden="true">▶</button>', '<span class="vplay" aria-hidden="true">▶</span>').replace('data-v="M43ffm_eK9o"', 'data-v="M43ffm_eK9o" data-v-ru="M43ffm_eK9o"')
fcard = grab(r'<div class="fcard" id="tfl-form">.*?</div>\n    <div class="hmore">')[:-len('<div class="hmore">')].rstrip()
script = grab(r'<script data-cfasync.*?</script>')

# header: button text, WhatsApp as live page
header = header.replace('Get the project pack', 'Get the Ubud investor pack')
# faq: Ubud questions first
faq = re.sub(r'<details open><summary>How much does a participation cost\?</summary>.*?</details>\s*<details><summary>Do you promise a return\?</summary>.*?</details>',
             '<details open><summary>How much is the stake and what do I receive?</summary><p>US$300,000 for up to 49% of the shares and up to 50% of the profit, paid monthly with a report. Final terms are agreed in writing.</p></details>\n      <details><summary>Can I see the real accounts?</summary><p>Yes, under NDA: financial statements, tax filings, monthly revenue and guest numbers. You can also visit the spa as a guest. Profit varies and capital can be lost.</p></details>', faq, flags=re.S)
assert 'Can I see the real accounts?' in faq
cta = cta.replace('Request a partnership call', 'Get the Ubud investor pack')
steps = steps.replace('Start with step 1', 'Get the Ubud investor pack')

# form card
fcard = fcard.replace('<h3>Get the 4-project pack</h3>', '<h3>Request the Ubud investor pack</h3>')
fcard = re.sub(r'<p class="small">.*?</p>', '<p class="small">Terms, the next steps and a private call with the founders. About 1 minute. Confidential.</p>', fcard, count=1, flags=re.S)
fcard = fcard.replace('<ul class="trust">', '<p class="pn">Your details are used only to reply to your request. <a href="https://thefacespeace.com/privacy-policy/" target="_blank" rel="noopener">Privacy Policy</a></p><ul class="trust">',1)
assert 'Request the Ubud investor pack' in fcard

V = lambda n: '<video muted loop playsinline preload="none" poster="%subud-reel-%d.jpg" data-src="%subud-reel-%d.mp4"></video>' % (U, n, U, n)
caps = ['The spa in Kedewatan, Ubud', 'Face massage', 'The lounge and tea ritual', 'Body treatment', 'The team at reception']
VN = ['local', 'reel-1', 'reel-2', 'reel-3', 'reel-4']
reel = ''.join('<figure class="vc2">%s<figcaption>%s</figcaption></figure>' % (V(i + 1), c) for i, c in enumerate(caps))

HV = ''.join('<div class="hvc"><video muted loop playsinline autoplay preload="auto" poster="%subud-%s.jpg" data-src="%subud-%s.mp4"></video></div>' % (U, n, U, n) for n in ('reel-1', 'local', 'reel-2'))
hero = '''<section class="hero" id="tfl-hero">
  <div class="hv" aria-hidden="true">''' + HV + '''</div>
  <div class="c hgrid">
    <div class="htxt">
      <span class="pill">One 49% stake available</span>
      <span class="eb" id="tfl-eb">THE FACES Ubud · Operating spa, partner wanted</span>
      <h1 id="tfl-h1">Own 49% of an operating spa in Ubud, Bali.</h1>
      <p class="lead" id="tfl-lead">THE FACES Ubud has been open for about 3 years, with real guests and a trained team. A partner can acquire up to 49% of the shares for US$300,000 and receive up to 50% of the profit, paid monthly with a report.</p>
      <div class="chips"><div><b>US$300,000</b><span>49% of the shares</span></div><div><b>≈3 years</b><span>operating in Ubud</span></div><div><b>Monthly</b><span>profit share and report</span></div></div>
    </div>
    ''' + fcard + '''
    <div class="hmore">
      <ul class="ticks">
        <li>US$300,000 · up to 49% of shares · up to 50% of profit</li>
        <li>Open and operating: visit it, book a treatment, meet the team</li>
        <li>Accounts and guest numbers shared under NDA</li>
        <li>Fully managed by THE FACES, with monthly reporting</li>
      </ul>
      <div class="acts">
        <a class="btn btn-l" href="#tfl-form" data-go="hero">Get the Ubud investor pack</a>
        <a class="btn btn-ow" href="#tfl-reel" data-go="hero_video">▶ See the business</a>
      </div>
      <small class="note">For business partners only. Not a spa booking, not a public offer.</small>
    </div>
  </div>
</section>

<section class="kn">
  <div class="c kn-g">
    <div class="kn-i"><strong>US$300,000</strong><span>for up to 49% of the shares</span></div>
    <div class="kn-i"><strong>≈3 years</strong><span>operating in Ubud</span></div>
    <div class="kn-i"><strong>4.9 ★</strong><span>855 Google reviews</span></div>
    <div class="kn-i"><strong>Monthly</strong><span>reporting to every partner</span></div>
  </div>
</section>

<section class="story" id="tfl-reel">
  <div class="stick">
    <div class="stage">''' + ''.join('<video class="sv%s" muted loop playsinline preload="none" poster="%subud-%s.jpg" data-src="%subud-%s.mp4"></video>' % (' on' if i == 0 else '', U, n, U, n) for i, n in enumerate(VN)) + '''</div>
    <div class="shade"></div>
    <div class="c scopy">
      <span class="eb">See the business</span>
      <h2>A spa that already works</h2>
      <p class="sp">Real guests, real treatments, the real team. This is not a plan on paper.</p>
      <div class="caps">''' + ''.join('<span class="cp%s">%s</span>' % (' on' if i == 0 else '', c) for i, c in enumerate(caps)) + '''</div>
      <div class="acts"><a class="btn btn-l" href="#tfl-form" data-go="reel">Get the Ubud investor pack</a>
      <a class="btn btn-ow" href="https://calendar.app.google/b7nddp1H5fBoGYT98" target="_blank" rel="noopener" data-cal="reel">Book a private call</a></div>
    </div>
    <div class="prog"><i></i></div>
  </div>
</section>

'''+ vidsec +'''<section class="sec loc" id="tfl-loc">
  <div class="c locg">
    <figure class="vc2 vloc"><video muted loop playsinline preload="none" poster="''' + U + '''ubud-aerial.jpg" data-src="''' + U + '''ubud-aerial.mp4"></video></figure>
    <div>
      <span class="eb">The location</span>
      <h2>Kedewatan, Ubud: rice fields, jungle and guests all around</h2>
      <p>Jl. Raya Lungsiakan, Kedewatan, Ubud, Bali 80571 · Open daily 10:00–22:00</p>
      <div class="stat"><strong>6.95M</strong><span>foreign tourist arrivals in Bali in 2025, +9.7% on 2024 · BPS Bali</span></div>
      <div class="acts"><a class="btn" href="#tfl-form" data-go="loc">Get the Ubud investor pack</a>
      <a class="btn btn-o" href="https://www.google.com/maps/search/?api=1&amp;query=The+Faces+Spa+Ubud+Jl.+Raya+Lungsiakan" target="_blank" rel="noopener" data-ver="map_ubud">Open in Google Maps →</a></div>
    </div>
  </div>
</section>

<section class="sec terms" id="tfl-terms">
  <div class="c">
    <span class="eb">How the participation works</span>
    <h2 style="max-width:820px">Terms, in plain words</h2>
    <div class="g3" style="margin-top:36px">
      <div class="card"><h3>Terms</h3><ul class="ul">
        <li>Investment: US$300,000</li>
        <li>Up to 49% of shares and up to 50% of profit</li>
        <li>Profit share paid monthly, with a monthly financial report</li>
        <li>Trademark and management stay with the founders</li>
        <li>Professional local management: you do not run the spa</li>
        <li>Exit and transfer conditions defined in writing</li></ul></div>
      <div class="card"><h3>What you review before deciding (under NDA)</h3><ul class="ul">
        <li>Financial statements, tax filings and monthly revenue by season</li>
        <li>Guest numbers, treatment menu, prices and average ticket</li>
        <li>Staff structure, payroll, lease, licences and permits</li>
        <li>Ownership structure, management agreement, fees and exit terms</li></ul></div>
      <div class="card"><h3>A good fit if you…</h3><ul class="ul">
        <li>prefer an operating business to a project on paper</li>
        <li>live in Bali or want to back a business you can visit</li>
        <li>accept the risks of a private company and a long horizon</li></ul></div>
    </div>
    <p class="legal">Indicative, as reported by the project team in October 2026. Final terms only in a written agreement, after due diligence and only where the law of your country allows. Profit is not guaranteed and capital can be lost.</p>
    <div class="acts" style="margin-top:26px"><a class="btn" href="#tfl-form" data-go="terms">Get the Ubud investor pack</a></div>
  </div>
</section>
'''

css = """
/* ubud sale */
#tfl .reel{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
#tfl .vc2{position:relative;margin:0;aspect-ratio:9/16;background:#111;overflow:hidden;border-radius:2px;box-shadow:0 18px 50px rgba(0,0,0,.18)}
#tfl .vc2 video{width:100%;height:100%;object-fit:cover;display:block}
#tfl .vc2 figcaption{position:absolute;left:0;right:0;bottom:0;padding:34px 16px 16px;color:#fff;font-size:13px;font-weight:600;letter-spacing:.4px;background:linear-gradient(transparent,rgba(0,0,0,.72))}
#tfl .locg{display:grid;grid-template-columns:.62fr 1.38fr;gap:56px;align-items:center}
#tfl .vloc{max-width:360px;width:100%;margin:0 auto}
#tfl .loc .stat{margin:26px 0 30px;padding:20px 24px;background:#fff;border-left:3px solid var(--gold)}
#tfl .loc .stat strong{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:46px;line-height:1;font-weight:500;color:var(--forest)}
#tfl .loc .stat span{font-size:13px;color:var(--muted)}
#tfl .terms{background:#fff}
#tfl .terms .card{background:var(--paper)}
#tfl .terms .card h3{font-size:25px;margin-bottom:12px}
@media(max-width:900px){#tfl .reel{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin:0 -5vw;padding:0 5vw 14px;-webkit-overflow-scrolling:touch}#tfl .reel .vc2{flex:0 0 68%;scroll-snap-align:start}#tfl .locg{grid-template-columns:1fr;gap:30px}}
"""
css += "\n#tfl .pill{display:inline-block;background:#E2D3B5;color:#17251C;font-size:11px;font-weight:700;letter-spacing:2px;text-transform:uppercase;padding:7px 14px;margin-bottom:18px}\n#tfl .chips{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0 0}\n#tfl .chips div{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.22);backdrop-filter:blur(6px);padding:14px 18px;min-width:150px}\n#tfl .chips b{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:32px;font-weight:500;line-height:1.1;color:#fff}\n#tfl .chips span{font-size:12px;color:rgba(255,255,255,.8)}\n@media(max-width:600px){#tfl .chips{gap:8px;flex-wrap:nowrap}#tfl .chips div{min-width:0;flex:1 1 0;padding:10px}#tfl .chips b{font-size:19px}#tfl .chips span{font-size:10.5px}}\n#tfl .pn{font-size:11.5px;color:var(--muted);margin:12px 0 0;line-height:1.5}\n#tfl .pn a{text-decoration:underline}\n"
css += '\n/* immersive */\n#tfl .hero{min-height:100svh;overflow:hidden;background:#0d1511}\n#tfl .hv{position:absolute;inset:-8% 0;display:grid;grid-template-columns:repeat(3,1fr);z-index:0}\n#tfl .hvc{position:relative;overflow:hidden;will-change:transform}\n#tfl .hvc video{width:100%;height:100%;object-fit:cover;display:block}\n#tfl .hero:before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(8,16,11,.86) 0%,rgba(8,16,11,.5) 55%,rgba(8,16,11,.22) 100%),linear-gradient(180deg,rgba(8,16,11,.35),transparent 30%,rgba(8,16,11,.55))}\n#tfl .hero .hgrid{position:relative;z-index:2}\n#tfl .story{height:500vh;position:relative;padding:0;background:#0d1511}\n#tfl .stick{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden;color:#fff}\n#tfl .stage{position:absolute;inset:0}\n#tfl .sv{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .9s ease,transform 6s ease;transform:scale(1.08)}\n#tfl .sv.on{opacity:1;transform:scale(1)}\n#tfl .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,16,11,.55),rgba(8,16,11,.1) 40%,rgba(8,16,11,.82))}\n#tfl .scopy{position:relative;height:100%;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:9vh;z-index:2}\n#tfl .scopy .eb{color:#E2D3B5}\n#tfl .scopy h2{color:#fff;max-width:760px}\n#tfl .scopy .sp{color:rgba(255,255,255,.85);max-width:560px}\n#tfl .caps{position:relative;height:64px;margin:6px 0 22px}\n#tfl .cp{position:absolute;left:0;top:0;font-family:\'Cormorant Garamond\',Georgia,serif;font-size:clamp(28px,4vw,48px);font-style:italic;color:#E2D3B5;opacity:0;transform:translateY(18px);transition:all .6s ease}\n#tfl .cp.on{opacity:1;transform:none}\n#tfl .prog{position:absolute;left:0;right:0;bottom:0;height:3px;background:rgba(255,255,255,.15);z-index:3}\n#tfl .prog i{display:block;height:100%;width:0;background:#E2D3B5}\n#tfl .locg figure{will-change:transform}\n#tfl.js .rv{opacity:0;transform:translateY(34px);transition:opacity .9s ease,transform 1s cubic-bezier(.2,.7,.2,1)}\n#tfl.js .rv.in{opacity:1;transform:none}\n@media(max-width:900px){#tfl .hv{grid-template-columns:1fr}#tfl .hvc:not(:nth-child(2)){display:none}#tfl .hero:before{background:linear-gradient(180deg,rgba(8,16,11,.78),rgba(8,16,11,.55) 50%,rgba(8,16,11,.85))}#tfl .story{height:440vh}#tfl .scopy{padding-bottom:12vh}}\n@media(prefers-reduced-motion:reduce){#tfl .story{height:auto}#tfl .stick{position:relative;height:auto;min-height:80vh}#tfl.js .rv{opacity:1;transform:none;transition:none}#tfl .hvc,#tfl .locg figure{transform:none!important}}\n'

# ---- luxury: offer ledger + gallery ----
_CTA = '<a class="btn" href="#tfl-form" data-go="offer">Get the Ubud investor pack</a><a class="btn btn-o" href="https://calendar.app.google/b7nddp1H5fBoGYT98" target="_blank" rel="noopener" data-cal="offer">Book a private call</a>'
_rows = [('Location', 'Ubud'), ('Stage', 'Operating'), ('Participation', 'US$300,000'), ('Stake', 'Up to 49% of shares · up to 50% of profit'), ('Format', 'Wellness spa'), ('Key fact', 'Verified accounts on request'), ('Payouts', 'Monthly share of profit with a financial report · THE FACES runs daily operations')]
_led = ''.join('<div><dt>' + a + '</dt><dd' + (' class="big"' if a == 'Participation' else '') + '>' + b + '</dd></div>' for a, b in _rows)
OFFER = ('<section class="sec offer" id="tfl-offer">\n  <div class="c offg">\n    <div class="offl">\n'
 '      <span class="eb">The offer at a glance</span>\n      <h2>One stake, in one operating spa</h2>\n'
 '      <p class="lead2">One 49% stake in THE FACES Ubud, an operating spa. The founders keep the trademark and the management.</p>\n'
 '      <p class="who">THE FACES is a Bali spa company founded by Anna and Evgenii Dubinin, with its first salon in 2013. This page is only about the sale of a stake in THE FACES Ubud. It is not a spa booking page.</p>\n'
 '      <div class="acts">' + _CTA + '</div>\n    </div>\n    <dl class="ledger">' + _led + '</dl>\n  </div>\n</section>\n\n'
 '<section class="sec gal" id="tfl-gal">\n  <div class="c">\n    <span class="eb">The spa in Kedewatan, Ubud</span>\n    <div class="mos">'
 '<figure class="m1"><img src="' + U + 'DSC03305-scaled.jpg" alt="THE FACES Ubud treatment room" loading="lazy"></figure>'
 '<figure class="m2"><img src="' + U + 'DSC03214-559x1024.jpg" alt="THE FACES Ubud spa" loading="lazy"></figure>'
 '<figure class="m3"><img src="' + U + 'DSC03400-768x1267.jpg" alt="THE FACES Ubud interior" loading="lazy"></figure>'
 '<figure class="m4"><img src="' + U + 'DSC03255-scaled.jpg" alt="THE FACES Ubud details" loading="lazy"></figure>'
 '</div>\n  </div>\n</section>\n\n')
hero = hero.replace('<section class="story" id="tfl-reel">', OFFER + '<section class="story" id="tfl-reel">', 1)
css += r"""
/* ---- luxury layer ---- */
#tfl{--gold:#C2A46B;--gold2:#9C7C45;--ivory:#FBF8F1}
#tfl .sec{padding:128px 0}
#tfl h1{font-size:clamp(46px,6.2vw,96px);letter-spacing:-1.5px;font-weight:400;line-height:1.02}
#tfl h2{font-size:clamp(36px,4.6vw,66px);letter-spacing:-.8px}
#tfl .eb{letter-spacing:4px;font-size:10.5px}
#tfl .eb:before{content:"";display:inline-block;width:34px;height:1px;background:currentColor;vertical-align:middle;margin:0 14px 2px 0;opacity:.8}
#tfl .btn{letter-spacing:2.2px;font-size:11px;padding:19px 34px}
#tfl .hero .btn-l{background:var(--gold);border-color:var(--gold);color:#121a15}
#tfl .hero .btn-l:hover{background:#d8bd86;border-color:#d8bd86}
#tfl .hero:after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;opacity:.07;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2'/></filter><rect width='160' height='160' filter='url(%23n)'/></svg>")}
#tfl .fcard{border:0;box-shadow:0 40px 90px rgba(0,0,0,.35);border-top:3px solid var(--gold)}
#tfl .offer{background:var(--ivory)}
#tfl .offg{display:grid;grid-template-columns:1fr 1fr;gap:clamp(40px,6vw,96px);align-items:start}
#tfl .offg>*{min-width:0}
#tfl .lead2{font-family:'Cormorant Garamond',Georgia,serif;font-size:clamp(22px,2.2vw,28px);line-height:1.4;color:var(--ink)}
#tfl .who{font-size:14px;border-left:1px solid var(--gold);padding-left:18px;margin:26px 0 34px}
#tfl .ledger{margin:0;border-top:1px solid var(--ink)}
#tfl .ledger div{display:grid;grid-template-columns:150px 1fr;gap:20px;padding:18px 0;border-bottom:1px solid var(--line)}
#tfl .ledger dt{font-size:10.5px;letter-spacing:2px;text-transform:uppercase;color:var(--gold2);font-weight:600;padding-top:5px}
#tfl .ledger dd{margin:0;font-family:'Cormorant Garamond',Georgia,serif;font-size:22px;line-height:1.3;color:var(--ink)}
#tfl .ledger dd.big{font-size:44px;line-height:1;color:var(--forest)}
#tfl .gal{background:#fff;padding-top:110px}
#tfl .mos{display:grid;grid-template-columns:repeat(12,1fr);grid-auto-rows:80px;gap:14px;margin-top:26px}
#tfl .mos figure{margin:0;overflow:hidden;background:var(--paper)}
#tfl .mos img{width:100%;height:100%;object-fit:cover;display:block;transition:transform 1.6s cubic-bezier(.2,.7,.2,1)}
#tfl .mos figure:hover img{transform:scale(1.05)}
#tfl .m1{grid-column:1/8;grid-row:span 7}#tfl .m2{grid-column:8/13;grid-row:span 4}#tfl .m3{grid-column:8/11;grid-row:span 3}#tfl .m4{grid-column:11/13;grid-row:span 3}
#tfl .card{border-color:transparent;box-shadow:0 1px 0 var(--line)}
#tfl .kn{background:#0f1a14}
#tfl .kn-i strong{color:#E2D3B5;font-size:38px}
#tfl[data-lang="ar"] .ledger dd,#tfl[data-lang="th"] .ledger dd,#tfl[data-lang="ja"] .ledger dd,#tfl[data-lang="zh"] .ledger dd,#tfl[data-lang="ar"] .lead2,#tfl[data-lang="th"] .lead2,#tfl[data-lang="ja"] .lead2,#tfl[data-lang="zh"] .lead2{font-family:inherit;font-size:18px}
#tfl[dir="rtl"] .who{border-left:0;border-right:1px solid var(--gold);padding-left:0;padding-right:18px}
#tfl[dir="rtl"] .eb:before{margin:0 0 2px 14px}
@media(max-width:900px){#tfl .sec{padding:84px 0}#tfl .offg{grid-template-columns:1fr}#tfl .ledger div{grid-template-columns:110px 1fr}#tfl .ledger dd.big{font-size:36px}#tfl .mos{grid-auto-rows:60px;gap:8px}#tfl .m1{grid-column:1/13;grid-row:span 5}#tfl .m2{grid-column:1/7;grid-row:span 5}#tfl .m3{grid-column:7/13;grid-row:span 5}#tfl .m4{display:none}}
"""

# ---- Instagram reels (official embeds, loaded when visible) ----
_IG = ['DgMfwugB-IA', 'DfxH_g_S2Ix', 'DfldEycBg3s', 'DfE5q4nSIYp', 'DemykAmOCvA', 'Dc0OKLhsCzh']
_W = ['local', 'reel-1', 'reel-2', 'reel-3', 'reel-4', 'aerial']
IGSEC = ('<section class="sec ig" id="tfl-ig">\n  <div class="c">\n    <span class="eb">Live from our spa</span>\n    <h2 style="max-width:820px">Real days at THE FACES, as our guests see them</h2>\n'
 '    <div class="wall">' + ''.join('<figure class="wv w%d"><video muted loop playsinline preload="none" poster="%subud-%s.jpg" data-src="%subud-%s.mp4"></video></figure>' % (i, U, n, U, n) for i, n in enumerate(_W)) + '</div>\n'
 '    <div class="ig2"><a class="btn btn-o" href="https://www.instagram.com/thefacesubud/" target="_blank" rel="noopener" data-ig="ubud">@thefacesubud · View on Instagram</a></div>\n'
 '  </div>\n</section>\n\n')
hero = hero.replace('<section class="sec loc" id="tfl-loc">', IGSEC + '<section class="sec loc" id="tfl-loc">', 1)
assert 'tfl-ig' in hero
# honest stat strip: the 855 reviews belong to Sanur, so the Ubud strip shows the company history instead
hero = hero.replace('<div class="kn-i"><strong>4.9 ★</strong><span>855 Google reviews</span></div>', '<div class="kn-i"><strong>2013</strong><span>our first salon in Bali</span></div>', 1)
css += r"""
#tfl .ig{background:var(--ivory)}
#tfl .wall{display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:150px;gap:16px;margin-top:34px}
#tfl .wv{margin:0;overflow:hidden;border-radius:28px;background:#1b2a22;box-shadow:0 22px 50px rgba(31,58,46,.12)}
#tfl .wv video{width:100%;height:100%;object-fit:cover;display:block;transition:transform 1.6s cubic-bezier(.2,.7,.2,1)}
#tfl .wv:hover video{transform:scale(1.04)}
#tfl .w0{grid-column:1/3;grid-row:span 4;border-radius:200px 200px 28px 28px}#tfl .w1{grid-column:3/5;grid-row:span 2}#tfl .w2{grid-column:5/7;grid-row:span 3}#tfl .w3{grid-column:3/5;grid-row:span 2}#tfl .w4{grid-column:5/7;grid-row:span 1}#tfl .w5{display:none}
#tfl .ig2{margin-top:30px}
@media(max-width:700px){#tfl .wall{grid-template-columns:1fr 1fr;grid-auto-rows:120px;gap:10px}#tfl .w0{grid-column:1/2;grid-row:span 3}#tfl .w1{grid-column:2/3;grid-row:span 3}#tfl .w2,#tfl .w3{grid-column:auto;grid-row:span 2}#tfl .w4{display:none}}
"""

# ---- risks section + organic spa design layer ----
_RK = [('Minority stake', 'You own up to 49%. The founders keep daily management; your rights, such as reports and a veto on key decisions, are written into the agreement.'),
       ('Profit varies', 'Spa revenue follows the tourist seasons. Profit is shared monthly when there is profit; it is not fixed or guaranteed.'),
       ('Not a traded asset', 'Shares in a private company are not sold on a market. Exit and transfer conditions are agreed in writing before you sign.'),
       ('Local rules', 'The structure uses an Indonesian company with foreign shareholders (PT PMA). Your own lawyer should review it before you decide.')]
RISK = ('<section class="sec risk" id="tfl-risk">\n  <div class="c">\n    <span class="eb">Risks, said plainly</span>\n    <h2 style="max-width:820px">A serious investor asks about risks first. Here they are.</h2>\n'
        '    <div class="rk">' + ''.join('<div class="rkc"><h3>' + a + '</h3><p>' + b + '</p></div>' for a, b in _RK) + '</div>\n  </div>\n</section>\n\n')
hero = hero.replace('<section class="sec terms" id="tfl-terms">', '<section class="sec terms" id="tfl-terms">', 1)
assert '</section>' in hero
_i = hero.index('<section class="sec terms" id="tfl-terms">'); _j = hero.index('</section>', _i) + len('</section>')
hero = hero[:_j] + '\n\n' + RISK + hero[_j:]
css += r"""
/* ---- organic spa layer: soft curves, calm trust palette ---- */
#tfl{--paper:#F6F1E8;--ivory:#FBF8F2;--ink:#1B2A22;--muted:#5D6A60;--forest:#1F3A2E;--forest2:#2E5141;--line:#E4DDCF;--gold:#C2A46B;--gold2:#8E7142;--sage:#DCE4D6}
#tfl .hero{background:#0d1511}
#tfl .btn{border-radius:999px}
#tfl .lsel{border-radius:999px;padding:9px 12px}
#tfl .pill{border-radius:999px}
#tfl .eb:before{width:7px;height:7px;border-radius:50%;background:var(--gold);opacity:1;margin:0 12px 2px 0}
#tfl .fcard{border-radius:30px;border-top:0;overflow:hidden}
#tfl .fcard:before{content:"";display:block;height:4px;margin:-34px -34px 30px;background:linear-gradient(90deg,var(--gold),#E2D3B5,var(--gold))}
#tfl .chips div{border-radius:20px}
#tfl .sec,#tfl .story,#tfl .kn{position:relative;border-radius:56px 56px 0 0;margin-top:-56px}
#tfl .sec:not(.fnd):not(.cta){background:var(--paper)}
#tfl .kn{z-index:3;padding-top:24px}
#tfl .story{z-index:4;overflow:hidden;overflow:clip}
#tfl .stick{border-radius:56px 56px 0 0}
#tfl .offer,#tfl .ig{background:var(--ivory)}
#tfl .gal,#tfl .terms,#tfl .vid,#tfl .sec.who{background:#fff}
#tfl .ver,#tfl .safe{background:var(--sage)}
#tfl .risk{background:var(--ivory)}
#tfl .ledger{background:#fff;border-radius:30px;border-top:0;padding:10px 30px;box-shadow:0 30px 70px rgba(31,58,46,.08)}
#tfl .ledger div:last-child{border-bottom:0}
#tfl .mos figure{border-radius:28px}
#tfl .m1{border-radius:400px 400px 28px 28px!important}
#tfl .card,#tfl .box{border-radius:26px;border:0;box-shadow:0 18px 44px rgba(31,58,46,.07)}
#tfl .step{border-top:0;background:#fff;border-radius:26px;padding:26px 24px;box-shadow:0 14px 34px rgba(31,58,46,.06)}
#tfl .after{border-radius:30px}
#tfl .vbox,#tfl .vc2,#tfl .igc{border-radius:28px;overflow:hidden}
#tfl .vloc{border-radius:200px 200px 28px 28px!important}
#tfl .faq details{border-color:var(--line)}
#tfl .faq summary::after{border-radius:50%}
#tfl .loc .stat{border-left:0;border-radius:24px;box-shadow:0 14px 34px rgba(31,58,46,.06)}
#tfl .rk{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:34px}
#tfl .rkc{background:#fff;border-radius:26px;padding:28px 24px;box-shadow:0 18px 44px rgba(31,58,46,.07)}
#tfl .rkc h3{font-size:24px;margin-bottom:10px}
#tfl .rkc p{font-size:14px;margin:0}
#tfl .cta{border-radius:56px 56px 0 0}
#tfl .foot{border-radius:0}
@media(max-width:1000px){#tfl .rk{grid-template-columns:1fr 1fr}}
@media(max-width:600px){#tfl .rk{grid-template-columns:1fr}#tfl .sec,#tfl .story,#tfl .kn{border-radius:34px 34px 0 0;margin-top:-34px}#tfl .stick{border-radius:34px 34px 0 0}#tfl .ledger{padding:6px 18px}}
"""

css += r"""
/* ---- accessibility & readability (WCAG AA contrast, focus, sizes) ---- */
#tfl{--gold2:#6B5129;--muted:#4A564D;--wa:#157A41}
#tfl .eb{font-size:11.5px}
#tfl .legal,#tfl .pn{color:var(--muted);font-size:12.5px}
#tfl .step .n{color:var(--gold2)}
#tfl .fnd img{border-radius:200px 200px 28px 28px}
#tfl .ledger dt,#tfl .pvl2 dt,#tfl .cmp tbody th{font-size:11.5px}
#tfl p,#tfl li{font-size:max(15px,1em)}
#tfl .vbox .vplay{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:2;width:88px;height:88px;border-radius:50%;background:#fff;color:var(--forest);font-size:30px;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(0,0,0,.3)}
#tfl .fnd .eb,#tfl .cta .eb{color:#E2D3B5}
#tfl a:focus-visible,#tfl button:focus-visible,#tfl select:focus-visible,#tfl [tabindex]:focus-visible{outline:3px solid #C2A46B;outline-offset:3px;border-radius:12px}
"""

css += r"""
/* ---- THE FACES brand type: one family (Montserrat), thin headings, clear buttons ---- */
#tfl h1,#tfl h2,#tfl h3,#tfl .lead2,#tfl .ledger dd,#tfl .kn-i strong,#tfl .chips b,#tfl .stat strong,#tfl .cp,#tfl .vbig,#tfl .step .n,#tfl .pc .tk,#tfl .pvk,#tfl .loc .stat strong,#tfl .ledger dd.big{font-family:Montserrat,Arial,sans-serif;font-style:normal}
#tfl h1{font-weight:200;letter-spacing:-.02em;line-height:1.04}
#tfl h2{font-weight:200;letter-spacing:-.015em;line-height:1.08}
#tfl h3{font-weight:400;letter-spacing:-.005em;font-size:22px;line-height:1.25}
#tfl .lead2{font-weight:300;font-size:clamp(19px,1.8vw,24px);line-height:1.5}
#tfl .ledger dd{font-weight:400;font-size:17px;line-height:1.45}
#tfl .ledger dd.big{font-weight:400;font-size:clamp(22px,2.2vw,28px);line-height:1.2;letter-spacing:-.01em;white-space:nowrap}
#tfl .ledger dd{font-size:16px}
#tfl .ledger dt{align-self:center}
#tfl .kn-i strong,#tfl .chips b,#tfl .loc .stat strong{font-weight:300;letter-spacing:-.02em}
#tfl .chips b{font-size:26px}
#tfl .cp{font-weight:300;letter-spacing:-.01em;font-size:clamp(24px,3.2vw,40px)}
#tfl .step .n{font-weight:200;font-size:42px}
#tfl .vbig{font-weight:300}
#tfl .btn{min-height:54px;padding:17px 32px;font-family:Montserrat,Arial,sans-serif;font-size:12px;font-weight:600;letter-spacing:.16em;border-width:1.5px;line-height:1.2}
#tfl .btn{background:var(--forest);border-color:var(--forest);color:#fff}
#tfl .btn:hover{background:#0f241b;border-color:#0f241b;color:#fff}
#tfl .btn-o{background:transparent;color:var(--forest);border-color:var(--forest)}
#tfl .btn-o:hover{background:var(--forest);color:#fff}
#tfl .hero .btn-l,#tfl .story .btn-l{background:#C9A35A;border-color:#C9A35A;color:#0f1a14}
#tfl .hero .btn-l:hover,#tfl .story .btn-l:hover{background:#dcbb7a;border-color:#dcbb7a}
#tfl .fnd .btn-l,#tfl .cta .btn-l,#tfl .after .btn-l{background:#fff;border-color:#fff;color:#0f1a14}
#tfl .btn-ow{background:rgba(255,255,255,.06);color:#fff;border-color:rgba(255,255,255,.85)}
#tfl .btn-ow:hover{background:#fff;color:#0f1a14}
#tfl .topr .btn{min-height:44px;padding:12px 22px;font-size:11px}
#tfl .acts{gap:14px}
/* hero fits one screen */
#tfl .hero h1,#tfl[data-lang] .hero h1{font-size:clamp(34px,3.7vw,56px);line-height:1.08;letter-spacing:-.02em;font-weight:200;margin:0 0 16px;max-width:15ch}
#tfl .hero .hgrid{padding:clamp(28px,5vh,56px) 0 clamp(28px,5vh,56px);column-gap:clamp(32px,4vw,64px);align-items:center;min-height:calc(100svh - 92px);grid-template-rows:auto auto;align-content:center}
#tfl .hero .pill{margin-bottom:14px}
#tfl .hero .eyebrow,#tfl .hero .kick{margin-bottom:14px}
#tfl .hero .fcard{padding:clamp(22px,3vh,34px) clamp(22px,2.4vw,34px)}
#tfl .hero .fcard h2,#tfl .hero .fcard h3{font-size:clamp(22px,1.9vw,28px);line-height:1.2;font-weight:300;margin-bottom:10px}
#tfl .hero .fcard p,#tfl .hero .fcard li{font-size:14px;line-height:1.5}
#tfl .hero .fcard ol,#tfl .hero .fcard ul{margin:12px 0}
#tfl .hero .hgrid>:not(.fcard) ul{display:none}
#tfl .hero .hgrid>:not(.fcard) p{font-size:16px;line-height:1.6;max-width:56ch}
#tfl .hero .chips{margin-top:18px}
#tfl .hero .acts{margin-top:22px}
/* no appear/parallax effects: instant, light */
#tfl.js .rv,#tfl .rv{opacity:1!important;transform:none!important;transition:none!important}
#tfl .hvc,#tfl .vloc,#tfl .locg figure{transform:none!important;will-change:auto!important}
#tfl .sv{transition:opacity .4s ease!important;transform:none!important}
/* story on desktop: vertical reels in a portrait frame, never stretched */
@media(min-width:901px){
#tfl .story .stick{background:radial-gradient(120% 90% at 80% 50%,#1f3a2e 0%,#0d1511 70%)}
#tfl .story .stage{left:auto;right:max(5vw,calc((100vw - 1200px)/2));top:10vh;bottom:10vh;width:calc(80vh*9/16);border-radius:200px 200px 32px 32px;overflow:hidden;box-shadow:0 40px 100px rgba(0,0,0,.5)}
#tfl .story .shade{display:none}
#tfl .story .scopy{justify-content:center;padding-bottom:0}
#tfl .story .scopy>*{max-width:min(560px,calc(100% - 80vh*9/16 - 60px))}
#tfl .story .scopy .eb{color:#E2D3B5}
}
@media(max-width:900px){#tfl .hero .hgrid{min-height:0;grid-template-columns:minmax(0,1fr)}#tfl .hero .hgrid>*{min-width:0}#tfl .topr .btn{display:none}#tfl .hero .chips b{font-size:15px}#tfl .hero .chips{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}#tfl .hero .chips>div{padding:12px 10px;min-width:0}#tfl .hero .chips b{font-size:17px;white-space:nowrap}#tfl .hero .chips span{font-size:11px}#tfl .hero h1,#tfl[data-lang] .hero h1{font-size:clamp(32px,8.6vw,44px);max-width:none}}
"""
head = head.replace('</style>', css + '</style>', 1)

body = ('<div id="tfl" data-tf-lang-root="" lang="en">\n<span id="tf1" hidden=""></span>\n\n' + header + '\n\n' + hero + '\n' + verify + '\n\n' + steps + '\n\n' + safe + '\n\n' + fnd + '\n\n' + faq + '\n\n' + cta + '\n\n' + foot + '\n\n' + mbar + '\n\n</div>\n\n')

# script adaptations
js = script
js = js.replace("var id=v.getAttribute('data-v');v.style.backgroundImage", "var id0=v.getAttribute('data-v');v.style.backgroundImage").replace("'url(https://i.ytimg.com/vi/'+id+'/hqdefault.jpg)'", "'url(https://i.ytimg.com/vi/'+id0+'/hqdefault.jpg)'").replace("function play(){if(v.querySelector('iframe'))return;", "function play(){if(v.querySelector('iframe'))return;var id=(cur==='ru'&&v.getAttribute('data-v-ru'))||id0;")
js = re.sub(r"var MM=\[.*?\n  \];", "var MM=[];", js, count=1, flags=re.S)
assert 'var MM=[];' in js
js = js.replace("var mmInterest='',MMcur=null;", "var mmInterest='project_ubud',MMcur=null;")
js = js.replace("project:'',", "project:'',")
# remove the previewer (not used on this page)
js = re.sub(r"\n  /\* ---------- project previewer.*?\n  \}\)\(\);\n", "\n", js, count=1, flags=re.S)
assert 'project previewer' not in js
IGJS = "\n  /* ---------- Instagram embeds: load Instagram's script only when the section is near ---------- */\n  (function(){var sec=q('#tfl-ig');if(!sec)return;var done=false;function go(){if(done)return;done=true;if(window.instgrm){window.instgrm.Embeds.process();return}var sc=document.createElement('script');sc.async=true;sc.src='https://www.instagram.com/embed.js';document.body.appendChild(sc);track('thefaces_instagram_view',{placement:'ubud_reels'})}\n    if('IntersectionObserver' in window){var io3=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){go();io3.disconnect()}})},{rootMargin:'600px 0px'});io3.observe(sec)}else{go()}})();\n"
MOTION = "\n  /* ---------- scroll motion: parallax hero, scroll-driven story, reveals ---------- */\n  (function(){var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;root.classList.add('js');\n    var hv=[].slice.call(root.querySelectorAll('.hvc')),hero=q('#tfl-hero'),st=q('#tfl-reel'),svs=[].slice.call(root.querySelectorAll('.sv')),cps=[].slice.call(root.querySelectorAll('.cp')),pg=q('.prog i'),loc=q('.vloc'),cur=-1,tick=false;\n    [].forEach.call(root.querySelectorAll('.sec h2,.sec .eb,.card,.step,.stat,.cmp,.after,.kn-i,details'),function(el){if(!el.closest('.hero')&&!el.closest('.story'))el.classList.add('rv')});\n    if('IntersectionObserver' in window){var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io2.unobserve(e.target)}})},{threshold:.12});[].forEach.call(root.querySelectorAll('.rv'),function(el){io2.observe(el)})}else{[].forEach.call(root.querySelectorAll('.rv'),function(el){el.classList.add('in')})}\n    function frame(){tick=false;var h=window.innerHeight,y=window.pageYOffset;\n      if(!rm&&hero&&y<h*1.3){var k=[.12,-.07,.18];hv.forEach(function(c,i){c.style.transform='translate3d(0,'+(y*k[i%3])+'px,0) scale('+(1+y*.00018)+')'})}\n      if(st){var r=st.getBoundingClientRect(),tot=st.offsetHeight-h,p=tot>0?Math.min(1,Math.max(0,-r.top/tot)):0,n=svs.length,i2=Math.min(n-1,Math.floor(p*n));\n        if(pg)pg.style.width=(p*100)+'%';\n        if(i2!==cur){cur=i2;svs.forEach(function(v,j){v.classList.toggle('on',j===i2)});cps.forEach(function(c,j){c.classList.toggle('on',j===i2)})}}\n      if(!rm&&loc){var r2=loc.getBoundingClientRect(),d=(r2.top+r2.height/2-h/2)/h;loc.style.transform='translate3d(0,'+(d*-60)+'px,0)'}}\n    window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(frame)}},{passive:true});window.addEventListener('resize',frame);frame();\n  })();\n"
vid = """
  /* ---------- videos: load and play only while visible ---------- */
  (function(){var vs=[].slice.call(root.querySelectorAll('video[data-src]'));function load(v){if(!v.getAttribute('src')){v.setAttribute('src',v.getAttribute('data-src'))}}
    if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){load(v);var p=v.play();if(p&&p.catch){p.catch(function(){})}}else{v.pause()}})},{threshold:.3});vs.forEach(function(v){io.observe(v)})}else{vs.forEach(load)}})();
"""
js = js.replace("  window.dataLayer=window.dataLayer||[];\n  function track(", MOTION + vid + "  window.dataLayer=window.dataLayer||[];\n  function track(", 1)
assert 'videos: load and play' in js
js = js.replace("pack:'',", "pack:'',")

exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'patch_ux.py'),encoding='utf-8').read())
# translations: existing dict + new
m = re.search(r'/\*I18N-START\*/(.*?)/\*I18N-END\*/', js, re.S)
d = json.loads(m.group(1))
for r in T:
    d[r[0]] = dict(zip(ORDER, r[1:]))
# nbsp-money: keep amounts on one line
for _k in d:
    for _l in d[_k]:
        if isinstance(d[_k][_l], str):
            d[_k][_l] = re.sub(r'(\d{3}) (000)', '\\1\u00a0\\2', d[_k][_l]).replace('000 US$', '000\u00a0US$')
js = js[:m.start(1)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + js[m.end(1):]

_ld_old = '''<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"DaySpa","name":"THE FACES Ubud","url":"https://thefacespeace.com/own-49-of-operating-spa-in-ubud-bali/","address":{"@type":"PostalAddress","streetAddress":"Jl. Raya Lungsiakan, Kedewatan","addressLocality":"Ubud","addressRegion":"Bali","postalCode":"80571","addressCountry":"ID"},"openingHours":"Mo-Su 10:00-22:00","email":"info@thefacespeace.com"},{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":"How much is the stake and what do I receive?","acceptedAnswer":{"@type":"Answer","text":"US$300,000 for up to 49% of the shares and up to 50% of the profit, paid monthly with a report. Final terms are agreed in writing."}},{"@type":"Question","name":"Can I see the real accounts?","acceptedAnswer":{"@type":"Answer","text":"Yes, under NDA: financial statements, tax filings, monthly revenue and guest numbers. You can also visit the spa as a guest. Profit varies and capital can be lost."}}]}]}</script>
'''
head = head.replace('family=Cormorant+Garamond:wght@400;500;600&amp;family=Montserrat:wght@300;400;500;600;700', 'family=Montserrat:wght@200;300;400;500;600;700')
out = (head + body + ld + js).replace("'Cormorant Garamond',Georgia,serif","Montserrat,Arial,sans-serif").replace('"Cormorant Garamond",Georgia,serif','Montserrat,Arial,sans-serif') + '\n'
out = out.replace('data-v-ru="M43ffm_eK9o"','data-v-ru="uaOdDmGgYvE"')
# investor WhatsApp for this page
for _a,_b in [('wa.me/6282147087927','wa.me/6282147087927'),('wa.me/6282323223433','wa.me/6282147087927'),('+62 821 4708 7927','+62 821 4708 7927'),('+62 821 47087927','+62 821 4708 7927')]:
    out = out.replace(_a,_b)
out = out.replace('uploads/2026/11/ubud-local', 'uploads/2026/12/ubud-local')
# Telegram next to WhatsApp: form card, form fallback, final block (prefilled text is added by the WhatsApp/Telegram runtime)
_TG = 'href="https://t.me/thefaces2025" target="_blank" rel="noopener"'
_n0 = len(out)
out = out.replace('rel="noopener">WhatsApp us instead</a>', 'rel="noopener">WhatsApp us instead</a><a data-tg="form" ' + _TG + '>Message us on Telegram</a>', 1)
out = out.replace('mailto:info@thefacespeace.com?subject=Spa%20partnership%20Bali', 'mailto:info@thefacespeace.com?subject=THE%20FACES%20Ubud%2049%25')
out = out.replace('data-cal="missing">Book a private call</a></p>', 'data-cal="missing">Book a private call</a> · <a data-wa="missing" href="https://wa.me/6282147087927" target="_blank" rel="noopener">WhatsApp</a> · <a data-tg="missing" ' + _TG + '>Telegram</a></p>', 1)
out = out.replace('<a data-wa="final" href="https://wa.me/6282147087927" target="_blank" rel="noopener">WhatsApp +62 821 4708 7927</a></div>', '<a data-wa="final" href="https://wa.me/6282147087927" target="_blank" rel="noopener">WhatsApp +62 821 4708 7927</a><a data-tg="final" ' + _TG + '>Telegram @thefaces2025</a></div>', 1)
# i18n review: WordPress turns ' into ’ in page text, so look up both forms; translate the opening hours next to the address
_a = "function L(k){var n=norm(k),e=I18N[n];"
assert out.count(_a) == 1
out = out.replace(_a, "function L(k){var n=norm(k),e=I18N[n]||I18N[n.replace(/[‘’]/g,\"'\").replace(/[“”]/g,'\"')];")
_a = 'Bali 80571 · Open daily 10:00–22:00</p>'
assert out.count(_a) == 1
out = out.replace(_a, 'Bali 80571 · <span>Open daily 10:00–22:00</span></p>')
# mobile bottom bar: WhatsApp · Telegram · Request a call (icons above the labels so three fit on 320 px)
_TGSVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21.2 4.1 2.9 11.2c-.8.3-.8 1.4 0 1.7l4.6 1.6 1.7 5.4c.2.6 1 .8 1.5.3l2.6-2.4 4.8 3.5c.6.4 1.4.1 1.5-.6l3-15.3c.2-.9-.6-1.6-1.4-1.3z"></path><path d="m7.5 14.5 10-7.2-7.4 8.2"></path></svg>'
_a = '</svg>WhatsApp</a>\n  <a class="go" href="#tfl-form" data-go="mobile">'
assert out.count(_a) == 1, out.count(_a)
out = out.replace(_a, '</svg>WhatsApp</a>\n  <a class="tg" data-tg="mobile" ' + _TG + '>' + _TGSVG + 'Telegram</a>\n  <a class="go" href="#tfl-form" data-go="mobile">')
_a = 'grid-template-columns:1fr 2fr;background:#fff;'
assert out.count(_a) == 1
out = out.replace(_a, 'grid-template-columns:1fr 1fr 1.75fr;background:#fff;')
_a = '#tfl .mbar a.go{background:var(--forest);color:#fff}'
assert out.count(_a) == 1
out = out.replace(_a, _a + '\n#tfl .mbar a:not(.go){flex-direction:column;gap:3px;padding:9px 4px 8px;font-size:10px;letter-spacing:.6px}\n#tfl .mbar a.tg{color:#229ed9;border-left:1px solid var(--line)}\n#tfl .mbar a.go{text-align:center;line-height:1.35}\n@media(max-width:360px){#tfl .mbar a.go{font-size:10.5px;letter-spacing:.3px}}')
# Telegram clicks in the page's own dataLayer events (new event, next to thefaces_whatsapp_click)
_a = "if(a.hasAttribute('data-wa'))track('thefaces_whatsapp_click',{placement:a.getAttribute('data-wa')});"
assert out.count(_a) == 1
out = out.replace(_a, _a + "\n    if(a.hasAttribute('data-tg'))track('thefaces_telegram_click',{placement:a.getAttribute('data-tg')});")
assert out.count('t.me/thefaces2025') == 4 and 'Spa%20partnership' not in out, out.count('t.me/thefaces2025')
open(D + 'the-faces-ubud-sale.src.html', 'w', encoding='utf-8').write(out)
print(len(out), len(d))
