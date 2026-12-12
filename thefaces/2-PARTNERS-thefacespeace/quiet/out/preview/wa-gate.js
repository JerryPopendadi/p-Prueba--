/* THE FACES PARTNERS - qualification window shown before WhatsApp or Telegram opens.
   It explains in the visitor's language what is on offer and asks for the budget;
   the answer is added to the WhatsApp message. Shared by the Ubud 49% page and the four Ubud landings. */
(function () {
  if (window.__tfGate) return;
  window.__tfGate = 1;
  var WA = '6282147087927', TG = 'thefaces2025';
  var L = {
    en: {t: 'Before you write to us', b: 'This is a private business acquisition opportunity: 49% of an operating wellness business in Ubud, Bali, for USD 250,000.', g: "THE FACES PARTNERS offers private stakes in operating and new spas in Bali, from USD 250,000.", gla: "Thank you. These opportunities start at USD 250,000. If you would like to hear about smaller projects in the future, you can still write to us.",
      n: 'It is not a job offer and not a spa booking. To book a treatment, visit', q: 'Please confirm your budget:',
      a: 'Below USD 250,000', bb: 'USD 250,000 to 500,000', c: 'Above USD 500,000', d: 'I would like to receive the financial information first',
      la: 'Thank you. This opportunity starts at USD 250,000. If you would like to hear about smaller projects in the future, you can still write to us.',
      go: 'Write anyway', x: 'Close', lg: 'Information only. Not a public offer. Capital can be lost.', k: 'Budget'},
    es: {t: 'Antes de escribirnos', b: 'Es una oportunidad privada de adquisición de un negocio: el 49% de un negocio de bienestar en funcionamiento en Ubud, Bali, por 250.000 USD.', g: "THE FACES PARTNERS ofrece participaciones privadas en spas en funcionamiento y nuevos en Bali, desde 250.000 USD.", gla: "Gracias. Estas oportunidades empiezan en 250.000 USD. Si quieres saber de proyectos más pequeños en el futuro, puedes escribirnos igualmente.",
      n: 'No es una oferta de empleo ni una reserva del spa. Para reservar un tratamiento, visita', q: 'Confirma tu presupuesto para esta adquisición:',
      a: 'Menos de 250.000 USD', bb: 'De 250.000 a 500.000 USD', c: 'Más de 500.000 USD', d: 'Prefiero recibir primero la información financiera',
      la: 'Gracias. Esta oportunidad empieza en 250.000 USD. Si quieres saber de proyectos más pequeños en el futuro, puedes escribirnos igualmente.',
      go: 'Escribir igualmente', x: 'Cerrar', lg: 'Información orientativa. No es una oferta pública. El capital puede perderse.', k: 'Presupuesto'},
    ru: {t: 'Прежде чем написать нам', b: 'Это частная возможность приобрести долю в бизнесе: 49% работающего wellness-бизнеса в Убуде, Бали, за 250 000 USD.', g: "THE FACES PARTNERS предлагает частные доли в работающих и новых спа на Бали — от 250 000 USD.", gla: "Спасибо. Эти возможности начинаются от 250 000 USD. Если вам интересны проекты поменьше в будущем, вы всё равно можете нам написать.",
      n: 'Это не вакансия и не запись в спа. Записаться на процедуру можно на сайте', q: 'Подтвердите, пожалуйста, ваш бюджет на эту покупку:',
      a: 'Меньше 250 000 USD', bb: 'От 250 000 до 500 000 USD', c: 'Больше 500 000 USD', d: 'Сначала хочу получить финансовую информацию',
      la: 'Спасибо. Эта возможность начинается от 250 000 USD. Если вам интересны проекты поменьше в будущем, вы всё равно можете нам написать.',
      go: 'Всё равно написать', x: 'Закрыть', lg: 'Информация носит ориентировочный характер. Не публичная оферта. Капитал может быть потерян.', k: 'Бюджет'},
    uk: {t: 'Перш ніж написати нам', b: 'Це приватна можливість придбати частку в бізнесі: 49% чинного wellness-бізнесу в Убуді, Балі, за 250 000 USD.', g: "THE FACES PARTNERS пропонує приватні частки в чинних і нових спа на Балі — від 250 000 USD.", gla: "Дякуємо. Ці можливості починаються від 250 000 USD. Якщо вам цікаві менші проєкти в майбутньому, ви все одно можете нам написати.",
      n: 'Це не вакансія і не запис у спа. Записатися на процедуру можна на сайті', q: 'Підтвердьте, будь ласка, ваш бюджет на цю купівлю:',
      a: 'Менше 250 000 USD', bb: 'Від 250 000 до 500 000 USD', c: 'Більше 500 000 USD', d: 'Спочатку хочу отримати фінансову інформацію',
      la: 'Дякуємо. Ця можливість починається від 250 000 USD. Якщо вам цікаві менші проєкти в майбутньому, ви все одно можете нам написати.',
      go: 'Все одно написати', x: 'Закрити', lg: 'Інформація орієнтовна. Не публічна оферта. Капітал може бути втрачено.', k: 'Бюджет'},
    ar: {t: 'قبل أن تراسلنا', b: 'هذه فرصة خاصة للاستحواذ على حصة في نشاط تجاري: 49% من نشاط عافية قائم في أوبود، بالي، مقابل 250,000 دولار أمريكي.', g: "تقدّم THE FACES PARTNERS حصصًا خاصة في منتجعات سبا قائمة وجديدة في بالي، ابتداءً من 250,000 دولار أمريكي.", gla: "شكرًا لك. تبدأ هذه الفرص من 250,000 دولار. إذا رغبت في معرفة مشاريع أصغر مستقبلًا، يمكنك مراسلتنا على أي حال.",
      n: 'هذا ليس عرض عمل ولا حجزًا في السبا. لحجز علاج، تفضل بزيارة', q: 'يرجى تأكيد ميزانيتك لهذا الاستحواذ:',
      a: 'أقل من 250,000 دولار', bb: 'من 250,000 إلى 500,000 دولار', c: 'أكثر من 500,000 دولار', d: 'أود الحصول على المعلومات المالية أولًا',
      la: 'شكرًا لك. تبدأ هذه الفرصة من 250,000 دولار. إذا رغبت في معرفة مشاريع أصغر مستقبلًا، يمكنك مراسلتنا على أي حال.',
      go: 'المراسلة على أي حال', x: 'إغلاق', lg: 'معلومات استرشادية. ليست عرضًا عامًا. قد يُفقد رأس المال.', k: 'الميزانية'},
    zh: {t: '联系我们之前', b: '这是一项私人企业收购机会：以 25 万美元收购巴厘岛乌布一家正在运营的养生企业 49% 的股份。', g: "THE FACES PARTNERS 提供巴厘岛运营中及新建水疗中心的私人股份，起价 25 万美元。", gla: "谢谢。这些机会的起点为 25 万美元。如果您希望日后了解规模更小的项目，仍然可以联系我们。",
      n: '这不是招聘信息，也不是水疗预约。如需预约护理，请访问', q: '请确认您用于本次收购的预算：',
      a: '低于 25 万美元', bb: '25 万至 50 万美元', c: '高于 50 万美元', d: '我希望先收到财务资料',
      la: '谢谢。本机会的起点为 25 万美元。如果您希望日后了解规模更小的项目，仍然可以联系我们。',
      go: '仍然联系', x: '关闭', lg: '仅供参考。非公开发售。资本可能亏损。', k: '预算'},
    ja: {t: 'ご連絡の前に', b: 'これは非公開の事業取得の機会です。バリ島ウブドで営業中のウェルネス事業の49%を25万米ドルで取得いただけます。', g: "THE FACES PARTNERSは、バリ島で営業中および新設のスパの非公開持分を25万米ドルからご案内しています。", gla: "ありがとうございます。これらの案件は25万米ドルからとなります。将来の小規模な案件にご興味があれば、そのままご連絡いただけます。",
      n: '求人やスパのご予約ではありません。施術のご予約はこちら', q: '今回の取得のご予算をお選びください：',
      a: '25万米ドル未満', bb: '25万〜50万米ドル', c: '50万米ドル超', d: 'まず財務資料を受け取りたい',
      la: 'ありがとうございます。本件は25万米ドルからとなります。将来の小規模な案件にご興味があれば、そのままご連絡いただけます。',
      go: 'それでも連絡する', x: '閉じる', lg: '参考情報です。公募ではありません。元本を失う可能性があります。', k: 'ご予算'},
    th: {t: 'ก่อนติดต่อเรา', b: 'นี่คือโอกาสเข้าซื้อกิจการแบบส่วนตัว: 49% ของธุรกิจเวลเนสที่เปิดดำเนินการอยู่ในอูบุด บาหลี ในราคา 250,000 ดอลลาร์สหรัฐ', g: "THE FACES PARTNERS เสนอหุ้นส่วนแบบส่วนตัวในสปาที่เปิดดำเนินการอยู่และสปาใหม่ในบาหลี เริ่มต้น 250,000 ดอลลาร์สหรัฐ", gla: "ขอบคุณ โอกาสเหล่านี้เริ่มต้นที่ 250,000 ดอลลาร์ หากสนใจโครงการที่เล็กกว่าในอนาคต คุณยังติดต่อเราได้",
      n: 'นี่ไม่ใช่ประกาศรับสมัครงานหรือการจองสปา หากต้องการจองทรีตเมนต์ โปรดไปที่', q: 'โปรดยืนยันงบประมาณของคุณสำหรับการเข้าซื้อครั้งนี้:',
      a: 'ต่ำกว่า 250,000 ดอลลาร์', bb: '250,000 ถึง 500,000 ดอลลาร์', c: 'มากกว่า 500,000 ดอลลาร์', d: 'ขอรับข้อมูลทางการเงินก่อน',
      la: 'ขอบคุณ โอกาสนี้เริ่มต้นที่ 250,000 ดอลลาร์ หากสนใจโครงการที่เล็กกว่าในอนาคต คุณยังติดต่อเราได้',
      go: 'ติดต่อต่อไป', x: 'ปิด', lg: 'ข้อมูลเบื้องต้นเท่านั้น ไม่ใช่การเสนอขายต่อสาธารณะ เงินทุนอาจสูญหายได้', k: 'งบประมาณ'},
    fr: {t: 'Avant de nous écrire', b: 'Il s’agit d’une opportunité privée de reprise d’entreprise : 49 % d’une activité de bien-être en exploitation à Ubud, Bali, pour 250 000 USD.', g: "THE FACES PARTNERS propose des participations privées dans des spas en activité et de nouveaux spas à Bali, à partir de 250 000 USD.", gla: "Merci. Ces opportunités commencent à 250 000 USD. Si de plus petits projets vous intéressent à l’avenir, vous pouvez quand même nous écrire.",
      n: 'Ce n’est ni une offre d’emploi ni une réservation au spa. Pour réserver un soin, rendez-vous sur', q: 'Merci de confirmer votre budget pour cette acquisition :',
      a: 'Moins de 250 000 USD', bb: 'De 250 000 à 500 000 USD', c: 'Plus de 500 000 USD', d: 'Je souhaite d’abord recevoir les informations financières',
      la: 'Merci. Cette opportunité commence à 250 000 USD. Si de plus petits projets vous intéressent à l’avenir, vous pouvez quand même nous écrire.',
      go: 'Écrire quand même', x: 'Fermer', lg: 'Information indicative. Pas une offre au public. Le capital peut être perdu.', k: 'Budget'},
    de: {t: 'Bevor Sie uns schreiben', b: 'Dies ist eine private Gelegenheit zur Unternehmensbeteiligung: 49 % eines laufenden Wellness-Betriebs in Ubud, Bali, für 250.000 USD.', g: "THE FACES PARTNERS bietet private Beteiligungen an laufenden und neuen Spas auf Bali ab 250.000 USD.", gla: "Danke. Diese Gelegenheiten beginnen bei 250.000 USD. Wenn Sie künftig kleinere Projekte interessieren, können Sie uns trotzdem schreiben.",
      n: 'Es ist kein Stellenangebot und keine Spa-Buchung. Behandlungen buchen Sie unter', q: 'Bitte bestätigen Sie Ihr Budget für diese Beteiligung:',
      a: 'Unter 250.000 USD', bb: '250.000 bis 500.000 USD', c: 'Über 500.000 USD', d: 'Ich möchte zuerst die Finanzinformationen erhalten',
      la: 'Danke. Diese Gelegenheit beginnt bei 250.000 USD. Wenn Sie künftig kleinere Projekte interessieren, können Sie uns trotzdem schreiben.',
      go: 'Trotzdem schreiben', x: 'Schließen', lg: 'Unverbindliche Information. Kein öffentliches Angebot. Kapital kann verloren gehen.', k: 'Budget'},
    hi: {t: 'हमें लिखने से पहले', b: 'यह एक निजी व्यवसाय अधिग्रहण अवसर है: उबुद, बाली में चल रहे वेलनेस व्यवसाय का 49% हिस्सा, 2,50,000 अमेरिकी डॉलर (USD 250,000) में।', g: "THE FACES PARTNERS बाली में चल रहे और नए स्पा में निजी हिस्सेदारी प्रदान करता है, USD 250,000 से शुरू।", gla: "धन्यवाद। ये अवसर USD 250,000 से शुरू होते हैं। यदि भविष्य में छोटी परियोजनाओं में आपकी रुचि हो, तो आप फिर भी हमें लिख सकते हैं।",
      n: 'यह नौकरी का प्रस्ताव या स्पा बुकिंग नहीं है। ट्रीटमेंट बुक करने के लिए देखें', q: 'कृपया इस अधिग्रहण के लिए अपना बजट बताएं:',
      a: 'USD 250,000 से कम', bb: 'USD 250,000 से 500,000', c: 'USD 500,000 से अधिक', d: 'मैं पहले वित्तीय जानकारी प्राप्त करना चाहता/चाहती हूँ',
      la: 'धन्यवाद। यह अवसर USD 250,000 से शुरू होता है। यदि भविष्य में छोटी परियोजनाओं में आपकी रुचि हो, तो आप फिर भी हमें लिख सकते हैं।',
      go: 'फिर भी लिखें', x: 'बंद करें', lg: 'केवल जानकारी के लिए। यह सार्वजनिक प्रस्ताव नहीं है। पूंजी खो सकती है।', k: 'बजट'},
    id: {t: 'Sebelum menghubungi kami', b: 'Ini adalah peluang akuisisi bisnis secara privat: 49% dari bisnis wellness yang sudah beroperasi di Ubud, Bali, seharga USD 250.000.', g: "THE FACES PARTNERS menawarkan kepemilikan saham privat di spa yang sudah beroperasi maupun spa baru di Bali, mulai USD 250.000.", gla: "Terima kasih. Peluang ini dimulai dari USD 250.000. Jika Anda tertarik pada proyek yang lebih kecil di masa depan, Anda tetap bisa menghubungi kami.",
      n: 'Ini bukan lowongan kerja dan bukan reservasi spa. Untuk memesan perawatan, kunjungi', q: 'Mohon konfirmasi anggaran Anda untuk akuisisi ini:',
      a: 'Di bawah USD 250.000', bb: 'USD 250.000 sampai 500.000', c: 'Di atas USD 500.000', d: 'Saya ingin menerima informasi keuangan terlebih dahulu',
      la: 'Terima kasih. Peluang ini dimulai dari USD 250.000. Jika Anda tertarik pada proyek yang lebih kecil di masa depan, Anda tetap bisa menghubungi kami.',
      go: 'Tetap hubungi', x: 'Tutup', lg: 'Informasi awal. Bukan penawaran umum. Modal dapat hilang.', k: 'Anggaran'}
  };
  var CODE = {a: 'A · below USD 250,000', bb: 'B · USD 250,000-500,000', c: 'C · above USD 500,000', d: 'D · financial information first'};

  function base(v) { v = String(v || '').toLowerCase().split(/[-_]/)[0]; if (v === 'in') v = 'id'; return L[v] ? v : ''; }
  function lang() {
    var v = '', e = document.querySelector('#tful[data-lang]');
    if (e) v = base(e.getAttribute('data-lang'));
    if (!v) { e = document.getElementById('tfl-lang'); if (e) v = base(e.value); }
    if (!v) v = base(document.documentElement.lang);
    var nav = base((navigator.languages || [navigator.language || ''])[0]);
    if (nav === 'hi' || nav === 'id') { if (!v || v === 'en') v = nav; }
    return v || 'en';
  }
  function push(ev, o) { try { o = o || {}; o.event = ev; (window.dataLayer = window.dataLayer || []).push(o); } catch (x) {} }
  function target(a) {
    var h = a.getAttribute('href') || '';
    if (h.indexOf('wa.me/' + WA) > -1 || h.indexOf('phone=' + WA) > -1) return 'wa';
    if (h.indexOf('t.me/' + TG) > -1) return 'tg';
    return '';
  }
  function withBudget(h, line) {
    var m = h.match(/([?]|&)text=([^&]*)/);
    if (m) {
      var t = decodeURIComponent(m[2].replace(/\+/g, ' '));
      return h.replace(m[0], m[1] + 'text=' + encodeURIComponent(t + '\n\n' + line));
    }
    return h + (h.indexOf('?') > -1 ? '&' : '?') + 'text=' + encodeURIComponent(line);
  }
  function open(u) { var w = null; try { w = window.open(u, '_blank', 'noopener'); } catch (x) {} if (!w) location.href = u; }

  var css = '.tfg-o{position:fixed;inset:0;z-index:2147483000;background:rgba(10,16,13,.62);display:flex;align-items:center;justify-content:center;padding:16px;font-family:Montserrat,Arial,sans-serif}' +
    '.tfg-m{background:#F8F7F3;color:#1C241F;max-width:520px;width:100%;max-height:92vh;overflow:auto;border-radius:22px;box-shadow:0 30px 80px rgba(0,0,0,.35);padding:28px 26px 22px;position:relative}' +
    '.tfg-m h3{font-size:22px;font-weight:500;margin:0 34px 10px 0;line-height:1.25;color:#1C241F}' +
    '.tfg-m p{font-size:15px;line-height:1.55;margin:0 0 10px;color:#3B433D}' +
    '.tfg-m .tfg-n{font-size:13.5px;color:#5F665F}.tfg-m .tfg-n a{color:#263A30;font-weight:600}' +
    '.tfg-m .tfg-q{font-weight:600;color:#1C241F;margin-top:14px}' +
    '.tfg-m button.tfg-b{display:block;width:100%;text-align:left;font:500 15px Montserrat,Arial,sans-serif;color:#1C241F;background:#fff;border:1.5px solid #DDDCD5;border-radius:14px;padding:13px 16px;margin:8px 0;cursor:pointer}' +
    '.tfg-m button.tfg-b:hover,.tfg-m button.tfg-b:focus-visible{border-color:#B29A70;outline:none;background:#FBF8F2}' +
    '.tfg-m button.tfg-b b{display:inline-block;min-width:26px;color:#8C744A}' +
    '.tfg-m .tfg-l{font-size:12px;color:#7A807A;margin:12px 0 0}' +
    '.tfg-m .tfg-x{position:absolute;top:14px;right:14px;width:36px;height:36px;border-radius:50%;border:0;background:#EFEDE6;color:#1C241F;font-size:20px;line-height:36px;cursor:pointer}' +
    '.tfg-m .tfg-row{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}' +
    '.tfg-m .tfg-p{flex:1;min-width:150px;font:600 14px Montserrat,Arial,sans-serif;border-radius:999px;padding:13px 18px;cursor:pointer;border:1.5px solid #263A30}' +
    '.tfg-m .tfg-p.go{background:#263A30;color:#fff}.tfg-m .tfg-p.no{background:transparent;color:#263A30}' +
    '.tfg-m[dir=rtl] .tfg-x{right:auto;left:14px}.tfg-m[dir=rtl] h3{margin:0 0 10px 34px}.tfg-m[dir=rtl] button.tfg-b{text-align:right}';

  function show(a, kind) {
    var lg = lang(), T = L[lg], href = a.getAttribute('href') || '';
    var ubud = /ubud/i.test(location.pathname) || !!document.getElementById('tful');
    var TB = ubud ? T.b : T.g, TLA = ubud ? T.la : T.gla;
    if (!document.getElementById('tfg-css')) { var st = document.createElement('style'); st.id = 'tfg-css'; st.textContent = css; document.head.appendChild(st); }
    var o = document.createElement('div'); o.className = 'tfg-o';
    var m = document.createElement('div'); m.className = 'tfg-m'; m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true'); m.setAttribute('lang', lg);
    if (lg === 'ar') m.setAttribute('dir', 'rtl');
    function close() { if (o.parentNode) o.parentNode.removeChild(o); document.removeEventListener('keydown', esc, true); try { a.focus(); } catch (x) {} }
    function esc(e) { if (e.key === 'Escape') close(); }
    function el(tag, cls, txt) { var x = document.createElement(tag); if (cls) x.className = cls; if (txt) x.textContent = txt; return x; }
    function choose(key) {
      push('thefaces_wa_qualify', {answer: key.toUpperCase().charAt(0), channel: kind, lang: lg});
      var line = T.k + ': ' + T[key] + ' (' + CODE[key] + ')';
      var url = kind === 'wa' ? withBudget(href, line) : href;
      if (key === 'a') {
        m.innerHTML = '';
        m.appendChild(xb);
        m.appendChild(el('h3', '', T.t));
        m.appendChild(el('p', '', TLA));
        var row = el('div', 'tfg-row'), g = el('button', 'tfg-p go', T.go), n = el('button', 'tfg-p no', T.x);
        g.type = 'button'; n.type = 'button';
        g.onclick = function () { push(kind === 'wa' ? 'thefaces_whatsapp_click' : 'thefaces_telegram_click', {cta: 'gate_' + kind, answer: 'A'}); close(); open(url); };
        n.onclick = close;
        row.appendChild(g); row.appendChild(n); m.appendChild(row);
        g.focus();
        return;
      }
      push(kind === 'wa' ? 'thefaces_whatsapp_click' : 'thefaces_telegram_click', {cta: 'gate_' + kind, answer: key.toUpperCase().charAt(0)});
      close(); open(url);
    }
    var xb = el('button', 'tfg-x', '×'); xb.type = 'button'; xb.setAttribute('aria-label', T.x); xb.onclick = close;
    m.appendChild(xb);
    m.appendChild(el('h3', '', T.t));
    m.appendChild(el('p', '', TB));
    var n = el('p', 'tfg-n', T.n + ' '), ln = el('a', '', 'thefacesbali.com');
    ln.href = 'https://thefacesbali.com/'; ln.target = '_blank'; ln.rel = 'noopener';
    n.appendChild(ln); n.appendChild(document.createTextNode('.')); m.appendChild(n);
    m.appendChild(el('p', 'tfg-q', T.q));
    var first = null;
    ['a', 'bb', 'c', 'd'].forEach(function (k, i) {
      var b = el('button', 'tfg-b'); b.type = 'button';
      var s = el('b', '', 'ABCD'.charAt(i) + '.'); b.appendChild(s); b.appendChild(document.createTextNode(' ' + T[k]));
      b.onclick = function () { choose(k); };
      m.appendChild(b); if (!first) first = b;
    });
    m.appendChild(el('p', 'tfg-l', T.lg));
    o.appendChild(m);
    o.addEventListener('click', function (e) { if (e.target === o) close(); });
    document.addEventListener('keydown', esc, true);
    document.body.appendChild(o);
    m.setAttribute('tabindex', '-1'); m.style.outline = 'none'; try { m.focus(); } catch (x) {}
  }

  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var kind = target(a);
    if (!kind) return;
    if (a.closest('.tfg-o')) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    show(a, kind);
  }, true);
})();
