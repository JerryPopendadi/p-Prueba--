# ---- UX / SEO review pass (Dec 2026) ----
U2 = 'https://thefacespeace.com/wp-content/uploads/2026/11/'
import base64 as _b64
import os as _os2
_RD = _os2.path.join(_os2.path.dirname(_os2.path.abspath(__file__)), 'reels') + '/'
_POS = json.load(open(_RD + 'pos.json'))
_REELS = ['Dc0OKLhsCzh', 'DemykAmOCvA', 'DfE5q4nSIYp', 'Dfj1OK3BsHu']
def _img(i):
    return 'data:image/webp;base64,' + _b64.b64encode(open(_RD + 'reel-%d.webp' % (i + 1), 'rb').read()).decode()
REELROW = ('    <h3 class="igh">Reels from @thefacesubud</h3>\n    <p class="igp">Tap a reel to watch it on Instagram.</p>\n    <div class="igr">'
  + ''.join('<a class="igc2" href="https://www.instagram.com/reel/%s/" target="_blank" rel="noopener" data-ig="reel_%s" style="background-image:url(%s)" aria-label="THE FACES Ubud reel %d on Instagram"><span class="igi" style="top:%s%%" aria-hidden="true"><b>▶</b></span><span class="igt"><span>View on Instagram</span> ↗</span></a>' % (rid, rid, _img(i), i + 1, _POS[i]) for i, rid in enumerate(_REELS))
  + '</div>\n')
body = body.replace('    <div class="ig2"><a class="btn btn-o" href="https://www.instagram.com/thefacesubud/"', REELROW + '    <div class="ig2"><a class="btn btn-o" href="https://www.instagram.com/thefacesubud/"', 1)
assert 'instagram.com/reel/Dfj1OK3BsHu' in body
# founders video: language choice instead of the duplicated Instagram links
body, n = re.subn(r'<div class="ig"><a href="https://www.instagram.com/thefacesubud/".*?</div>', '<div class="vl" role="group" aria-label="Video language"><button type="button" data-vl="M43ffm_eK9o">▶ English</button><button type="button" data-vl="uaOdDmGgYvE">▶ Русский</button></div>', body, count=1, flags=re.S)
assert n == 1
# copy that fits an operating spa (not a construction project)
body = body.replace('<h3>Capital in tranches</h3><p>Released against agreed construction and launch milestones from a dedicated project account.</p>', '<h3>Payment after due diligence</h3><p>You pay only after reviewing the documents and signing the shareholder agreement before a notary.</p>', 1)
body = body.replace('<h3>Documents first</h3><p>Lease, permits, budget and schedule are shared for your due diligence before anything is signed.</p>', '<h3>Documents first</h3><p>Lease, licences, accounts and company documents are shared for your due diligence before anything is signed.</p>', 1)
body = body.replace('No. THE FACES manages construction, hiring, training, marketing, daily operations and accounting. You receive monthly reports and vote on key decisions.', 'No. THE FACES runs daily operations, hiring, training, marketing and accounting. You receive monthly reports and vote on key decisions.', 1)
assert 'Payment after due diligence' in body and 'manages construction' not in body
# keyword phrase for Google, already translated
body = body.replace('<span class="eb">The offer at a glance</span>', '<span class="eb">Spa business for sale in Ubud</span>', 1)

css2 = r"""
/* review pass */
#tfl .story{height:320vh}
@media(max-width:900px){#tfl .story{height:300vh}}
#tfl .terms .card{background:#fff}
#tfl .loc .stat{display:table;padding:20px 28px}
#tfl .w4 video{object-position:center 22%}
#tfl .vl{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:22px}
#tfl .vl button,#tfl .igc2{font-family:Montserrat,Arial,sans-serif;cursor:pointer}
#tfl .vl button{min-height:48px;padding:12px 24px;border-radius:999px;border:1.5px solid var(--forest);background:#fff;color:var(--forest);font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase}
#tfl .vl button:hover,#tfl .vl button[aria-pressed="true"]{background:var(--forest);color:#fff}
#tfl .igh{margin:56px 0 4px;font-size:24px;font-weight:300}
#tfl .igp{margin:0 0 20px;font-size:14px}
#tfl .igr{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
#tfl .igc2{position:relative;aspect-ratio:9/16;border:0;border-radius:28px;overflow:hidden;background:#1b2a22 center/cover no-repeat;padding:0;box-shadow:0 22px 50px rgba(31,58,46,.12)}
#tfl .igc2:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,16,11,.05),rgba(8,16,11,.6))}
#tfl .igi{position:absolute;left:50%;transform:translate(-50%,-50%);width:40%;aspect-ratio:1;border-radius:50%;background:rgba(255,255,255,.14);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.55);display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(0,0,0,.25);transition:background .25s}
#tfl .igi b{display:flex;align-items:center;justify-content:center;width:48%;aspect-ratio:1;border-radius:50%;background:#fff;color:var(--forest);font-size:18px;padding-left:3px}
#tfl .igc2:hover .igi{background:rgba(255,255,255,.32)}
#tfl .igc2{display:block;text-decoration:none}
#tfl .igt{position:absolute;left:18px;right:18px;bottom:16px;color:#fff;font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase}
#tfl .igc2 iframe{position:absolute;inset:0;width:100%;height:100%;border:0;background:#fff}
#tfl .igc2.on:before,#tfl .igc2.on .igi,#tfl .igc2.on .igt{display:none}
@media(max-width:900px){#tfl .igr{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 5vw;gap:12px;margin:0 -5vw;padding:0 5vw 12px}#tfl .igc2{flex:0 0 72%;scroll-snap-align:start}}
"""
head = head.replace('</style>', css2 + '</style>', 1)

JSX = """
  /* ---------- founders video: language buttons ---------- */
  root.addEventListener('click',function(e){var t=e.target.closest?e.target.closest('[data-vl]'):null;if(!t)return;
    var v=q('#tfl-vbox');if(!v)return;var f=v.querySelector('iframe');if(f)f.parentNode.removeChild(f);v.setAttribute('data-pick',t.getAttribute('data-vl'));[].forEach.call(root.querySelectorAll('[data-vl]'),function(b){b.setAttribute('aria-pressed',b===t?'true':'false')});v.click()});
"""
js = js.replace("  window.dataLayer=window.dataLayer||[];\n  function track(", JSX + "  window.dataLayer=window.dataLayer||[];\n  function track(", 1)
js = js.replace("var id=(cur==='ru'&&v.getAttribute('data-v-ru'))||id0;", "var id=v.getAttribute('data-pick')||(cur==='ru'?v.getAttribute('data-v-ru'):'')||id0;", 1)
assert "data-pick" in js and 'instagram.com/reel/' not in js

