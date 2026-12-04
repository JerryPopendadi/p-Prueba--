"""Builds WPCODE-contact-bar-whatsapp-telegram.html: one WPCode snippet (HTML, Site Wide Footer) with
- the site-wide contact bar exactly as it is live (contact-bar-live-base.html, copied from WPCode on 3 Dec 2026),
  plus a Telegram option (@thefaces2025) with the same consent step as WhatsApp,
- the WhatsApp + Telegram fix (wa_fix.sitewide_snippet): investor number, project/language messages, origin.
Run: python3 build_contact_bar.py"""
import os, sys
d = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, d)
import wa_fix

s = open(os.path.join(d, 'contact-bar-live-base.html'), encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)


# header
rep(s[:s.index('-->') + 3], '''<!-- THE FACES · Site-wide contact bar · v2 + Telegram · 10 languages
     Options: Book a call (calendar) · Send a request (Forminator form 703) · WhatsApp · Telegram · Call · Email
     Also contains the WhatsApp + Telegram fix: investor WhatsApp +62 821 4708 7927, Telegram @thefaces2025,
     prefilled message per project, language and visitor origin.
     Forminator 703 is printed hidden on every page by the existing WPCode PHP snippet. Keep that PHP snippet active.
     Install: WordPress → WPCode → HTML snippet → Site Wide Footer. It REPLACES the previous contact-bar snippet.
     Do not also activate the separate "WhatsApp + Telegram contact fix" snippet: it is included here.
-->''')

# typo in the Spanish "Call" label
rep("'Ll am ar',", "'Llamar',")

# consent text: Telegram is a new data recipient
for a, b in [
    ("including its transfer to Google and WhatsApp (Meta) when I use them.", "including its transfer to Google, WhatsApp (Meta) and Telegram when I use them."),
    ("incluida su transferencia a Google y WhatsApp (Meta) cuando los uso.", "incluida su transferencia a Google, WhatsApp (Meta) y Telegram cuando los uso."),
    ("включая их передачу Google и WhatsApp (Meta)", "включая их передачу Google, WhatsApp (Meta) и Telegram"),
    ("зокрема їх передачу Google і WhatsApp (Meta)", "зокрема їх передачу Google, WhatsApp (Meta) і Telegram"),
    ("y compris leur transfert à Google et WhatsApp (Meta)", "y compris leur transfert à Google, WhatsApp (Meta) et Telegram"),
    ("利用時のGoogleおよびWhatsApp（Meta）への移転を含む", "利用時のGoogle、WhatsApp（Meta）およびTelegramへの移転を含む"),
    ("在我使用 Google 和 WhatsApp（Meta）时", "在我使用 Google、WhatsApp（Meta）和 Telegram 时"),
    ("ไปยัง Google และ WhatsApp (Meta)", "ไปยัง Google, WhatsApp (Meta) และ Telegram"),
    ("transfer ke Google dan WhatsApp (Meta)", "transfer ke Google, WhatsApp (Meta), dan Telegram"),
    ("cho Google và WhatsApp (Meta)", "cho Google, WhatsApp (Meta) và Telegram"),
]:
    rep(a, b)

# configuration
rep("  whatsapp:'6282147087927',\n", "  whatsapp:'6282147087927',\n\n  telegram:'thefaces2025',\n")

# Telegram icon (paper plane) and colour
rep("\ntel:'<svg", "\ntg:'<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M21.2 4.1 2.9 11.2c-.8.3-.8 1.4 0 1.7l4.6 1.6 1.7 5.4c.2.6 1 .8 1.5.3l2.6-2.4 4.8 3.5c.6.4 1.4.1 1.5-.6l3-15.3c.2-.9-.6-1.6-1.4-1.3z\"/><path d=\"m7.5 14.5 10-7.2-7.4 8.2\"/></svg>',\n\ntel:'<svg")
rep("#tfc .tfc-i svg{", "#tfc .tfc-o[data-a=telegram] .tfc-i{\n background:#e8f4fb;\n color:#1d8ccc\n}\n\n#tfc .tfc-i svg{")

# where the visitor comes from: page + campaign (or Google Ads / Meta / referring site)
rep("function render(){", """function origin(){
 var w=location.host+location.pathname;
 try{
  var q=new URLSearchParams(location.search);
  var c=[q.get('utm_source'),q.get('utm_medium'),q.get('utm_campaign')].filter(Boolean).join(' / ');
  if(!c&&attr.utm_source)c=[attr.utm_source,attr.utm_medium,attr.utm_campaign].filter(Boolean).join(' / ');
  if(c)w+=' · '+c;
  else if(q.get('gclid')||attr.gclid)w+=' · google ads';
  else if(q.get('fbclid'))w+=' · meta';
  else{var r=document.referrer&&new URL(document.referrer).host;if(r&&r!==location.host)w+=' · '+r}
 }catch(e){}
 return w;
}

function render(){""")

