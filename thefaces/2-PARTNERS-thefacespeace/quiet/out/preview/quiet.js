/* THE FACES · Quiet Luxury pages. Header, reveals, gallery, floor plans, progressive private enquiry.
   The enquiry fills and submits Forminator form 703 (not modified). Conversion only after Forminator confirms. */
(function () {
  var root = document.getElementById('tq');
  if (!root) return;
  var PAGE = root.getAttribute('data-page') || 'ubud49', LANG = root.getAttribute('data-lang') || 'en';
  var I = window.TQ_I18N || {};
  function tx(k, d) { return I[k] || d; }
  function $(s, c) { return (c || root).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || root).querySelectorAll(s)); }
  var dl = window.dataLayer = window.dataLayer || [];
  var qs = new URLSearchParams(location.search), utm = {};
  ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'gclid'].forEach(function (k) { if (qs.get(k)) utm[k] = qs.get(k); });
  function track(ev, o) { o = o || {}; o.event = ev; o.landing = PAGE; o.lang = LANG; for (var k in utm) { if (k !== 'gclid') o[k] = utm[k]; } dl.push(o); }

  /* language menu (values are page URLs) and the printable summary */
  var ls = $('.hd select');
  if (ls) ls.addEventListener('change', function () { var v = ls.value; if (/^(https?:|\/|\.)/.test(v)) location.href = v; });
  $$('[data-print]').forEach(function (b) { b.addEventListener('click', function () { track('thefaces_cta', { cta: 'print_summary' }); window.print(); }); });

  /* header shadow, mobile bar */
  var hd = $('.hd'), mbar = $('.mbar'), hero = $('.hero');
  function onScroll() {
    var y = window.scrollY || 0;
    if (hd) hd.classList.toggle('s', y > 8);
    if (mbar && hero) mbar.classList.toggle('on', y > hero.offsetHeight * 0.7);
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* reveals */
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' }) : null;
  $$('.rv').forEach(function (el) { if (io) io.observe(el); else el.classList.add('in'); });
  var hp = $('.hero .ph'); if (hp) setTimeout(function () { hp.classList.add('in'); }, 60);

  /* gallery: drag, arrows, progress */
  var gal = $('.gal'), bar = $('.galnav .bar i');
  if (gal) {
    var down = false, sx = 0, sl = 0, moved = false;
    gal.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; down = true; moved = false; sx = e.clientX; sl = gal.scrollLeft; gal.classList.add('drag'); });
    window.addEventListener('pointerup', function () { down = false; gal.classList.remove('drag'); });
    gal.addEventListener('pointermove', function (e) { if (!down) return; var d = e.clientX - sx; if (Math.abs(d) > 4) moved = true; gal.scrollLeft = sl - d; });
    function prog() { var m = gal.scrollWidth - gal.clientWidth; if (!bar || m <= 0) return; var w = gal.clientWidth / gal.scrollWidth * 100; bar.style.width = w + '%'; bar.style.left = (gal.scrollLeft / m * (100 - w)) + '%'; }
    gal.addEventListener('scroll', prog, { passive: true }); window.addEventListener('resize', prog); prog();
    $$('.galnav button').forEach(function (b) { b.addEventListener('click', function () { gal.scrollBy({ left: (b.getAttribute('data-d') === '1' ? 1 : -1) * gal.clientWidth * 0.7, behavior: 'smooth' }); }); });
  }

  /* floor plans: tabs + full-screen view */
  $$('.tabs button').forEach(function (b) {
    b.addEventListener('click', function () {
      $$('.tabs button').forEach(function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
      $$('.plan').forEach(function (p) { p.hidden = p.id !== b.getAttribute('aria-controls'); });
      track('thefaces_cta', { cta: 'plan_' + b.getAttribute('data-f') });
    });
  });
  $$('.plan img').forEach(function (im) {
    im.addEventListener('click', function () {
      var lb = document.createElement('div'); lb.className = 'lb'; lb.setAttribute('role', 'dialog');
      var c = document.createElement('button'); c.type = 'button'; c.textContent = '×'; c.setAttribute('aria-label', tx('close', 'Close'));
      var big = document.createElement('img'); big.src = im.src; big.alt = im.alt;
      lb.appendChild(c); lb.appendChild(big); root.appendChild(lb);
      function x() { if (lb.parentNode) lb.parentNode.removeChild(lb); }
      lb.addEventListener('click', function (e) { if (e.target !== big) x(); });
      document.addEventListener('keydown', function k(e) { if (e.key === 'Escape') { x(); document.removeEventListener('keydown', k); } });
    });
  });

  /* CTA tracking (WhatsApp / Telegram are tracked by the qualification window) */
  $$('[data-cta]').forEach(function (a) { a.addEventListener('click', function () { track('thefaces_cta', { cta: a.getAttribute('data-cta') }); }); });
  $$('[data-reason]').forEach(function (a) {
    a.addEventListener('click', function () { var r = a.getAttribute('data-reason'); if (r) preset = r; });
  });

  /* ---------- progressive private enquiry ---------- */
  var pf = $('.pf');
  if (!pf) return;
  var st = { reason: '', budget: '', time: '' }, preset = '', started = false, sending = false;
  var steps = $$('.pf [data-step]', pf), dots = $$('.pf .prog i', pf);
  function go(n, quiet) {
    steps.forEach(function (s) { s.hidden = s.getAttribute('data-step') !== String(n); });
    dots.forEach(function (d, i) { d.classList.toggle('on', i < n); });
    var h = $('.pf [data-step="' + n + '"] h3', pf); if (h) { h.setAttribute('tabindex', '-1'); if (!quiet) try { h.focus({ preventScroll: true }); } catch (e) {} }
  }
  function start() { if (!started) { started = true; track('thefaces_form_start'); } }
  $$('.pf [data-reason-opt]', pf).forEach(function (b) {
    b.addEventListener('click', function () {
      start(); st.reason = b.getAttribute('data-reason-opt');
      $$('.pf [data-reason-opt]', pf).forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      track('thefaces_form_reason', { reason: st.reason });
      if (st.reason === 'spa') { go('spa'); track('thefaces_spa_redirect'); return; }
      go(2);
    });
  });
  $$('.pf [data-budget-opt]', pf).forEach(function (b) {
    b.addEventListener('click', function () {
      st.budget = b.getAttribute('data-budget-opt');
      $$('.pf [data-budget-opt]', pf).forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      track('thefaces_form_budget', { budget: st.budget });
      go(3);
    });
  });
  $$('.pf [data-time-opt]', pf).forEach(function (b) {
    b.addEventListener('click', function () {
      st.time = b.getAttribute('data-time-opt');
      $$('.pf [data-time-opt]', pf).forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    });
  });
  $$('.pf .back', pf).forEach(function (b) { b.addEventListener('click', function () { go(b.getAttribute('data-to')); }); });
  $$('.pf input', pf).forEach(function (i) { i.addEventListener('focus', start); });
  /* a CTA such as "Request financial information" opens the form on that reason */
  $$('a[href="#enquiry"]').forEach(function (a) {
    a.addEventListener('click', function () {
      var r = a.getAttribute('data-reason');
      if (r) { var b = $('.pf [data-reason-opt="' + r + '"]', pf); if (b) setTimeout(function () { b.click(); }, 450); }
    });
  });

  /* Forminator 703: the site prints it hidden (WPCode) or the plugin prints it */
  function f703() {
    var f = document.querySelector('#tf-form-703-src form.forminator-custom-form, #tful-form-src form.forminator-custom-form, form.forminator-custom-form[data-form-id="703"]');
    return f || null;
  }
  var BUDGET = { b1: '200.000-250.000', b2: 'one', b3: 'two', b4: '500.000-1.000.000' };
  var REASON = { stake: 'Purchase a business stake', info: 'Request financial information', meet: 'Arrange a private meeting' };
  var TIME = { t1: 'Within 3 months', t2: '3-6 months', t3: '6-12 months', t4: 'Exploring' };
  function setVal(el, v) { if (!el) return; el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); }
  var form = $('.pf form', pf), err = $('.pf .err', pf);
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (sending) return;
    var v = function (n) { var x = form.querySelector('[name="' + n + '"]'); return x ? String(x.value || '').trim() : ''; };
    if (v('website')) return;                                   /* honeypot */
    var name = v('name'), email = v('email'), phone = v('phone'), country = v('country');
    var bad = !name ? tx('e_name', 'Please enter your name.') : !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) ? tx('e_email', 'Please enter a valid e-mail.')
      : phone.replace(/\D/g, '').length < 7 ? tx('e_phone', 'Please enter a phone number with country code.') : !country ? tx('e_country', 'Please enter your country of residence.') : '';
    if (bad) { err.textContent = bad; return; }
    err.textContent = '';
    var note = country + ' · ' + (REASON[st.reason] || st.reason) + ' · ' + (TIME[st.time] || 'Timeline not given') + ' · ' + PAGE + '/' + LANG +
      (utm.utm_campaign ? ' · ' + utm.utm_campaign : '');
    var f = f703();
    if (!f) { prepared(name, email, phone, note); return; }
    sending = true; $('.pf [type=submit]', pf).setAttribute('disabled', 'disabled');
    setVal(f.querySelector('[name="name-1"]'), name);
    setVal(f.querySelector('[name="email-1"]'), email);
    setVal(f.querySelector('[name="phone-1"]'), phone);
    setVal(f.querySelector('[name="textarea-1"]'), note.slice(0, 480));
    var r = f.querySelector('input[name="radio-1"][value="' + (BUDGET[st.budget] || BUDGET.b1) + '"]');
    if (r) { r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); }
    var done = false;
    function ok() {
      if (done) return; done = true; sending = false;
      track('generate_lead', { form_id: 'forminator_703', lead_method: 'forminator', interest: 'project_ubud', reason: st.reason, budget: st.budget });
      if (st.budget !== 'b1' && st.reason !== 'spa') track('thefaces_qualified_lead', { reason: st.reason, budget: st.budget });
      go('done');
    }
    function fail(msg) {
      if (done) return; sending = false; $('.pf [type=submit]', pf).removeAttribute('disabled');
      err.textContent = msg || tx('e_send', 'The form could not be sent. Please write to us on WhatsApp or by e-mail.');
      track('thefaces_form_error');
    }
    if (window.jQuery) {
      window.jQuery(f).one('forminator:form:submit:success', ok);
      window.jQuery(f).one('forminator:form:submit:failed', function () { fail(); });
    }
    try { new MutationObserver(function () {
      if (f.querySelector('.forminator-success, .forminator-response-message.forminator-success')) ok();
      var em = f.querySelector('.forminator-error-message'); if (em && em.textContent.trim()) fail(em.textContent.trim());
    }).observe(f, { subtree: true, childList: true, attributes: true }); } catch (x) {}
    var sb = f.querySelector('.forminator-button-submit, button[type=submit]');
    if (sb) sb.click(); else if (f.requestSubmit) f.requestSubmit(); else f.submit();
    setTimeout(function () { if (!done) fail(); }, 25000);
  });
  function prepared(name, email, phone, note) {
    /* no Forminator on this page (preview): show the details to send by e-mail */
    var body = name + '\n' + email + '\n' + phone + '\n' + note;
    var a = $('.pf [data-step="done"] .mail', pf);
    if (a) a.href = 'mailto:info@thefacespeace.com?subject=' + encodeURIComponent('THE FACES Ubud · private enquiry') + String.fromCharCode(38) + 'body=' + encodeURIComponent(body);
    go('done');
  }
  go(1, true);
})();