T += [
("▶ See the business", "▶ Conoce el negocio", "▶ Посмотреть на бизнес", "▶ Подивитися на бізнес", "▶ شاهد النشاط", "▶ 看看这门生意", "▶ ビジネスを見る", "▶ ดูธุรกิจ", "▶ Découvrir l’entreprise", "▶ Das Geschäft ansehen"),
("Payment after due diligence", "Pago tras la revisión", "Оплата после проверки", "Оплата після перевірки", "الدفع بعد الفحص النافي للجهالة", "尽职调查后付款", "デューデリジェンス後のお支払い", "ชำระเงินหลังการตรวจสอบ", "Paiement après la due diligence", "Zahlung nach der Prüfung"),
("You pay only after reviewing the documents and signing the shareholder agreement before a notary.",
 "Solo pagas después de revisar los documentos y firmar el pacto de socios ante notario.",
 "Вы платите только после изучения документов и подписания акционерного соглашения у нотариуса.",
 "Ви платите лише після перевірки документів і підписання акціонерної угоди в нотаріуса.",
 "لا تدفع إلا بعد مراجعة المستندات وتوقيع اتفاقية المساهمين أمام كاتب العدل.",
 "您仅在审阅文件并在公证人面前签署股东协议后付款。",
 "書類を確認し、公証人の前で株主間契約に署名した後にのみお支払いいただきます。",
 "คุณชำระเงินหลังจากตรวจเอกสารและลงนามสัญญาผู้ถือหุ้นต่อหน้าโนตารีแล้วเท่านั้น",
 "Vous ne payez qu’après avoir examiné les documents et signé le pacte d’associés devant notaire.",
 "Sie zahlen erst, nachdem Sie die Unterlagen geprüft und den Gesellschaftervertrag beim Notar unterschrieben haben."),
("Lease, licences, accounts and company documents are shared for your due diligence before anything is signed.",
 "El alquiler, las licencias, las cuentas y los documentos de la empresa se comparten para tu revisión antes de firmar nada.",
 "Аренда, лицензии, отчётность и документы компании предоставляются для вашей проверки до подписания чего-либо.",
 "Оренда, ліцензії, звітність і документи компанії надаються для вашої перевірки до підписання будь-чого.",
 "نشاركك عقد الإيجار والتراخيص والحسابات ووثائق الشركة لفحصها قبل توقيع أي شيء.",
 "在签署任何文件之前，我们会提供租约、执照、账目和公司文件供您尽职调查。",
 "署名の前に、賃貸契約、許認可、決算、会社書類をデューデリジェンス用に共有します。",
 "เราแชร์สัญญาเช่า ใบอนุญาต บัญชี และเอกสารบริษัทให้คุณตรวจสอบก่อนลงนามใดๆ",
 "Bail, licences, comptes et documents de la société vous sont transmis pour votre due diligence avant toute signature.",
 "Mietvertrag, Lizenzen, Zahlen und Gesellschaftsunterlagen erhalten Sie zur Prüfung, bevor etwas unterschrieben wird."),
("No. THE FACES runs daily operations, hiring, training, marketing and accounting. You receive monthly reports and vote on key decisions.",
 "No. THE FACES se encarga de la operación diaria, la contratación, la formación, el marketing y la contabilidad. Recibes informes mensuales y votas las decisiones clave.",
 "Нет. THE FACES ведёт ежедневную работу, найм, обучение, маркетинг и бухгалтерию. Вы получаете ежемесячные отчёты и голосуете по ключевым решениям.",
 "Ні. THE FACES веде щоденну роботу, найм, навчання, маркетинг і бухгалтерію. Ви отримуєте щомісячні звіти та голосуєте з ключових рішень.",
 "لا. تتولى THE FACES التشغيل اليومي والتوظيف والتدريب والتسويق والمحاسبة. تتلقى تقارير شهرية وتصوّت على القرارات الرئيسية.",
 "不需要。THE FACES 负责日常运营、招聘、培训、营销和会计。您每月收到报告，并对关键决策投票。",
 "いいえ。日々の運営、採用、研修、マーケティング、会計はTHE FACESが担います。あなたは毎月レポートを受け取り、重要事項に投票します。",
 "ไม่ต้อง THE FACES ดูแลการดำเนินงานประจำวัน การจ้างงาน การฝึกอบรม การตลาด และบัญชี คุณได้รับรายงานทุกเดือนและออกเสียงในเรื่องสำคัญ",
 "Non. THE FACES gère l’exploitation quotidienne, le recrutement, la formation, le marketing et la comptabilité. Vous recevez des rapports mensuels et votez sur les décisions clés.",
 "Nein. THE FACES übernimmt den täglichen Betrieb, Personal, Schulung, Marketing und Buchhaltung. Sie erhalten monatliche Berichte und stimmen über wichtige Entscheidungen ab."),
("Reels from @thefacesubud", "Reels de @thefacesubud", "Reels @thefacesubud", "Reels @thefacesubud", "مقاطع Reels من ‎@thefacesubud", "@thefacesubud 的 Reels", "@thefacesubud のリール", "Reels จาก @thefacesubud", "Reels de @thefacesubud", "Reels von @thefacesubud"),
("Tap a reel to watch it on Instagram.", "Pulsa un reel para verlo en Instagram.", "Нажмите на reel, чтобы посмотреть его в Instagram.", "Натисніть на reel, щоб переглянути його в Instagram.", "اضغط على أي مقطع لمشاهدته على إنستغرام.", "点击任一 Reel，在 Instagram 上观看。", "リールをタップするとInstagramで再生されます。", "แตะที่ Reel เพื่อดูบน Instagram", "Touchez un reel pour le regarder sur Instagram.", "Tippen Sie auf ein Reel, um es auf Instagram anzusehen."),
("@thefacesubud · View on Instagram", "@thefacesubud · Ver en Instagram", "@thefacesubud · Смотреть в Instagram", "@thefacesubud · Дивитися в Instagram", "‎@thefacesubud · عرض على إنستغرام", "@thefacesubud · 在 Instagram 上查看", "@thefacesubud · Instagramで見る", "@thefacesubud · ดูบน Instagram", "@thefacesubud · Voir sur Instagram", "@thefacesubud · Auf Instagram ansehen"),
("Play reel", "Ver reel", "Смотреть", "Дивитися", "شاهد", "播放", "再生", "เล่น", "Lire le reel", "Reel abspielen"),
]

