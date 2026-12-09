/* THE FACES PARTNERS · Ubud landings · language, simulator, lead form and tracking.
   Events go to window.dataLayer only (GTM decides where they are sent), so nothing is counted twice.
   cta_click · simulator_use · lead_start · lead_submit · call_booked  (see TRACKING in the delivery notes) */
(function () {
  'use strict';
  var CFG = {
    email: 'info@thefacespeace.com',
    whatsapp: '6282147087927',
    // Approved endpoint for leads (e.g. a Forminator / Apps Script URL). Empty = no automatic sending:
    // the form prepares the message for e-mail, WhatsApp or copy, and lead_submit is NOT fired.
    leadEndpoint: '',
    // Booking page for the call with the founders. Empty = the call buttons open WhatsApp instead.
    calendarUrl: ''
  };
  var page = document.body.getAttribute('data-page') || '';
  var dl = window.dataLayer = window.dataLayer || [];

  /* ---------- UTMs ---------- */
  var utm = {};
  try { utm = JSON.parse(sessionStorage.getItem('tf_utm') || '{}'); } catch (e) {}
  var qs = new URLSearchParams(location.search);
  ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'fbclid'].forEach(function (k) {
    if (qs.get(k)) utm[k] = qs.get(k);
  });
  try { sessionStorage.setItem('tf_utm', JSON.stringify(utm)); } catch (e) {}
  function track(ev, extra) {
    var o = { event: ev, landing: page, lang: lang };
    for (var k in utm) o[k] = utm[k];
    for (var j in (extra || {})) o[j] = extra[j];
    dl.push(o);
  }

  /* ---------- language ---------- */
  var lang = 'en';
  try { lang = localStorage.getItem('tf_lang') || 'en'; } catch (e) {}
  if (qs.get('lang') === 'ru' || qs.get('lang') === 'en') lang = qs.get('lang');
  function setLang(l) {
    lang = l;
    document.documentElement.lang = l;
    try { localStorage.setItem('tf_lang', l); } catch (e) {}
    document.querySelectorAll('.lang button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.l === l ? 'true' : 'false'); });
    document.querySelectorAll('[data-ph-en]').forEach(function (el) { el.placeholder = el.getAttribute('data-ph-' + l); });
    document.querySelectorAll('option[data-en]').forEach(function (o) { o.textContent = o.getAttribute('data-' + l); });
    var t = document.querySelector('meta[name="title-' + l + '"]');
    if (t) document.title = t.content;
    calcAll();
  }
  document.querySelectorAll('.lang button').forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.l); }); });

  /* ---------- numbers ---------- */
  function nf(d) { return new Intl.NumberFormat(lang === 'ru' ? 'ru-RU' : 'en-US', { maximumFractionDigits: d || 0, minimumFractionDigits: d || 0 }); }
  function usd(v) { return lang === 'ru' ? nf().format(Math.round(v)) + ' USD' : 'USD ' + nf().format(Math.round(v)); }
  function idrM(v) { return lang === 'ru' ? nf(1).format(v) + ' млн IDR' : 'IDR ' + nf(1).format(v) + ' M'; }
  function num(el) { var v = parseFloat(String(el.value).replace(/\s/g, '').replace(',', '.')); return isFinite(v) ? v : 0; }
  var T = {
    noCalc: { en: 'No calculation', ru: 'Без расчёта' },
    years: { en: ' years', ru: ' лет' },
    perMonth: { en: '/ month', ru: '/ мес.' }
  };
  function tx(k) { return T[k][lang]; }

  /* ---------- simulator ---------- */
  // partner payout = max(0, distributable profit × share distributed × economic right)
  function payout(p, ratio, right) { return Math.max(0, p * ratio * right); }
  function payback(price, annual) { return annual > 0 ? nf(1).format(price / annual) + tx('years') : tx('noCalc'); }

  function calc(sim) {
    var g = function (n) { return sim.querySelector('[data-in="' + n + '"]'); };
    var right = num(g('right')) / 100, ratio = num(g('ratio')) / 100, margin = num(g('margin')) / 100,
      fx = num(g('fx')), price = num(g('price'));
    // tab 1: what the partner would receive
    sim.querySelectorAll('[data-scen]').forEach(function (c) {
      var p = num(c.querySelector('[data-in="profit"]'));
      var m = payout(p, ratio, right), a = m * 12;
      c.querySelector('[data-out="m"]').textContent = usd(m);
      c.querySelector('[data-out="a"]').textContent = usd(a);
      c.querySelector('[data-out="pb"]').textContent = payback(price, a);
      var s50 = c.querySelector('[data-out="s50"]');
      if (s50) s50.textContent = usd(payout(p, 1, 0.5));
    });
    // tab 2: what Ubud would need to turn over
    sim.querySelectorAll('[data-target]').forEach(function (r) {
      var t = num(r.querySelector('[data-in="target"]'));
      var dist = ratio * right > 0 ? t / (ratio * right) : 0;
      var rev = margin > 0 ? dist / margin : 0;
      r.querySelector('[data-out="dist"]').textContent = usd(dist);
      r.querySelector('[data-out="revusd"]').textContent = usd(rev);
      r.querySelector('[data-out="revidr"]').textContent = idrM(rev * fx / 1e6);
    });
    // 12-month table (investor page)
    var months = sim.querySelectorAll('[data-month]');
    if (months.length) {
      var tot = 0, revTot = 0;
      months.forEach(function (r) {
        var t = Math.max(0, num(r.querySelector('input')));
        var dist = ratio * right > 0 ? t / (ratio * right) : 0;
        var rev = margin > 0 ? dist / margin : 0;
        r.querySelector('[data-out="dist"]').textContent = usd(dist);
        r.querySelector('[data-out="revidr"]').textContent = idrM(rev * fx / 1e6);
        tot += t; revTot += rev;
      });
      sim.querySelector('[data-out="ytotal"]').textContent = usd(tot);
      sim.querySelector('[data-out="ypb"]').textContent = payback(price, tot);
      sim.querySelector('[data-out="yrev"]').textContent = idrM(revTot * fx / 1e6 / 12) + ' ' + tx('perMonth');
    }
    sim.querySelectorAll('[data-out="price"]').forEach(function (e) { e.textContent = usd(price); });
  }
  function calcAll() { document.querySelectorAll('[data-sim]').forEach(calc); }

  var PRESETS = {
    mixed: [6000, 6000, 8000, 8000, 8000, 8000, 8000, 8000, 8000, 10000, 10000, 10000],
    p6: Array(12).fill(6000), p8: Array(12).fill(8000), p10: Array(12).fill(10000), stress: Array(12).fill(0)
  };
  document.querySelectorAll('[data-sim]').forEach(function (sim) {
    var used = false;
    sim.addEventListener('input', function () {
      if (!used) { used = true; track('simulator_use'); }
      sim.querySelectorAll('.presets button').forEach(function (b) { b.classList.remove('on'); });
      calc(sim);
    });
    sim.querySelectorAll('.tabs button').forEach(function (b) {
      b.addEventListener('click', function () {
        sim.querySelectorAll('.tabs button').forEach(function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
        sim.querySelectorAll('.pane[role=tabpanel]').forEach(function (p) { p.hidden = p.id !== b.getAttribute('aria-controls'); });
      });
    });
    sim.querySelectorAll('.presets button').forEach(function (b) {
      b.addEventListener('click', function () {
        var v = PRESETS[b.dataset.preset];
        sim.querySelectorAll('[data-month] input').forEach(function (i, k) { i.value = v[k]; });
        sim.querySelectorAll('.presets button').forEach(function (x) { x.classList.toggle('on', x === b); });
        var st = sim.querySelector('[data-stress]');
        if (st) st.hidden = b.dataset.preset !== 'stress';
        if (!used) { used = true; track('simulator_use'); }
        calc(sim);
      });
    });
  });

  /* ---------- CTAs ---------- */
  function waLink(text) { return 'https://wa.me/' + CFG.whatsapp + '?text=' + encodeURIComponent(text); }
  document.querySelectorAll('[data-cta]').forEach(function (a) {
    a.addEventListener('click', function () { track('cta_click', { cta: a.getAttribute('data-cta') }); });
  });
  document.querySelectorAll('[data-call]').forEach(function (a) {
    var msg = { en: 'Hello, I would like to book a private call about THE FACES Ubud (' + page + ').',
      ru: 'Здравствуйте! Хочу записаться на звонок по THE FACES Ubud (' + page + ').' };
    a.addEventListener('click', function (e) {
      e.preventDefault();
      track('cta_click', { cta: 'call' });
      window.open(CFG.calendarUrl || waLink(msg[lang]), '_blank', 'noopener');
    });
  });

  /* ---------- lead form ---------- */
  document.querySelectorAll('form[data-lead]').forEach(function (f) {
    var started = false;
    f.addEventListener('focusin', function () { if (!started) { started = true; track('lead_start'); } });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = new FormData(f), err = f.querySelector('.err');
      var name = (d.get('name') || '').trim(), mail = (d.get('email') || '').trim();
      if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail)) {
        err.textContent = lang === 'ru' ? 'Укажите имя и корректный e-mail.' : 'Please add your name and a valid e-mail.';
        return;
      }
      err.textContent = '';
      var hz = f.querySelector('select[name="horizon"]');
      var lines = [
        (lang === 'ru' ? 'Запрос: THE FACES Ubud — ' : 'Enquiry: THE FACES Ubud — ') + f.getAttribute('data-lead'),
        (lang === 'ru' ? 'Имя: ' : 'Name: ') + name, 'E-mail: ' + mail,
        (lang === 'ru' ? 'Горизонт: ' : 'Horizon: ') + (hz ? hz.options[hz.selectedIndex].text : ''),
        (lang === 'ru' ? 'Вопрос: ' : 'Question: ') + ((d.get('question') || '').trim() || '—'),
        'Page: ' + page + (utm.utm_content ? ' · ad ' + utm.utm_content : '') + (utm.utm_source ? ' · ' + utm.utm_source : '')
      ];
      var text = lines.join('\n');
      var box = f.querySelector('.ready');
      if (CFG.leadEndpoint) {
        fetch(CFG.leadEndpoint, { method: 'POST', body: new URLSearchParams({ name: name, email: mail, horizon: hz ? hz.value : '', question: d.get('question') || '', page: page, lang: lang, utm: JSON.stringify(utm) }) })
          .then(function (r) { if (!r.ok) throw new Error(r.status); track('lead_submit'); box.querySelector('.st').textContent = lang === 'ru' ? 'Получено. Мы ответим лично, обычно в течение 24 часов.' : 'Received. We reply personally, usually within 24 hours.'; box.classList.add('on'); })
          .catch(function () { prepare(); });
      } else { prepare(); }
      function prepare() {
        box.querySelector('.st').textContent = lang === 'ru'
          ? 'Сообщение готово, но ещё не отправлено. Выберите, как его отправить:'
          : 'Your message is ready but has not been sent yet. Choose how to send it:';
        box.querySelector('[data-send="mail"]').href = 'mailto:' + CFG.email + '?subject=' + encodeURIComponent(lines[0]) + '&body=' + encodeURIComponent(text);
        box.querySelector('[data-send="wa"]').href = waLink(text);
        box.querySelector('[data-send="copy"]').onclick = function () {
          var b = this;
          (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject()).then(function () {
            b.textContent = lang === 'ru' ? 'Скопировано' : 'Copied';
          }).catch(function () { window.prompt('', text); });
        };
        box.classList.add('on');
      }
    });
  });

  /* ---------- share / print (family) ---------- */
  document.querySelectorAll('[data-print]').forEach(function (b) { b.addEventListener('click', function () { track('cta_click', { cta: 'print_sheet' }); window.print(); }); });
  document.querySelectorAll('[data-share]').forEach(function (b) {
    b.addEventListener('click', function () {
      track('cta_click', { cta: 'share_sheet' });
      var url = location.origin + location.pathname + '?lang=' + lang;
      if (navigator.share) navigator.share({ title: document.title, url: url }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { b.textContent = lang === 'ru' ? 'Ссылка скопирована' : 'Link copied'; });
    });
  });

  setLang(lang);
})();