# WhatsApp message gets the origin; Telegram option right after WhatsApp
rep("  '?text='+encodeURIComponent(t[11])+\n", "  '?text='+encodeURIComponent(t[11]+'\\n— '+origin())+\n")
rep(" var row='';", """ if(CONFIG.telegram){
  h+='<a class="tfc-o" data-a="telegram" href="https://t.me/'+
  CONFIG.telegram.replace(/^@/,'')+
  '?text='+encodeURIComponent(t[11]+'\\n— '+origin())+
  '" target="_blank" rel="noopener">'+
  '<span class="tfc-i">'+I.tg+'</span>'+
  '<span><span class="tfc-t">Telegram</span>'+
  '<span class="tfc-s">'+esc(t[7])+'</span></span>'+
  '</a>';
 }

 var row='';""")

# privacy notice under the request form (Forminator 703 itself is not touched)
rep("'<ul class=\"tfc-trust\"><li></li><li></li><li></li></ul>'+\n",
    "'<ul class=\"tfc-trust\"><li></li><li></li><li></li></ul>'+\n'<p class=\"tfc-pn\"></p>'+\n")
rep("#tfc-modal .tfc-cal{", """#tfc-modal .tfc-pn{
 margin:12px 0 0;
 font-size:11.5px;
 line-height:1.45;
 color:#5f6368;
 text-align:center
}

#tfc-modal .tfc-pn a{
 color:inherit;
 text-decoration:underline
}

#tfc-modal .tfc-cal{""")
PN = {
    'en': "We use your details only to reply to your request and never sell them. The form is protected by Google reCAPTCHA. Details: {p}.",
    'es': "Usamos sus datos solo para responder a su solicitud y nunca los vendemos. El formulario está protegido por Google reCAPTCHA. Más información: {p}.",
    'ru': "Мы используем ваши данные только для ответа на запрос и никогда их не продаём. Форма защищена Google reCAPTCHA. Подробнее — в {p}.",
    'uk': "Ми використовуємо ваші дані лише для відповіді на запит і ніколи їх не продаємо. Форму захищено Google reCAPTCHA. Докладніше — у тексті {p}.",
    'fr': "Nous utilisons vos données uniquement pour répondre à votre demande et ne les vendons jamais. Le formulaire est protégé par Google reCAPTCHA. Plus d’informations : {p}.",
    'ja': "ご入力いただいた情報はお問い合わせへの回答にのみ使用し、販売することはありません。本フォームはGoogle reCAPTCHAで保護されています。詳細：{p}",
    'zh': "我们仅将您的信息用于回复您的请求，绝不出售。本表单受 Google reCAPTCHA 保护。详情请见：{p}。",
    'th': "เราใช้ข้อมูลของคุณเพื่อตอบกลับคำขอเท่านั้นและจะไม่ขายข้อมูล แบบฟอร์มนี้ได้รับการปกป้องโดย Google reCAPTCHA รายละเอียด: {p}",
    'id': "Kami hanya menggunakan data Anda untuk menjawab permintaan Anda dan tidak pernah menjualnya. Formulir ini dilindungi oleh Google reCAPTCHA. Selengkapnya: {p}.",
    'vi': "Chúng tôi chỉ dùng thông tin của bạn để trả lời yêu cầu và không bao giờ bán. Biểu mẫu được bảo vệ bởi Google reCAPTCHA. Chi tiết: {p}.",
}
import json
rep(" var cal=modal.querySelector('.tfc-cal');\n", """ var PN=""" + json.dumps(PN, ensure_ascii=False) + """;
 modal.querySelector('.tfc-pn').innerHTML=esc(PN[lang()]||PN.en).replace(
  '{p}',
  '<a href="'+CONFIG.privacyUrl+'" target="_blank" rel="noopener">'+esc(t[13])+'</a>'
 );

 var cal=modal.querySelector('.tfc-cal');
""")

out = s.rstrip('\n') + '\n\n' + wa_fix.sitewide_snippet().strip() + '\n'
assert '82323223433' not in out.replace('(?:62|0)?82323223433', '') and '+34 644 744 557' in out
open(os.path.join(d, 'WPCODE-contact-bar-whatsapp-telegram.html'), 'w', encoding='utf-8').write(out)
print('WPCODE-contact-bar-whatsapp-telegram.html', len(out.encode()))