# ---- structured data for Google ----
_FAQ = re.findall(r'<details[^>]*><summary>([^<]*)</summary><p>([^<]*)</p></details>', body)
assert len(_FAQ) >= 6
_PAGE = 'https://thefacespeace.com/own-49-of-operating-spa-in-ubud-bali/'
_LD = {"@context": "https://schema.org", "@graph": [
  {"@type": "WebPage", "@id": _PAGE + "#page", "url": _PAGE, "name": "Own 49% of an operating spa in Ubud, Bali | THE FACES", "inLanguage": "en",
   "description": "One 49% stake in THE FACES Ubud, an operating spa in Kedewatan, Ubud. US$250,000 for up to 49% of the shares and up to 50% of the profit, paid monthly with a report. Profit varies and capital can be lost.",
   "about": {"@id": _PAGE + "#spa"}, "publisher": {"@id": "https://thefacespeace.com/#org"},
   "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "THE FACES Partners", "item": "https://thefacespeace.com/"}, {"@type": "ListItem", "position": 2, "name": "Ubud spa, 49% stake", "item": _PAGE}]}},
  {"@type": "Organization", "@id": "https://thefacespeace.com/#org", "name": "THE FACES", "url": "https://thefacespeace.com/", "email": "info@thefacespeace.com", "foundingDate": "2013",
   "logo": "https://thefacespeace.com/wp-content/uploads/2026/08/cropped-negro-logo-e1788874445128-300x150.png",
   "founder": [{"@type": "Person", "name": "Anna Dubinin"}, {"@type": "Person", "name": "Evgenii Dubinin"}],
   "sameAs": ["https://www.instagram.com/thefacesubud/", "https://www.instagram.com/thefaces_sanur/", "https://thefacesbali.com/"]},
  {"@type": "DaySpa", "@id": _PAGE + "#spa", "name": "THE FACES Ubud", "parentOrganization": {"@id": "https://thefacespeace.com/#org"},
   "image": [U2 + "DSC03305-scaled.jpg", U2 + "DSC03214-559x1024.jpg"],
   "address": {"@type": "PostalAddress", "streetAddress": "Jl. Raya Lungsiakan, Kedewatan", "addressLocality": "Ubud", "addressRegion": "Bali", "postalCode": "80571", "addressCountry": "ID"},
   "openingHours": "Mo-Su 10:00-22:00", "sameAs": ["https://www.instagram.com/thefacesubud/"]},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q_, "acceptedAnswer": {"@type": "Answer", "text": a_}} for q_, a_ in _FAQ]}]}
ld = '<script type="application/ld+json">' + json.dumps(_LD, ensure_ascii=False, separators=(',', ':')) + '</script>\n'

# ---- mobile pass: no clipped figures, no black video boxes, lighter scrolling ----
css3 = r"""
#tfl video[data-src]:not(.sv){opacity:0;transition:opacity .35s ease}
#tfl video[data-src].ok{opacity:1}
#tfl .stage{background:#0d1511 center/cover no-repeat}
#tfl .sv.on:not(.ok){opacity:0!important}
#tfl .hvc,#tfl .wv,#tfl .vloc{background-position:center;background-size:cover;background-repeat:no-repeat}
@media(max-width:900px){
#tfl .hero .chips{grid-template-columns:1fr 1fr!important}
#tfl .hero .chips>div:first-child{grid-column:1/-1}
#tfl .hero .chips b{font-size:20px!important}
#tfl .kn{display:none}
#tfl .hero .eb{display:none}
#tfl .ledger div{grid-template-columns:1fr!important;gap:4px!important}
#tfl .ledger dt{padding-top:0}
#tfl .faq summary{display:grid;grid-template-columns:minmax(0,1fr) auto}
#tfl .btn{letter-spacing:.08em!important;padding:16px 20px!important;font-size:11.5px!important}
#tfl .acts .btn{width:100%}
#tfl .kn-i{min-width:0;padding:22px 16px}
#tfl .kn-i strong{font-size:clamp(22px,6.6vw,30px)!important;white-space:nowrap}
#tfl h1,#tfl h2{font-weight:300!important}
#tfl .top,#tfl .chips div,#tfl .igi{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
#tfl .top{background:#F8F7F3}
#tfl .igi{background:rgba(20,30,24,.45)}
#tfl .hero:after{display:none}
#tfl .card,#tfl .box,#tfl .rkc,#tfl .step,#tfl .wv,#tfl .igc2,#tfl .ledger{box-shadow:0 8px 22px rgba(31,58,46,.07)}
}
"""
head = head.replace('</style>', css3 + '</style>', 1)

_VID_OLD = js[js.index("  /* ---------- videos: load and play only while visible ---------- */"):]
_VID_OLD = _VID_OLD[:_VID_OLD.index("})();\n") + 6]
_VID_NEW = """  /* ---------- videos: poster stays visible until the video really plays (no black boxes) ---------- */
  (function(){var vs=[].slice.call(root.querySelectorAll('video[data-src]'));
    function load(v){if(!v.getAttribute('src')){v.setAttribute('src',v.getAttribute('data-src'));v.preload='auto'}}
    function go(v){load(v);var p=v.play();if(p&&p.catch){p.catch(function(){})}}
    vs.forEach(function(v){v.addEventListener('playing',function(){v.classList.add('ok')});var po=v.getAttribute('poster');if(po&&!v.classList.contains('sv')){v.parentNode.style.backgroundImage='url('+po+')'}});
    var others=vs.filter(function(v){return !v.classList.contains('sv')});
    if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){go(e.target)}else{e.target.pause()}})},{rootMargin:'250px 0px'});others.forEach(function(v){io.observe(v)})}else{others.forEach(go)}
    window.__tflStory=function(i){var svs=[].slice.call(root.querySelectorAll('.sv')),stg=q('.stage');svs.forEach(function(v,j){if(j!==i){v.pause()}});if(i<0)return;var a=svs[i];if(!a)return;if(stg){stg.style.backgroundImage='url('+a.getAttribute('poster')+')'}go(a);var nx=svs[i+1];if(nx){load(nx)}};
  })();
"""
js = js.replace(_VID_OLD, _VID_NEW, 1)
assert 'no black boxes' in js
# story: load only the active clip (and the next one), only when the section is near
_m_old = "if(i2!==cur){cur=i2;svs.forEach(function(v,j){v.classList.toggle('on',j===i2)});cps.forEach(function(c,j){c.classList.toggle('on',j===i2)})}}"
assert _m_old in js
js = js.replace(_m_old, "var near=r.top<h*1.6&&r.bottom>-h*.6;if(!near){if(cur>-1){cur=-1;if(window.__tflStory)window.__tflStory(-1)}}else if(i2!==cur){cur=i2;svs.forEach(function(v,j){v.classList.toggle('on',j===i2)});cps.forEach(function(c,j){c.classList.toggle('on',j===i2)});if(window.__tflStory)window.__tflStory(i2)}}", 1)
# no parallax / reveal work on scroll
js = js.replace("if(!rm&&hero&&y<h*1.3){var k=[.12,-.07,.18];hv.forEach(function(c,i){c.style.transform='translate3d(0,'+(y*k[i%3])+'px,0) scale('+(1+y*.00018)+')'})}", "", 1)
js = js.replace("if(!rm&&loc){var r2=loc.getBoundingClientRect(),d=(r2.top+r2.height/2-h/2)/h;loc.style.transform='translate3d(0,'+(d*-60)+'px,0)'}", "", 1)
js = js.replace("[].forEach.call(root.querySelectorAll('.sec h2,.sec .eb,.card,.step,.stat,.cmp,.after,.kn-i,details'),function(el){if(!el.closest('.hero')&&!el.closest('.story'))el.classList.add('rv')});", "", 1)
assert 'translate3d' not in js

# ---- the building: floor schematic from the 2023 design project ----
def _zs(zs):
    return '<div class="zs">' + ''.join('<div class="z%s" style="flex:%s"><span class="zn">%s</span><span class="za">%s</span></div>' % (' hi' if hi else '', f, n, a) for n, a, f, hi in zs) + '</div>'
