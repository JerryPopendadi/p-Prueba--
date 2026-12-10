/* THE FACES PARTNERS · Ubud landings v2 · language, simulator + charts, lead form (Forminator 703 or prepared message), tracking, UX.
   Events go to window.dataLayer: cta_click · simulator_use · lead_start · lead_submit · call_booked (see ANUNCIOS.md).
   In the WordPress plugin, settings arrive in window.TFUL_CFG. */
(function () {
  'use strict';
  document.documentElement.classList.add('tful-js');
  var CFG = {
    email: 'info@thefacespeace.com',
    whatsapp: '6282147087927',
    leadMode: 'prepare',          // 'forminator' = use Forminator form 703 (WordPress); 'prepare' = message for e-mail / WhatsApp / copy
    forminatorId: 703,
    hidden: { lead_id: 'hidden-1', language: 'hidden-2', placement: 'hidden-3', utm_source: 'hidden-4', utm_medium: 'hidden-5', utm_campaign: 'hidden-6', gclid: 'hidden-7', page: 'hidden-8' },
    adsSendTo: '',                // Google Ads conversion label, only if the site does not already send it
    calendarUrl: '',
    leadEndpoint: ''
  };
  var ext = window.TFUL_CFG || {};
  for (var k0 in ext) if (ext[k0] !== '' && ext[k0] != null) CFG[k0] = ext[k0];
  var root = document.getElementById('tful');
  if (!root) return;
  var page = root.getAttribute('data-page') || '';
  var dl = window.dataLayer = window.dataLayer || [];
  function $(s, c) { return (c || root).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || root).querySelectorAll(s)); }

  /* ---------- UTMs ---------- */
  var utm = {};
  try { utm = JSON.parse(sessionStorage.getItem('tf_utm') || '{}'); } catch (e) {}
  var qs = new URLSearchParams(location.search);
  ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'fbclid'].forEach(function (k) { if (qs.get(k)) utm[k] = qs.get(k); });
  try { sessionStorage.setItem('tf_utm', JSON.stringify(utm)); } catch (e) {}
  var lang = 'en';
  function track(ev, extra) {
    var o = { event: ev, landing: page, lang: lang };
    for (var k in utm) o[k] = utm[k];
    for (var j in (extra || {})) o[j] = extra[j];
    dl.push(o);
  }

  /* ---------- language: one page per language; the selector navigates ---------- */
  lang = root.getAttribute('data-lang') || 'en';
  var sel = $('select[data-langsel]');
  function go(url) { location.href = url + (location.search ? location.search.replace(/([?&])lang=[^&]*&?/, '$1').replace(/[?&]$/, '') : '') + location.hash; }
  if (sel) sel.addEventListener('change', function () { try { sessionStorage.setItem('tf_lang_set', '1'); } catch (e) {} go(sel.value); });
  (function auto() {   // first visit without an explicit language: follow the device language once
    try { if (sessionStorage.getItem('tf_lang_set') || lang !== 'en' || qs.get('lang') || !sel) return; sessionStorage.setItem('tf_lang_set', '1'); } catch (e) { return; }
    var dev = (navigator.language || 'en').slice(0, 2).toLowerCase();
    var o = sel.querySelector('option[data-l="' + dev + '"]');
    if (dev !== 'en' && o) location.replace(o.value + location.search + location.hash);
  })();

  /* ---------- numbers and messages (10 languages) ---------- */
  var LOC = { en: 'en-US', es: 'es-ES', ru: 'ru-RU', uk: 'uk-UA', ar: 'ar-AE-u-nu-latn', zh: 'zh-CN', ja: 'ja-JP', th: 'th-TH', fr: 'fr-FR', de: 'de-DE' };
  var PRE = { en: 1, zh: 1, ja: 1, th: 1 };   // 'USD 1,000' vs '1 000 USD'
  function nf(d) { return new Intl.NumberFormat(LOC[lang] || 'en-US', { maximumFractionDigits: d || 0, minimumFractionDigits: d || 0, useGrouping: 'always' }); }
  function usd(v) { return PRE[lang] ? 'USD ' + nf().format(Math.round(v)) : nf().format(Math.round(v)) + ' USD'; }
  function usdK(v) { var a = Math.abs(v), s = v < 0 ? '−' : ''; var n = a >= 1000 ? nf(1).format(a / 1000).replace(/[.,]0$/, '') + 'k' : nf().format(a); return s + (PRE[lang] ? '$' + n : n + ' $'); }
  function idrM(v) { return lang === 'ru' ? nf(1).format(v) + ' млн IDR' : lang === 'uk' ? nf(1).format(v) + ' млн IDR' : 'IDR ' + nf(1).format(v) + ' M'; }
  function num(el) { if (!el) return 0; var v = parseFloat(String(el.value).replace(/\s/g, '').replace(',', '.')); return isFinite(v) ? v : 0; }
  var T = {
    noCalc: { en: 'No calculation', es: 'Sin cálculo', ru: 'Без расчёта', uk: 'Без розрахунку', ar: 'لا يوجد حساب', zh: '无法计算', ja: '計算不可', th: 'ไม่มีการคำนวณ', fr: 'Pas de calcul', de: 'Keine Berechnung' },
    years: { en: ' years', es: ' años', ru: ' г.', uk: ' р.', ar: ' سنوات', zh: ' 年', ja: '年', th: ' ปี', fr: ' ans', de: ' Jahre' },
    perMonth: { en: '/ month', es: '/ mes', ru: '/ мес.', uk: '/ міс.', ar: '/ شهر', zh: '/ 月', ja: '/ 月', th: '/ เดือน', fr: '/ mois', de: '/ Monat' },
    rev: { en: 'Revenue', es: 'Ventas', ru: 'Выручка', uk: 'Виручка', ar: 'الإيرادات', zh: '营业额', ja: '売上', th: 'ยอดขาย', fr: 'CA', de: 'Umsatz' },
    costs: { en: 'Costs', es: 'Costes', ru: 'Расходы', uk: 'Витрати', ar: 'التكاليف', zh: '成本', ja: '費用', th: 'ต้นทุน', fr: 'Coûts', de: 'Kosten' },
    dist: { en: 'Distributable', es: 'Repartible', ru: 'Распределяемая', uk: 'Розподільний', ar: 'قابل للتوزيع', zh: '可分配', ja: '分配可能', th: 'จ่ายได้', fr: 'Distribuable', de: 'Ausschüttbar' },
    keep: { en: 'Reserves', es: 'Reservas', ru: 'Резервы', uk: 'Резерви', ar: 'احتياطيات', zh: '储备', ja: '留保', th: 'เงินสำรอง', fr: 'Réserves', de: 'Rücklagen' },
    others: { en: 'Other owners', es: 'Otros socios', ru: 'Др. владельцы', uk: 'Ін. власники', ar: 'مالكون آخرون', zh: '其他股东', ja: '他の株主', th: 'ผู้ถือหุ้นอื่น', fr: 'Autres associés', de: 'Andere Eigner' },
    partner: { en: 'Partner', es: 'Socio', ru: 'Партнёр', uk: 'Партнер', ar: 'الشريك', zh: '合伙人', ja: 'パートナー', th: 'หุ้นส่วน', fr: 'Associé', de: 'Partner' },
    avg: { en: 'average', es: 'media', ru: 'среднее', uk: 'середнє', ar: 'المتوسط', zh: '平均', ja: '平均', th: 'เฉลี่ย', fr: 'moyenne', de: 'Durchschnitt' },
    stress: { en: 'Stress: loss → payout 0', es: 'Estrés: pérdida → pago 0', ru: 'Стресс: убыток → выплата 0', uk: 'Стрес: збиток → виплата 0', ar: 'ضغط: خسارة ← دفعة 0', zh: '压力：亏损 → 付款 0', ja: 'ストレス：赤字 → 支払い0', th: 'วิกฤต: ขาดทุน → จ่าย 0', fr: 'Stress : perte → paiement 0', de: 'Stress: Verlust → Zahlung 0' },
    months: { en: 'JFMAMJJASOND', es: 'EFMAMJJASOND', ru: 'ЯФМАМИИАСОНД', uk: 'СЛБКТЧЛСВЖЛГ', fr: 'JFMAMJJASOND', de: 'JFMAMJJASOND' },
    err: { en: 'Please add your name and a valid e-mail.', es: 'Escribe tu nombre y un e-mail válido.', ru: 'Укажите имя и корректный e-mail.', uk: 'Вкажіть ім’я та коректний e-mail.', ar: 'يرجى إدخال الاسم وبريد إلكتروني صحيح.', zh: '请填写姓名和有效的电子邮箱。', ja: 'お名前と有効なメールアドレスを入力してください。', th: 'กรุณากรอกชื่อและอีเมลที่ถูกต้อง', fr: 'Indiquez votre nom et un e-mail valide.', de: 'Bitte Namen und eine gültige E-Mail angeben.' },
    ready: { en: 'Your message is ready but has not been sent yet. Choose how to send it:', es: 'Tu mensaje está listo, pero aún no se ha enviado. Elige cómo enviarlo:', ru: 'Сообщение готово, но ещё не отправлено. Выберите, как его отправить:', uk: 'Повідомлення готове, але ще не надіслане. Оберіть, як його надіслати:', ar: 'رسالتك جاهزة لكنها لم تُرسل بعد. اختر طريقة الإرسال:', zh: '消息已准备好，但尚未发送。请选择发送方式：', ja: 'メッセージの準備ができましたが、まだ送信されていません。送信方法を選んでください：', th: 'ข้อความพร้อมแล้วแต่ยังไม่ได้ส่ง เลือกวิธีส่ง:', fr: 'Votre message est prêt mais n’a pas encore été envoyé. Choisissez comment l’envoyer :', de: 'Ihre Nachricht ist fertig, aber noch nicht gesendet. Wählen Sie, wie Sie sie senden:' },
    thanks: { en: 'Thank you. Your request has been received. We reply personally, usually within 24 hours.', es: 'Gracias. Hemos recibido tu solicitud. Respondemos personalmente, normalmente en menos de 24 horas.', ru: 'Спасибо! Запрос получен. Мы ответим лично, обычно в течение 24 часов.', uk: 'Дякуємо! Запит отримано. Ми відповімо особисто, зазвичай протягом 24 годин.', ar: 'شكراً لك. تم استلام طلبك. نرد شخصياً عادة خلال 24 ساعة.', zh: '谢谢！我们已收到您的请求，通常会在 24 小时内亲自回复。', ja: 'ありがとうございます。リクエストを受け付けました。通常24時間以内に担当者がご返信します。', th: 'ขอบคุณ เราได้รับคำขอของคุณแล้ว เจ้าหน้าที่จะตอบกลับ โดยปกติภายใน 24 ชั่วโมง', fr: 'Merci. Votre demande a bien été reçue. Nous répondons personnellement, généralement sous 24 heures.', de: 'Danke. Ihre Anfrage ist eingegangen. Wir antworten persönlich, meist innerhalb von 24 Stunden.' },
    copied: { en: 'Copied', es: 'Copiado', ru: 'Скопировано', uk: 'Скопійовано', ar: 'تم النسخ', zh: '已复制', ja: 'コピーしました', th: 'คัดลอกแล้ว', fr: 'Copié', de: 'Kopiert' },
    linkCopied: { en: 'Link copied', es: 'Enlace copiado', ru: 'Ссылка скопирована', uk: 'Посилання скопійовано', ar: 'تم نسخ الرابط', zh: '链接已复制', ja: 'リンクをコピーしました', th: 'คัดลอกลิงก์แล้ว', fr: 'Lien copié', de: 'Link kopiert' },
    callMsg: { en: 'Hello, I would like to book a private call about THE FACES Ubud.', es: 'Hola, me gustaría reservar una llamada privada sobre THE FACES Ubud.', ru: 'Здравствуйте! Хочу записаться на звонок по THE FACES Ubud.', uk: 'Вітаю! Хочу записатися на дзвінок щодо THE FACES Ubud.', ar: 'مرحباً، أود حجز مكالمة خاصة بشأن THE FACES Ubud.', zh: '您好，我想预约关于 THE FACES Ubud 的私人通话。', ja: 'こんにちは。THE FACES Ubud について個別通話を予約したいです。', th: 'สวัสดีค่ะ/ครับ ต้องการนัดโทรคุยเรื่อง THE FACES Ubud', fr: 'Bonjour, je souhaite réserver un appel privé au sujet de THE FACES Ubud.', de: 'Hallo, ich möchte ein privates Gespräch zu THE FACES Ubud buchen.' },
    lName: { en: 'Name', es: 'Nombre', ru: 'Имя', uk: 'Ім’я', ar: 'الاسم', zh: '姓名', ja: 'お名前', th: 'ชื่อ', fr: 'Nom', de: 'Name' },
    lHorizon: { en: 'Horizon', es: 'Horizonte', ru: 'Горизонт', uk: 'Горизонт', ar: 'الأفق', zh: '期限', ja: '時期', th: 'ระยะเวลา', fr: 'Horizon', de: 'Horizont' },
    lQuestion: { en: 'Question', es: 'Pregunta', ru: 'Вопрос', uk: 'Питання', ar: 'سؤال', zh: '问题', ja: '質問', th: 'คำถาม', fr: 'Question', de: 'Frage' },
    lSubject: { en: 'Enquiry: THE FACES Ubud — ', es: 'Solicitud: THE FACES Ubud — ', ru: 'Запрос: THE FACES Ubud — ', uk: 'Запит: THE FACES Ubud — ', ar: 'طلب: THE FACES Ubud — ', zh: '咨询：THE FACES Ubud — ', ja: 'お問い合わせ：THE FACES Ubud — ', th: 'สอบถาม: THE FACES Ubud — ', fr: 'Demande : THE FACES Ubud — ', de: 'Anfrage: THE FACES Ubud — ' }
  };
  function tx(k) { return T[k][lang] || T[k].en; }
  function payout(p, ratio, right) { return Math.max(0, p * ratio * right); }
  function payback(price, annual) { return annual > 0 ? nf(1).format(price / annual) + tx('years') : tx('noCalc'); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ---------- charts (SVG) ---------- */
  var C = { forest: '#263A30', forest2: '#405B4A', gold: '#B29A70', gold2: '#8C744A', line: '#DDDCD5', muted: '#5F665F', paper: '#F1EEE6', risk: '#9B3B2E' };
  function bridge(svg, R, m, ratio, right) {
    // waterfall: revenue → costs → distributable → reserves → other owners → partner
    var D = R * m, keep = D * (1 - ratio), out = D * ratio, P = out * right, oth = out - P;
    var steps = [
      { l: tx('rev'), v: R, base: 0, c: C.forest2 },
      { l: tx('costs'), v: R - D, base: D, c: C.line },
      { l: tx('dist'), v: D, base: 0, c: C.forest },
      { l: tx('keep'), v: keep, base: D - keep, c: C.line },
      { l: tx('others'), v: oth, base: P, c: C.line },
      { l: tx('partner'), v: P, base: 0, c: C.gold }
    ];
    var W = 640, H = 300, top = 26, bot = 46, n = steps.length, gw = W / n, bw = gw * 0.56, max = R || 1, sc = (H - top - bot) / max, s = '';
    s += '<line x1="0" x2="' + W + '" y1="' + (H - bot) + '" y2="' + (H - bot) + '" stroke="' + C.line + '"/>';
    steps.forEach(function (st, i) {
      var x = i * gw + (gw - bw) / 2, h = Math.max(1, st.v * sc), y = H - bot - (st.base + st.v) * sc;
      s += '<rect class="b" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + bw.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + st.c + '"' + (st.c === C.line ? ' stroke="#c9c7be" stroke-dasharray="3 3"' : '') + '/>';
      s += '<text x="' + (x + bw / 2) + '" y="' + (y - 8) + '" text-anchor="middle" font-size="13" font-weight="600" fill="' + (i === n - 1 ? C.gold2 : '#1C241F') + '">' + esc(usdK(i === 1 || i === 3 || i === 4 ? -st.v : st.v)) + '</text>';
      s += '<text x="' + (x + bw / 2) + '" y="' + (H - bot + 20) + '" text-anchor="middle" font-size="12" fill="' + C.muted + '">' + esc(st.l) + '</text>';
      if (i < n - 1) { var nx = (i + 1) * gw + (gw - bw) / 2, ly = H - bot - (i === 0 ? D : i === 1 ? D : i === 2 ? D - keep : i === 3 ? out : P) * sc; s += '<line x1="' + (x + bw) + '" x2="' + nx + '" y1="' + ly + '" y2="' + ly + '" stroke="#b9b7ae" stroke-dasharray="2 3"/>'; }
    });
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    svg.innerHTML = s;
  }
  function months(svg, vals, stress) {
    var W = 640, H = 260, top = 24, bot = 34, left = 6, n = vals.length, gw = (W - left) / n, bw = gw * 0.62;
    var max = Math.max(15000, Math.max.apply(null, vals)) * 1.1, sc = (H - top - bot) / max, s = '';
    var avg = vals.reduce(function (a, b) { return a + b; }, 0) / n;
    [0.25, 0.5, 0.75, 1].forEach(function (f) { var y = H - bot - max * f * sc; s += '<line x1="0" x2="' + W + '" y1="' + y + '" y2="' + y + '" stroke="#ecebe6"/>'; });
    var mn = T.months[lang] ? T.months[lang].split('') : ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12'];
    vals.forEach(function (v, i) {
      var h = Math.max(stress ? 2 : 1, v * sc), x = left + i * gw + (gw - bw) / 2, y = H - bot - h;
      s += '<rect class="b" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + bw.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + (stress ? C.risk : v >= 15000 ? C.gold : v >= 12500 ? C.forest : C.forest2) + '"/>';
      s += '<text x="' + (x + bw / 2) + '" y="' + (H - 12) + '" text-anchor="middle" font-size="11" fill="' + C.muted + '">' + mn[i] + '</text>';
    });
    var ay = H - bot - avg * sc;
    s += '<line x1="0" x2="' + W + '" y1="' + ay + '" y2="' + ay + '" stroke="' + C.gold2 + '" stroke-dasharray="5 4"/>';
    s += '<text x="' + (W - 4) + '" y="' + (ay - 6) + '" text-anchor="end" font-size="12" font-weight="600" fill="' + C.gold2 + '">' + esc(tx('avg') + ' ' + usdK(avg)) + '</text>';
    if (stress) s += '<text x="' + W / 2 + '" y="' + (H / 2) + '" text-anchor="middle" font-size="15" font-weight="600" fill="' + C.risk + '">' + esc(tx('stress')) + '</text>';
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    svg.innerHTML = s;
  }

  /* ---------- simulator ---------- */
  function calc(sim) {
    var g = function (n) { return sim.querySelector('[data-in="' + n + '"]'); };
    var right = num(g('right')) / 100, ratio = num(g('ratio')) / 100, margin = num(g('margin')) / 100, fx = num(g('fx')), price = num(g('price'));
    $$('[data-out="ratio"]', sim).forEach(function (e) { e.textContent = Math.round(ratio * 100) + '%'; });
    $$('[data-out="right"]', sim).forEach(function (e) { e.textContent = Math.round(right * 100) + '%'; });
    $$('[data-out="margin"]', sim).forEach(function (e) { e.textContent = Math.round(margin * 100) + '%'; });
    $$('[data-scen]', sim).forEach(function (c) {
      var p = num(c.querySelector('[data-in="profit"]'));
      var m = payout(p, ratio, right), a = m * 12;
      c.querySelector('[data-out="m"]').textContent = usd(m);
      c.querySelector('[data-out="a"]').textContent = usd(a);
      c.querySelector('[data-out="pb"]').textContent = payback(price, a);
      c.querySelector('[data-out="s50"]').textContent = usd(payout(p, 0.8, 0.49));
      var bar = c.querySelector('.bar i'); if (bar) bar.style.width = (p > 0 ? Math.min(100, m / p * 100) : 0) + '%';
      var bl = c.querySelector('[data-out="share"]'); if (bl) bl.textContent = (p > 0 ? Math.round(m / p * 100) : 0) + '%';
    });
    var sel = null;
    $$('[data-target]', sim).forEach(function (r) {
      var t = num(r.querySelector('[data-in="target"]'));
      var dist = ratio * right > 0 ? t / (ratio * right) : 0, rev = margin > 0 ? dist / margin : 0;
      r.querySelector('[data-out="dist"]').textContent = usd(dist);
      r.querySelector('[data-out="revusd"]').textContent = usd(rev);
      r.querySelector('[data-out="revidr"]').textContent = idrM(rev * fx / 1e6);
      if (r.classList.contains('sel')) sel = rev;
    });
    var bsvg = sim.querySelector('svg[data-chart="bridge"]');
    if (bsvg && sel !== null) bridge(bsvg, sel, margin, ratio, right);
    var rows = $$('[data-month]', sim);
    if (rows.length) {
      var tot = 0, revTot = 0, vals = [];
      rows.forEach(function (r) {
        var t = Math.max(0, num(r.querySelector('input')));
        var dist = ratio * right > 0 ? t / (ratio * right) : 0, rev = margin > 0 ? dist / margin : 0;
        r.querySelector('[data-out="dist"]').textContent = usd(dist);
        r.querySelector('[data-out="revidr"]').textContent = idrM(rev * fx / 1e6);
        tot += t; revTot += rev; vals.push(t);
      });
      $('[data-out="ytotal"]', sim).textContent = usd(tot);
      $('[data-out="ypb"]', sim).textContent = payback(price, tot);
      $('[data-out="yrev"]', sim).textContent = idrM(revTot * fx / 1e6 / 12) + ' ' + tx('perMonth');
      var msvg = sim.querySelector('svg[data-chart="months"]');
      if (msvg) months(msvg, vals, !sim.querySelector('[data-stress]').hidden);
    }
    $$('[data-out="price"]', sim).forEach(function (e) { e.textContent = usd(price); });
  }
  function calcAll() { $$('[data-sim]').forEach(calc); }

  var PRESETS = { mixed: [7500, 7500, 12500, 12500, 12500, 12500, 12500, 12500, 15000, 15000, 15000, 15000], p6: Array(12).fill(7500), p8: Array(12).fill(12500), p10: Array(12).fill(15000), stress: Array(12).fill(0) };
  $$('[data-sim]').forEach(function (sim) {
    var used = false;
    function use() { if (!used) { used = true; track('thefaces_simulator_use'); } }
    sim.addEventListener('input', function (e) {
      use();
      var t = e.target;
      if (t.dataset.sync) { var o = sim.querySelector('[data-in="' + t.dataset.sync + '"]'); if (o) o.value = t.value; }
      else if (t.dataset.in) { var r = sim.querySelector('[data-sync="' + t.dataset.in + '"]'); if (r) r.value = t.value; }
      if (t.closest('[data-month]')) { $$('.presets button', sim).forEach(function (b) { b.classList.remove('on'); }); var st = sim.querySelector('[data-stress]'); if (st) st.hidden = true; }
      calc(sim);
    });
    sim.addEventListener('change', function () { calc(sim); });
    $$('.tabs button', sim).forEach(function (b) {
      b.addEventListener('click', function () {
        $$('.tabs button', sim).forEach(function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
        $$('.pane[role=tabpanel]', sim).forEach(function (p) { p.hidden = p.id !== b.getAttribute('aria-controls'); });
        use(); calc(sim);
      });
    });
    $$('tr[data-target]', sim).forEach(function (tr) {
      tr.addEventListener('click', function (e) { if (e.target.tagName === 'INPUT') return; $$('tr[data-target]', sim).forEach(function (x) { x.classList.toggle('sel', x === tr); }); calc(sim); });
      tr.querySelector('input').addEventListener('focus', function () { $$('tr[data-target]', sim).forEach(function (x) { x.classList.toggle('sel', x === tr); }); calc(sim); });
    });
    $$('.presets button', sim).forEach(function (b) {
      b.addEventListener('click', function () {
        var v = PRESETS[b.dataset.preset];
        $$('[data-month] input', sim).forEach(function (i, k) { i.value = v[k]; });
        $$('.presets button', sim).forEach(function (x) { x.classList.toggle('on', x === b); });
        var st = sim.querySelector('[data-stress]'); if (st) st.hidden = b.dataset.preset !== 'stress';
        use(); calc(sim);
      });
    });
  });

  /* ---------- CTAs and call ---------- */
  // ---- simple one-slider calculator
  $$('.ez[data-ez]').forEach(function (box) {
    var r = box.querySelector('.ez-r'), price = +box.getAttribute('data-price') || 250000, sh = +box.getAttribute('data-share') || 0.5, used = false;
    function set(k, v) { var e = box.querySelector('[data-ez="' + k + '"]'); if (e) e.textContent = v; }
    function upd() {
      var p = num(r), m = p * sh, y = m * 12, pb = y > 0 ? price / y : 0;
      set('profit', usd(p)); set('month', usd(m)); set('year', usd(y));
      set('pb', pb > 0 ? (pb > 99 ? '99+' : nf(1).format(pb)) : '—');
      var f = box.querySelector('[data-ez="fill"]'); if (f) f.style.width = (pb > 0 ? Math.min(100, pb * 10) : 100) + '%';
      box.classList.toggle('ez-ok', pb > 0 ? pb <= 3.05 : false);
      r.style.setProperty('--v', (p / (+r.max || 30000) * 100) + '%');
      set('need', usd(Math.ceil(price / 3 / 12 / sh / 100) * 100));
    }
    r.addEventListener('input', function () { if (!used) { used = true; track('thefaces_simulator_use'); } upd(); });
    upd();
  });
  function waLink(text) { return 'https://wa.me/' + CFG.whatsapp + '?text=' + encodeURIComponent(text); }
  var WAMSG = {"en": "Hello THE FACES, I am interested in the 49% stake in THE FACES Ubud for USD 250,000. Please send me the financial and investment pack.", "es": "Hola THE FACES, me interesa la participación del 49% en THE FACES Ubud por 250.000 USD. Por favor, enviadme el dossier financiero y de inversión.", "ru": "Здравствуйте, THE FACES! Меня интересует доля 49% в THE FACES Ubud за 250 000 USD. Пришлите, пожалуйста, финансовую презентацию.", "uk": "Вітаю, THE FACES! Мене цікавить частка 49% у THE FACES Ubud за 250 000 USD. Надішліть, будь ласка, фінансову презентацію.", "ar": "مرحباً THE FACES، أنا مهتم بحصة 49٪ في THE FACES Ubud مقابل 250,000 دولار أمريكي. أرجو إرسال الملف المالي والاستثماري.", "zh": "您好 THE FACES，我对以 250,000 美元收购 THE FACES Ubud 49% 股份感兴趣，请发送财务与投资资料。", "ja": "THE FACES 様、THE FACES Ubud の49%持分（250,000 USD）に関心があります。財務・投資資料をお送りください。", "th": "สวัสดี THE FACES ฉันสนใจหุ้น 49% ใน THE FACES Ubud ราคา 250,000 USD กรุณาส่งข้อมูลการเงินและการลงทุนให้ด้วย", "fr": "Bonjour THE FACES, je suis intéressé(e) par la participation de 49 % dans THE FACES Ubud pour 250 000 USD. Merci de m'envoyer le dossier financier.", "de": "Hallo THE FACES, ich interessiere mich für die 49-%-Beteiligung an THE FACES Ubud für 250.000 USD. Bitte senden Sie mir das Finanz- und Investorenpaket."};
  $$('[data-wa]').forEach(function (a) { a.href = waLink((WAMSG[lang] || WAMSG.en) + ' [' + page + (utm.utm_content ? ' · ' + utm.utm_content : '') + ']'); });
  function ctaEv(c) { return c === 'whatsapp' ? 'thefaces_whatsapp_click' : c === 'telegram' ? 'thefaces_telegram_click' : c === 'research_1' ? 'thefaces_instagram_click' : /^research_/.test(c) ? 'thefaces_verify_click' : 'thefaces_cta'; }
  $$('[data-cta]').forEach(function (a) { a.addEventListener('click', function () { var c = a.getAttribute('data-cta'); track(ctaEv(c), { cta: c }); }); });
  $$('[data-call]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      track('thefaces_booking_click', { cta: 'call' });
      var msg = tx('callMsg');
      window.open(CFG.calendarUrl || waLink(msg), '_blank', 'noopener');
    });
  });

  /* ---------- lead form ---------- */
  function horizonText(f) { var hz = f.querySelector('select[name="horizon"]'); return hz ? hz.options[hz.selectedIndex].text : ''; }
  function thanks(f) {
    var th = f.querySelector('.thanks');
    th.querySelector('.st').textContent = tx('thanks');
    th.classList.add('on');
  }
  function prepared(f, text, subject) {
    var box = f.querySelector('.ready');
    box.querySelector('.st').textContent = tx('ready');
    box.querySelector('[data-send="mail"]').href = 'mailto:' + CFG.email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(text);
    box.querySelector('[data-send="wa"]').href = waLink(text);
    box.querySelector('[data-send="copy"]').onclick = function () {
      var b = this;
      (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject()).then(function () { b.textContent = tx('copied'); }).catch(function () { window.prompt('', text); });
    };
    box.classList.add('on');
  }
  $$('[data-lead]').forEach(function (f) {
    var started = false;
    f.addEventListener('focusin', function () { if (!started) { started = true; track('thefaces_form_start'); } });
    var own = f.querySelector('form.own');
    own.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = new FormData(own), err = f.querySelector('.err');
      var name = (d.get('name') || '').trim(), mail = (d.get('email') || '').trim();
      if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail)) { err.textContent = tx('err'); return; }
      err.textContent = '';
      var subject = tx('lSubject') + page + ' (' + lang.toUpperCase() + ')';
      var text = [subject, tx('lName') + ': ' + name, 'E-mail: ' + mail, tx('lHorizon') + ': ' + horizonText(f),
        tx('lQuestion') + ': ' + ((f.querySelector('[name="question"]').value || '').trim() || '—'),
        'Page: ' + page + (utm.utm_content ? ' · ad ' + utm.utm_content : '') + (utm.utm_source ? ' · ' + utm.utm_source : '')].join('\n');
      if (CFG.leadEndpoint) {
        fetch(CFG.leadEndpoint, { method: 'POST', body: new URLSearchParams({ name: name, email: mail, horizon: horizonText(f), question: f.querySelector('[name="question"]').value || '', page: page, lang: lang, utm: JSON.stringify(utm) }) })
          .then(function (r) { if (!r.ok) throw new Error(r.status); track('thefaces_lead_endpoint', { method: 'endpoint' }); thanks(f); })
          .catch(function () { prepared(f, text, subject); });
      } else prepared(f, text, subject);
    });
    if (CFG.leadMode === 'forminator') useForminator(f);
  });

  function useForminator(box) {
    var tries = 0, iv = setInterval(function () {
      var fm = document.querySelector('#tf-form-703-src form.forminator-custom-form') || document.querySelector('#tful-form-src form.forminator-custom-form') ||
        document.querySelector('form.forminator-custom-form[data-form-id="' + CFG.forminatorId + '"]:not(.tful-used)');
      if (fm && !fm.closest('.fslot')) {
        clearInterval(iv);
        fm.classList.add('tful-used');
        box.querySelector('.fslot').appendChild(fm);
        box.classList.add('fm');
        wire(box, fm);
      } else if (++tries > 40) { clearInterval(iv); }   // ~10 s: keep the prepared-message form
    }, 250);
  }
  function wire(box, fm) {
    var pending = null;
    function val(re) { var el = fm.querySelector('[name^="' + re + '"]'); return el ? String(el.value || '').trim() : ''; }
    fm.addEventListener('submit', function () {
      var id = 'lead-' + Date.now() + '-' + Math.random().toString(36).slice(2, 8);
      var q = (box.querySelector('[name="question"]').value || '').trim();
      var hv = { lead_id: id, language: lang, placement: ('ubud_' + page.replace('ubud-', '') + ' | h: ' + horizonText(box) + (q ? ' | q: ' + q : '')).slice(0, 180),
        utm_source: utm.utm_source || '', utm_medium: utm.utm_medium || '', utm_campaign: (utm.utm_campaign || '') + (utm.utm_content ? ' | ' + utm.utm_content : ''), gclid: utm.gclid || '', page: location.href.split('#')[0].slice(0, 250) };
      Object.keys(CFG.hidden).forEach(function (k) { var el = fm.querySelector('[name="' + CFG.hidden[k] + '"]'); if (el && hv[k] !== undefined) el.value = hv[k]; });
      pending = { id: id, email: val('email'), phone: val('phone') };
    }, true);
    function done() {
      if (!pending) return;
      var d = pending; pending = null;
      track('generate_lead', { lead_id: d.id, form_id: 'forminator_' + CFG.forminatorId, lead_method: 'forminator', interest: 'project_ubud', placement: page });
      try {
        var st = CFG.adsSendTo || window.TF_ADS_SEND_TO || '';
        if (st && typeof window.gtag === 'function') {
          var ud = { email: d.email.toLowerCase() }, ph = d.phone.replace(/[^\d+]/g, '');
          if (ph.length > 7) ud.phone_number = ph.charAt(0) === '+' ? ph : '+' + ph;
          window.gtag('set', 'user_data', ud);
          window.gtag('event', 'conversion', { send_to: st, value: 1, currency: 'USD', transaction_id: d.id });
        }
      } catch (x) {}
      thanks(box);
    }
    if (window.jQuery) window.jQuery(document).on('forminator:form:submit:success', function (e) { if (e.target === fm || window.jQuery(e.target).closest(fm).length) done(); });
    try { new MutationObserver(function () { if (pending && fm.querySelector('.forminator-success')) done(); }).observe(fm, { subtree: true, childList: true, attributes: true, attributeFilter: ['class'] }); } catch (x) {}
  }

  /* ---------- share / print ---------- */
  $$('[data-print]').forEach(function (b) { b.addEventListener('click', function () { track('thefaces_cta', { cta: 'print_sheet' }); window.print(); }); });
  $$('[data-share]').forEach(function (b) {
    b.addEventListener('click', function () {
      track('thefaces_cta', { cta: 'share_sheet' });
      var url = location.origin + location.pathname + location.search.replace(/[?&]utm_[^&]*/g, '');
      if (navigator.share) navigator.share({ title: document.title, url: url }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { b.textContent = tx('linkCopied'); });
    });
  });

  /* ---------- UX: progress, section nav, reveal, sticky CTA, video ---------- */
  var prog = $('.prog'), sticky = $('.sticky'), hero = $('.hero');
  function onScroll() {
    var h = document.documentElement, p = h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight);
    if (prog) prog.style.width = (p * 100).toFixed(2) + '%';
    if (sticky && hero) sticky.classList.toggle('show', hero.getBoundingClientRect().bottom < 0);
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    $$('.rv').forEach(function (el) { io.observe(el); });
    var links = $$('.snav a');
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) links.forEach(function (a) { var on = a.getAttribute('href') === '#' + e.target.id; a.classList.toggle('on', on); if (on && a.scrollIntoView && window.innerWidth < 800) a.parentNode.scrollLeft = a.offsetLeft - 20; }); });
    }, { rootMargin: '-45% 0px -50% 0px' });
    links.forEach(function (a) { var s = document.getElementById(a.getAttribute('href').slice(1)); if (s) so.observe(s); });
    var vo = new IntersectionObserver(function (es) { es.forEach(function (e) { var v = e.target; if (e.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause(); }); }, { threshold: 0.25 });
    $$('video[data-auto]').forEach(function (v) { vo.observe(v); });
    $$('.yt[data-yt]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        track('thefaces_video_play', { video: btn.getAttribute('data-yt') });
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + btn.getAttribute('data-yt') + '?autoplay=1' + String.fromCharCode(38) + 'rel=0';
        f.title = btn.getAttribute('aria-label') || 'Video';
        f.allow = 'autoplay; encrypted-media; picture-in-picture';
        f.allowFullscreen = true;
        btn.parentNode.replaceChild(f, btn);
      });
    });
  } else { $$('.rv').forEach(function (el) { el.classList.add('in'); }); }

  calcAll();
})();