BLD = ('<section class="sec bld" id="tfl-bld">\n  <div class="c">\n    <span class="eb">The building</span>\n    <h2>Two floors, about 169 m²</h2>\n'
  '    <p class="st">← <span>Street side</span></p>\n'
  '    <p class="fl">Ground floor · 79 m²</p>\n    ' + _zs([('Reception and lounge', '24.6 m²', 5, False), ('Treatment hall', '41.7 m²', 8.2, True), ('Foyer, WCs, stairs', '12.9 m²', 3.1, False)]) + '\n'
  '    <p class="fl">Second floor · 90 m²</p>\n    ' + _zs([('Cosmetology room', '25.4 m²', 5.2, True), ('Head spa and massage zone', '43.7 m²', 8.8, True), ('Relax, stairs, technical', '20.7 m²', 3, False)]) + '\n'
  '    <p class="legal">Schematic, not to scale. Green: treatment areas. Areas from the 2023 interior design project; measured plans are part of the investor pack.</p>\n'
  '    <h3 class="plh">Floor plans of both floors</h3>\n    <p class="plp">From the 2023 interior design project. Tap a plan to open it full size.</p>\n'
  '    <div class="plg"><a class="plc" href="https://thefacespeace.com/wp-content/plugins/thefaces-ubud-landings/assets/img/plan-ground.jpg" target="_blank" rel="noopener" data-go="plan_ground"><img src="https://thefacespeace.com/wp-content/plugins/thefaces-ubud-landings/assets/img/plan-ground.jpg" alt="Ground floor plan, THE FACES Ubud" loading="lazy" width="1033" height="1800"><span>Ground floor · 79 m²</span></a>'
  '<a class="plc" href="https://thefacespeace.com/wp-content/plugins/thefaces-ubud-landings/assets/img/plan-upper.jpg" target="_blank" rel="noopener" data-go="plan_upper"><img src="https://thefacespeace.com/wp-content/plugins/thefaces-ubud-landings/assets/img/plan-upper.jpg" alt="Second floor plan, THE FACES Ubud" loading="lazy" width="1150" height="1620"><span>Second floor · 90 m²</span></a></div>\n'
  '    <p class="legal">Labels in Russian, from the designer’s drawings. The layout today may differ in details; the measured plans are in the investor pack.</p>\n'
  '    <div class="acts" style="margin-top:22px"><a class="btn" href="#tfl-form" data-go="building">Get the Ubud investor pack</a></div>\n'
  '  </div>\n</section>\n\n')
assert '<section class="story" id="tfl-reel">' in body
body = body.replace('<section class="story" id="tfl-reel">', BLD + '<section class="story" id="tfl-reel">', 1)
css4 = r"""
#tfl .bld h2{margin-bottom:26px}
#tfl .bld .st{font-size:12.5px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--gold2);margin:0 0 14px}
#tfl .bld .fl{font-size:19px;font-weight:400;color:var(--ink);margin:0 0 12px}
#tfl .bld .zs{display:flex;gap:10px;margin:0 0 28px}
#tfl .bld .z{min-width:0;display:flex;flex-direction:column;gap:4px;background:#FBF8F2;border:1.5px solid #D9CFBD;border-radius:20px;padding:20px 22px}
#tfl .bld .z.hi{background:#DCE4D6;border-color:#9FB39F}
#tfl .bld .zn{font-size:16.5px;font-weight:500;line-height:1.3;color:var(--ink)}
#tfl .bld .za{font-size:14px;color:var(--muted)}
@media(max-width:700px){#tfl .bld .zs{flex-direction:column;gap:8px}#tfl .bld .z{flex:none!important;flex-direction:row;justify-content:space-between;align-items:center;gap:12px;padding:16px 18px}#tfl .bld .za{white-space:nowrap}}
#tfl .bld .plh{font-size:24px;font-weight:300;margin:40px 0 6px}
#tfl .bld .plp{font-size:14px;color:var(--muted);margin:0 0 16px}
#tfl .bld .plg{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:0 0 12px}
#tfl .bld .plc{display:block;background:#fff;border:1.5px solid #D9CFBD;border-radius:20px;padding:12px;text-decoration:none;color:var(--ink)}
#tfl .bld .plc:hover{border-color:var(--gold)}
#tfl .bld .plc img{display:block;width:100%;height:440px;object-fit:contain}
#tfl .bld .plc span{display:block;font-size:14.5px;font-weight:500;padding:10px 4px 2px}
@media(max-width:700px){#tfl .bld .plg{grid-template-columns:1fr}#tfl .bld .plc img{height:380px}}
"""
head = head.replace('</style>', css4 + '</style>', 1)
T += [
("Floor plans of both floors", "Planos de las dos plantas", "Планы обоих этажей", "Плани обох поверхів", "مخططات الطابقين", "两层平面图", "両フロアの平面図", "แปลนชั้นทั้งสองชั้น", "Plans des deux niveaux", "Grundrisse beider Etagen"),
("From the 2023 interior design project. Tap a plan to open it full size.", "Del proyecto de interiorismo de 2023. Toca un plano para verlo a tamaño completo.", "Из дизайн-проекта интерьера 2023 года. Нажмите на план, чтобы открыть его целиком.", "З дизайн-проєкту інтер’єру 2023 року. Натисніть на план, щоб відкрити його повністю.", "من مشروع التصميم الداخلي لعام 2023. اضغط على المخطط لفتحه بالحجم الكامل.", "出自 2023 年室内设计方案。点击平面图可查看大图。", "2023年のインテリアデザイン計画より。平面図をタップすると全体を表示します。", "จากโครงการออกแบบภายในปี 2023 แตะที่แปลนเพื่อเปิดดูขนาดเต็ม", "Issus du projet d’architecture intérieure de 2023. Touchez un plan pour l’ouvrir en grand.", "Aus dem Innenarchitektur-Projekt 2023. Tippen Sie auf einen Plan, um ihn in voller Größe zu öffnen."),
("Labels in Russian, from the designer’s drawings. The layout today may differ in details; the measured plans are in the investor pack.", "Rótulos en ruso, de los dibujos de la diseñadora. La distribución actual puede variar en detalles; los planos con medidas están en el dossier para inversores.", "Подписи на русском — из чертежей дизайнера. Сегодняшняя расстановка может отличаться в деталях; обмерные планы — в пакете для инвестора.", "Підписи російською — з креслень дизайнера. Сьогоднішнє розташування може відрізнятися в деталях; обмірні плани — у пакеті для інвестора.", "التسميات باللغة الروسية من رسومات المصممة. قد يختلف التوزيع الحالي في التفاصيل؛ المخططات المقيسة ضمن حزمة المستثمر.", "标注为俄文，来自设计师图纸。目前的布置在细节上可能不同；实测图纸在投资者资料包中。", "ラベルはデザイナーの図面のロシア語表記です。現在のレイアウトは細部が異なる場合があります。実測図は投資家向け資料に含まれます。", "ป้ายกำกับเป็นภาษารัสเซียจากแบบของนักออกแบบ การจัดวางปัจจุบันอาจต่างไปในรายละเอียด แปลนที่วัดจริงอยู่ในชุดข้อมูลสำหรับนักลงทุน", "Légendes en russe, issues des dessins de la designer. L’aménagement actuel peut différer dans le détail ; les plans cotés sont dans le dossier investisseur.", "Beschriftungen auf Russisch, aus den Zeichnungen der Designerin. Die heutige Einrichtung kann im Detail abweichen; die vermessenen Pläne sind im Investorenpaket."),
]
T += [
("The building", "El edificio", "Здание", "Будівля", "المبنى", "建筑", "建物", "อาคาร", "Le bâtiment", "Das Gebäude"),
("Two floors, about 169 m²", "Dos plantas, unos 169 m²", "Два этажа, около 169 м²", "Два поверхи, близько 169 м²", "طابقان بمساحة 169 م² تقريبًا", "两层，约 169 平方米", "2フロア、約169m²", "สองชั้น พื้นที่ประมาณ 169 ตร.ม.", "Deux niveaux, environ 169 m²", "Zwei Etagen, rund 169 m²"),
("Street side", "Lado de la calle", "Со стороны улицы", "З боку вулиці", "جهة الشارع", "临街一侧", "通り側", "ฝั่งถนน", "Côté rue", "Straßenseite"),
("Ground floor · 79 m²", "Planta baja · 79 m²", "Первый этаж · 79 м²", "Перший поверх · 79 м²", "الطابق الأرضي · 79 م²", "一层 · 79 平方米", "1階 · 79m²", "ชั้นล่าง · 79 ตร.ม.", "Rez-de-chaussée · 79 m²", "Erdgeschoss · 79 m²"),
("Second floor · 90 m²", "Primera planta · 90 m²", "Второй этаж · 90 м²", "Другий поверх · 90 м²", "الطابق الثاني · 90 م²", "二层 · 90 平方米", "2階 · 90m²", "ชั้นสอง · 90 ตร.ม.", "Étage · 90 m²", "Obergeschoss · 90 m²"),
("Reception and lounge", "Recepción y lounge", "Ресепшен и лаунж", "Рецепція і лаунж", "الاستقبال والصالة", "前台与休息区", "受付とラウンジ", "แผนกต้อนรับและเลานจ์", "Accueil et salon", "Empfang und Lounge"),
("Treatment hall", "Sala de tratamientos", "Зал процедур", "Зала процедур", "قاعة العلاجات", "护理大厅", "トリートメントホール", "ห้องทรีตเมนต์", "Salle de soins", "Behandlungsraum"),
("Foyer, WCs, stairs", "Recibidor, aseos, escalera", "Холл, санузлы, лестница", "Хол, санвузли, сходи", "الردهة ودورات المياه والدرج", "门厅、卫生间、楼梯", "ホワイエ・トイレ・階段", "โถง ห้องน้ำ บันได", "Hall, sanitaires, escalier", "Foyer, WCs, Treppe"),
("Cosmetology room", "Cabina de cosmetología", "Кабинет косметолога", "Кабінет косметолога", "غرفة التجميل", "美容护理室", "コスメトロジールーム", "ห้องความงาม", "Cabine d’esthétique", "Kosmetikraum"),
("Head spa and massage zone", "Zona de head spa y masajes", "Зона head spa и массажа", "Зона head spa і масажу", "منطقة سبا الرأس والتدليك", "头部水疗与按摩区", "ヘッドスパ＆マッサージゾーン", "โซนเฮดสปาและนวด", "Espace head spa et massages", "Head-Spa- und Massagebereich"),
("Relax, stairs, technical", "Relax, escalera, técnico", "Релакс, лестница, техническое", "Релакс, сходи, технічне", "الاسترخاء والدرج والغرفة الفنية", "休息区、楼梯、设备间", "リラックス・階段・機械室", "พักผ่อน บันได ห้องเทคนิค", "Détente, escalier, local technique", "Ruhebereich, Treppe, Technik"),
("Schematic, not to scale. Green: treatment areas. Areas from the 2023 interior design project; measured plans are part of the investor pack.",
 "Esquema, sin escala. En verde, las zonas de tratamiento. Superficies del proyecto de interiorismo de 2023; los planos medidos se incluyen en el dossier para inversores.",
 "Схема, без масштаба. Зелёным — зоны процедур. Площади по дизайн-проекту 2023 года; обмерные планы входят в презентацию для инвесторов.",
 "Схема, без масштабу. Зеленим — зони процедур. Площі за дизайн-проєктом 2023 року; обмірні плани входять до презентації для інвесторів.",
 "مخطط توضيحي غير مطابق للمقياس. الأخضر: مناطق العلاجات. المساحات من مشروع التصميم الداخلي لعام 2023، والمخططات المقاسة ضمن ملف المستثمر.",
 "示意图，未按比例。绿色为护理区域。面积来自 2023 年室内设计方案；实测平面图包含在投资资料包中。",
 "概略図（縮尺なし）。緑はトリートメントエリア。面積は2023年のインテリア設計案によるもので、実測図面は投資家向け資料に含まれます。",
 "แผนผังโดยสังเขป ไม่ตามมาตราส่วน สีเขียวคือพื้นที่ทรีตเมนต์ พื้นที่อ้างอิงจากแบบตกแต่งภายในปี 2023 แบบวัดจริงอยู่ในเอกสารสำหรับนักลงทุน",
 "Schéma, sans échelle. En vert : les espaces de soins. Surfaces issues du projet d’aménagement intérieur de 2023 ; les plans cotés figurent dans le dossier investisseur.",
 "Schema, nicht maßstabsgetreu. Grün: Behandlungsbereiche. Flächen aus dem Innenarchitekturprojekt von 2023; die vermessenen Pläne sind Teil der Investorenunterlagen."),
]

# ---- price-first hero, "what you are buying", form amount banner (form itself untouched) ----
_old_htxt = body[body.index('    <div class="htxt">'):body.index('    <div class="fcard" id="tfl-form">')]
_new_htxt = ('    <div class="htxt">\n      <span class="eb hx" id="tfl-eb">Exclusive business investment · Bali</span>\n'
  '      <p class="price">$250,000 <span>USD</span></p>\n'
  '      <h1 id="tfl-h1">Acquire 49% of an established luxury spa in Ubud.</h1>\n'
  '      <ul class="hticks"><li>Fully operational business, open for about 3 years</li><li>Existing clientele and a professional team</li><li>169 m² across two floors</li><li>Monthly profit participation, subject to actual performance</li></ul>\n'
  '    </div>\n')
body = body.replace(_old_htxt, _new_htxt, 1)
_old_hmore = body[body.index('    <div class="hmore">'):body.index('  </div>\n</section>', body.index('    <div class="hmore">'))]
body = body.replace(_old_hmore, '    <div class="hmore">\n      <div class="acts"><a class="btn btn-l" href="#tfl-form" data-go="hero">Request the financial &amp; investment pack</a></div>\n      <small class="note">For business partners only. Not a spa booking, not a public offer.</small>\n    </div>\n', 1)
body = body.replace('      <h3>Request the Ubud investor pack</h3>\n      <p class="small">Terms, the next steps and a private call with the founders. About 1 minute. Confidential.</p>',
  '      <div class="famt"><span>Investment amount</span><b>$250,000 USD</b></div>\n      <h3>Request the financial &amp; investment pack</h3>\n      <p class="small">Historical financials, valuation, floor plans and a private call with the founders. About 1 minute. Confidential.</p>\n      <p class="fother">Different budget? Tell us in the form: we also have other spa projects in Bali.</p>', 1)
assert 'class="famt"' in body and 'class="price"' in body
body = body.replace('Get the Ubud investor pack', 'Request the financial &amp; investment pack')
# the facts strip repeated the hero: replace it with what the investor receives
_kn = body[body.index('<section class="kn">'):body.index('</section>', body.index('<section class="kn">')) + 10]
RCV = ('<section class="sec rcv" id="tfl-what">\n  <div class="c">\n    <span class="eb">What you are buying</span>\n    <h2>Everything you need to decide</h2>\n    <div class="rcvg">\n'
  '      <a class="rc" href="#tfl-bld"><span class="rt">On this page</span><h3>Real plan of both floors</h3><p>Every zone and its area, from the design project.</p><span class="rl">See the plan ↓</span></a>\n'
  '      <a class="rc" href="#tfl-gal"><span class="rt">On this page</span><h3>Real photos of the business</h3><p>The spa as it operates today, not renders.</p><span class="rl">See the photos ↓</span></a>\n'
  '      <a class="rc pk" href="#tfl-form" data-go="what_financials"><span class="rt">In the pack · under NDA</span><h3>Documented revenue and monthly net profit</h3><p>Historical figures backed by statements and tax filings.</p><span class="rl">Request the pack →</span></a>\n'
  '      <a class="rc pk" href="#tfl-form" data-go="what_valuation"><span class="rt">In the pack · under NDA</span><h3>Business valuation and price rationale</h3><p>How the $250,000 price for 49% is built.</p><span class="rl">Request the pack →</span></a>\n'
  '      <a class="rc pk" href="#tfl-form" data-go="what_compare"><span class="rt">In the pack · under NDA</span><h3>Buying in vs. opening a spa from scratch</h3><p>Cost, time to open and risk, side by side.</p><span class="rl">Request the pack →</span></a>\n'
  '    </div>\n  </div>\n</section>\n')
body = body.replace(_kn, RCV, 1)
assert 'tfl-what' in body and 'class="kn"' not in body
css5 = r"""
/* price-first hero */
#tfl .hero .eb.hx{display:block!important;color:#E2D3B5;margin-bottom:10px}
#tfl .hero .price,#tfl .hero .hgrid>:not(.fcard) p.price{font-family:Montserrat,Arial,sans-serif;font-weight:200;font-size:clamp(56px,7.4vw,112px)!important;line-height:1!important;max-width:none!important;letter-spacing:-.03em;color:#E9D3A0;margin:0 0 14px}
#tfl .hero .price span{font-size:.3em;font-weight:500;letter-spacing:.2em;margin-left:.4em;color:#E2D3B5;vertical-align:.9em}
#tfl .hero h1,#tfl[data-lang] .hero h1{font-size:clamp(26px,2.5vw,38px)!important;font-weight:300!important;line-height:1.25;letter-spacing:-.01em;max-width:24ch;margin:0 0 22px;color:#fff}
#tfl .hticks,#tfl .hero .hgrid>:not(.fcard) ul.hticks{list-style:none;padding:0;margin:0 0 8px;display:grid!important;gap:10px}
#tfl .hticks li{position:relative;padding-left:30px;color:rgba(255,255,255,.92);font-size:16px;line-height:1.5}
#tfl .hticks li:before{content:"";position:absolute;left:2px;top:7px;width:13px;height:7px;border-left:2px solid #E2D3B5;border-bottom:2px solid #E2D3B5;transform:rotate(-45deg)}
#tfl[dir="rtl"] .hticks li{padding-left:0;padding-right:30px}#tfl[dir="rtl"] .hticks li:before{left:auto;right:2px}
#tfl .famt{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:4px 12px;background:#1F3A2E;color:#fff;border-radius:16px;padding:14px 18px;margin:0 0 18px}
#tfl .famt span{font-size:11.5px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:#E2D3B5}
#tfl .famt b{font-family:Montserrat,Arial,sans-serif;font-size:24px;font-weight:400;white-space:nowrap}
#tfl .fother{font-size:13px;line-height:1.5;color:var(--muted);margin:-6px 0 16px}
/* what you are buying */
#tfl .rcvg{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:18px;margin-top:34px}
#tfl .rc{grid-column:span 3;display:flex;flex-direction:column;gap:10px;background:#fff;border-radius:26px;padding:28px 26px;box-shadow:0 14px 34px rgba(31,58,46,.07);color:var(--ink);transition:transform .2s}
#tfl .rc.pk{grid-column:span 2;background:#FBF8F2}
#tfl .rc:hover{transform:translateY(-2px)}
#tfl .rc .rt{font-size:11px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--gold2)}
#tfl .rc h3{font-size:22px!important;font-weight:400;line-height:1.3;margin:0}
#tfl .rc p{font-size:15px;margin:0}
#tfl .rc .rl{margin-top:auto;padding-top:6px;font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--forest)}
@media(max-width:900px){#tfl .rcvg{grid-template-columns:1fr;gap:12px}#tfl .rc,#tfl .rc.pk{grid-column:auto;padding:22px 20px}#tfl .hero .hmore .acts{display:none}#tfl .famt b{font-size:22px}}
"""
head = head.replace('</style>', css5 + '</style>', 1)
_RQ = ("Request the financial & investment pack", "Solicita el dossier financiero", "Запросить финансовую презентацию", "Запросити фінансову презентацію", "اطلب الملف المالي والاستثماري", "获取财务与投资资料", "財務・投資資料を請求", "ขอเอกสารการเงินและการลงทุน", "Recevoir le dossier financier", "Finanzunterlagen anfordern")
T += [_RQ,
("Exclusive business investment · Bali", "Inversión empresarial exclusiva · Bali", "Эксклюзивная инвестиция в бизнес · Бали", "Ексклюзивна інвестиція в бізнес · Балі", "استثمار تجاري حصري · بالي", "独家商业投资 · 巴厘岛", "限定ビジネス投資 · バリ", "การลงทุนธุรกิจพิเศษ · บาหลี", "Investissement d’entreprise exclusif · Bali", "Exklusive Unternehmensbeteiligung · Bali"),
("Acquire 49% of an established luxury spa in Ubud.", "Adquiere el 49% de un spa de lujo consolidado en Ubud.", "Приобретите 49% состоявшегося люксового SPA в Убуде.", "Придбайте 49% успішного люксового SPA в Убуді.", "استحوذ على 49% من سبا فاخر وراسخ في أوبود.", "收购乌布一家成熟高端水疗中心 49% 的股份。", "ウブドの実績ある高級スパの49%を取得。", "ถือหุ้น 49% ในสปาหรูที่มั่นคงในอูบุด", "Acquérez 49 % d’un spa de luxe établi à Ubud.", "Erwerben Sie 49 % eines etablierten Luxus-Spas in Ubud."),
("Fully operational business, open for about 3 years", "Negocio en pleno funcionamiento, abierto desde hace unos 3 años", "Полностью работающий бизнес, открыт около 3 лет", "Повністю діючий бізнес, відкритий близько 3 років", "نشاط يعمل بالكامل منذ نحو 3 سنوات", "全面运营中，已开业约 3 年", "営業中の事業、開業から約3年", "ธุรกิจที่เปิดดำเนินการเต็มรูปแบบมาประมาณ 3 ปี", "Entreprise pleinement opérationnelle, ouverte depuis environ 3 ans", "Voll laufendes Geschäft, seit rund 3 Jahren geöffnet"),
("Existing clientele and a professional team", "Clientela existente y equipo profesional", "Сложившаяся клиентская база и профессиональная команда", "Наявна клієнтська база та професійна команда", "قاعدة عملاء قائمة وفريق محترف", "现有客户群与专业团队", "既存の顧客基盤とプロのチーム", "มีฐานลูกค้าและทีมงานมืออาชีพอยู่แล้ว", "Clientèle existante et équipe professionnelle", "Bestehender Kundenstamm und professionelles Team"),
("169 m² across two floors", "169 m² en dos plantas", "169 м² на двух этажах", "169 м² на двох поверхах", "169 م² على طابقين", "两层共 169 平方米", "2フロアで169m²", "169 ตร.ม. สองชั้น", "169 m² sur deux niveaux", "169 m² auf zwei Etagen"),
("Monthly profit participation, subject to actual performance", "Participación mensual en el beneficio, según los resultados reales", "Ежемесячная доля прибыли — по фактическим результатам", "Щомісячна частка прибутку — за фактичними результатами", "مشاركة شهرية في الأرباح وفق الأداء الفعلي", "按实际经营业绩每月分享利润", "実績に応じた毎月の利益分配", "ส่วนแบ่งกำไรรายเดือนตามผลประกอบการจริง", "Participation mensuelle aux bénéfices, selon les résultats réels", "Monatliche Gewinnbeteiligung, abhängig vom tatsächlichen Ergebnis"),
("Investment amount", "Importe de la inversión", "Сумма инвестиции", "Сума інвестиції", "مبلغ الاستثمار", "投资金额", "投資額", "จำนวนเงินลงทุน", "Montant de l’investissement", "Investitionsbetrag"),
("Different budget? Tell us in the form: we also have other spa projects in Bali.", "¿Otro presupuesto? Indícalo en el formulario: tenemos otros proyectos de spa en Bali.", "Другой бюджет? Укажите его в форме: у нас есть и другие SPA-проекты на Бали.", "Інший бюджет? Вкажіть його у формі: у нас є й інші SPA-проєкти на Балі.", "ميزانية مختلفة؟ أخبرنا في النموذج: لدينا مشاريع سبا أخرى في بالي.", "预算不同？请在表单中注明：我们在巴厘岛还有其他水疗项目。", "ご予算が異なる場合はフォームでお知らせください。バリには他のスパ案件もあります。", "งบประมาณต่างออกไป? แจ้งในแบบฟอร์มได้ เรามีโครงการสปาอื่นในบาหลีด้วย", "Un autre budget ? Indiquez-le dans le formulaire : nous avons d’autres projets de spa à Bali.", "Anderes Budget? Geben Sie es im Formular an: Wir haben weitere Spa-Projekte auf Bali."),
("Historical financials, valuation, floor plans and a private call with the founders. About 1 minute. Confidential.", "Finanzas históricas, valoración, planos y una llamada privada con los fundadores. 1 minuto aprox. Confidencial.", "Историческая отчётность, оценка бизнеса, планы и личный звонок с основателями. Около 1 минуты. Конфиденциально.", "Історична звітність, оцінка бізнесу, плани та особистий дзвінок із засновниками. Близько 1 хвилини. Конфіденційно.", "البيانات المالية السابقة والتقييم والمخططات ومكالمة خاصة مع المؤسسين. دقيقة واحدة تقريبًا. بسرية تامة.", "历史财务、企业估值、平面图，以及与创始人的私人通话。约 1 分钟，严格保密。", "過去の財務、事業評価、図面、創業者との個別通話。約1分、秘密厳守。", "ข้อมูลการเงินย้อนหลัง การประเมินมูลค่า แผนผัง และการโทรส่วนตัวกับผู้ก่อตั้ง ใช้เวลาประมาณ 1 นาที เป็นความลับ", "Comptes historiques, valorisation, plans et appel privé avec les fondateurs. Environ 1 minute. Confidentiel.", "Historische Zahlen, Bewertung, Grundrisse und ein persönliches Gespräch mit den Gründern. Etwa 1 Minute. Vertraulich."),
("What you are buying", "Lo que compras", "Что вы покупаете", "Що ви купуєте", "ما الذي تشتريه", "您购买的是什么", "購入するもの", "สิ่งที่คุณซื้อ", "Ce que vous achetez", "Was Sie kaufen"),
("Everything you need to decide", "Todo lo que necesitas para decidir", "Всё, что нужно для решения", "Усе, що потрібно для рішення", "كل ما تحتاجه لاتخاذ القرار", "做决定所需的一切", "判断に必要なすべて", "ทุกอย่างที่คุณต้องใช้ในการตัดสินใจ", "Tout ce qu’il faut pour décider", "Alles, was Sie für Ihre Entscheidung brauchen"),
("On this page", "En esta página", "На этой странице", "На цій сторінці", "في هذه الصفحة", "本页可见", "このページで公開", "ดูได้ในหน้านี้", "Sur cette page", "Auf dieser Seite"),
("In the pack · under NDA", "En el dossier · bajo NDA", "В презентации · под NDA", "У презентації · під NDA", "في الملف · بموجب اتفاقية عدم الإفصاح", "资料包内 · 需签保密协议", "資料内 · NDA締結後", "อยู่ในเอกสาร · ภายใต้ NDA", "Dans le dossier · sous NDA", "In den Unterlagen · unter NDA"),
("Real plan of both floors", "Plano real de las dos plantas", "Реальный план обоих этажей", "Реальний план обох поверхів", "المخطط الفعلي للطابقين", "两层楼的真实平面图", "2フロアの実際の図面", "แผนผังจริงของทั้งสองชั้น", "Plan réel des deux niveaux", "Echter Grundriss beider Etagen"),
("Every zone and its area, from the design project.", "Cada zona y su superficie, según el proyecto de diseño.", "Каждая зона и её площадь — по дизайн-проекту.", "Кожна зона та її площа — за дизайн-проєктом.", "كل منطقة ومساحتها وفق مشروع التصميم.", "每个区域及其面积，来自设计方案。", "各ゾーンと面積（設計案より）。", "ทุกโซนและพื้นที่ จากแบบการออกแบบ", "Chaque espace et sa surface, d’après le projet.", "Jeder Bereich mit Fläche, aus dem Designprojekt."),
("See the plan ↓", "Ver el plano ↓", "Смотреть план ↓", "Дивитися план ↓", "عرض المخطط ↓", "查看平面图 ↓", "図面を見る ↓", "ดูแผนผัง ↓", "Voir le plan ↓", "Grundriss ansehen ↓"),
("Real photos of the business", "Fotos reales del negocio", "Реальные фото бизнеса", "Реальні фото бізнесу", "صور حقيقية للنشاط", "业务实拍照片", "事業の実際の写真", "ภาพถ่ายจริงของธุรกิจ", "Photos réelles de l’établissement", "Echte Fotos des Betriebs"),
("The spa as it operates today, not renders.", "El spa tal como funciona hoy, no renders.", "SPA таким, какой он сегодня, — не рендеры.", "SPA таким, яким він є сьогодні, — не рендери.", "السبا كما يعمل اليوم، وليست صورًا تخيلية.", "水疗中心今日实景，而非效果图。", "現在営業中のスパの姿。CGではありません。", "สปาที่เปิดดำเนินการจริงวันนี้ ไม่ใช่ภาพจำลอง", "Le spa tel qu’il fonctionne aujourd’hui, pas des rendus.", "Das Spa im heutigen Betrieb, keine Renderings."),
("See the photos ↓", "Ver las fotos ↓", "Смотреть фото ↓", "Дивитися фото ↓", "عرض الصور ↓", "查看照片 ↓", "写真を見る ↓", "ดูภาพ ↓", "Voir les photos ↓", "Fotos ansehen ↓"),
("Documented revenue and monthly net profit", "Facturación y beneficio neto mensual documentados", "Подтверждённая выручка и чистая прибыль по месяцам", "Підтверджена виручка та чистий прибуток за місяцями", "إيرادات وصافي ربح شهري موثّقان", "有据可查的营收与月度净利润", "裏付けのある売上と月次純利益", "รายได้และกำไรสุทธิรายเดือนที่มีเอกสารยืนยัน", "Chiffre d’affaires et bénéfice net mensuel documentés", "Belegter Umsatz und monatlicher Nettogewinn"),
("Historical figures backed by statements and tax filings.", "Cifras históricas respaldadas por estados financieros y declaraciones fiscales.", "Исторические данные, подтверждённые отчётностью и налоговыми декларациями.", "Історичні дані, підтверджені звітністю та податковими деклараціями.", "أرقام تاريخية مدعومة بالقوائم المالية والإقرارات الضريبية.", "历史数据，有财务报表和纳税申报支持。", "決算書と納税申告で裏付けられた過去の実績。", "ตัวเลขย้อนหลังที่มีงบการเงินและแบบยื่นภาษียืนยัน", "Chiffres historiques étayés par les comptes et déclarations fiscales.", "Historische Zahlen, belegt durch Abschlüsse und Steuererklärungen."),
("Request the pack →", "Pedir el dossier →", "Запросить презентацию →", "Запросити презентацію →", "اطلب الملف ←", "索取资料 →", "資料を請求 →", "ขอเอกสาร →", "Demander le dossier →", "Unterlagen anfordern →"),
("Business valuation and price rationale", "Valoración del negocio y justificación del precio", "Оценка бизнеса и обоснование цены", "Оцінка бізнесу та обґрунтування ціни", "تقييم النشاط ومبررات السعر", "企业估值与定价依据", "事業評価と価格の根拠", "การประเมินมูลค่าธุรกิจและเหตุผลของราคา", "Valorisation de l’entreprise et justification du prix", "Unternehmensbewertung und Preisbegründung"),
("How the $250,000 price for 49% is built.", "Cómo se calcula el precio de $250,000 por el 49%.", "Как сложилась цена $250 000 за 49%.", "Як сформована ціна $250 000 за 49%.", "كيف تم تحديد سعر 250,000 دولار مقابل 49%.", "49% 股份 25 万美元的定价依据。", "49%で$250,000という価格の算定方法。", "ราคา $250,000 สำหรับหุ้น 49% คำนวณมาอย่างไร", "Comment est construit le prix de 250 000 $ pour 49 %.", "Wie sich der Preis von 250.000 $ für 49 % ergibt."),
("Buying in vs. opening a spa from scratch", "Entrar en un spa en marcha vs. abrir uno desde cero", "Доля в работающем SPA или открытие с нуля", "Частка в діючому SPA чи відкриття з нуля", "الدخول في سبا قائم مقابل افتتاح سبا من الصفر", "入股现有水疗中心 vs 从零开店", "既存スパへの出資 vs ゼロからの開業", "ร่วมลงทุนในสปาที่เปิดแล้ว เทียบกับเปิดใหม่จากศูนย์", "Entrer dans un spa existant ou en ouvrir un de zéro", "Einstieg in ein laufendes Spa vs. Neueröffnung"),
("Cost, time to open and risk, side by side.", "Coste, tiempo de apertura y riesgo, comparados.", "Стоимость, срок запуска и риски — рядом.", "Вартість, термін запуску та ризики — поруч.", "التكلفة ومدة الافتتاح والمخاطر جنبًا إلى جنب.", "成本、开业周期与风险并列对比。", "費用・開業までの期間・リスクを比較。", "เปรียบเทียบต้นทุน ระยะเวลาเปิด และความเสี่ยง", "Coût, délai d’ouverture et risques, côte à côte.", "Kosten, Zeit bis zur Eröffnung und Risiko im Vergleich."),
]
T += [("Message us on Telegram", "O escríbenos por Telegram", "Или напишите в Telegram", "Або напишіть у Telegram", "أو راسلنا عبر تيليغرام", "或通过 Telegram 联系", "Telegramで連絡する", "หรือทักเราทาง Telegram", "Ou écrivez-nous sur Telegram", "Oder per Telegram")]
T += [("Include your country code", "Incluye el prefijo de tu país", "Укажите код страны", "Вкажіть код країни", "أضف رمز الدولة", "请填写国家区号", "国番号を含めてください", "ใส่รหัสประเทศ", "Indiquez l’indicatif du pays", "Mit Ländervorwahl")]

# ---- visual polish (Dec 2026): header phone on one line, hero CTA under the ticks, readable story text on mobile ----
css6 = r"""
#tfl .topr .tl{white-space:nowrap}
@media(min-width:901px){#tfl .hero .hgrid{grid-template-rows:auto 1fr!important}#tfl .hero .hgrid>.hmore{align-self:start!important;margin-top:30px}}
@media(max-width:900px){
#tfl .story .stick:after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;background:linear-gradient(180deg,rgba(13,21,17,.15) 0%,rgba(13,21,17,.45) 35%,rgba(13,21,17,.9) 100%)}
#tfl .story .scopy{z-index:2}
#tfl .story .scopy h2,#tfl .story .scopy p,#tfl .story .scopy .eb{text-shadow:0 2px 16px rgba(0,0,0,.6)}
}
"""
head = head.replace('</style>', css6 + '</style>', 1)
