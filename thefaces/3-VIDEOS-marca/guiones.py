# -*- coding: utf-8 -*-
"""THE FACES · brand videos ("who we are"): scripts, captions and shots.

One sentence = one line of the ElevenLabs voice-over = one scene of the video.
*text* is shown in gold in the subtitles (the stars are not read aloud).
Change a sentence here and run:  python3 videos_marca.py
The ElevenLabs texts (ELEVENLABS-textos.md) and the subtitles (.srt) are generated from this file.

Shots (shared by the three languages of a video):
  ('v',  'X:file', start)              vertical video, full screen, from `start` seconds
  ('i',  'X:file')                     photo, full screen, slow zoom
  ('lb', 'X:file', start)              horizontal video, centred over a blurred copy of itself
  ('card', ['X:file', ...], {opts})    photo(s) framed on the dark THE FACES background
                                       opts: label (gold label), tag (small chip, e.g. render), cap (small caption)
  X = M media/ of this folder · R Ubud media · A spa site assets · D Ubud deck images · P partners folder
"""

LANGS = ['es', 'en', 'ru']

# numbers are written in words for the voice
SAY = {
    'es': {'49%': 'cuarenta y nueve por ciento'},
    'en': {'49%': 'forty-nine percent'},
    'ru': {'49%': 'сорок девять процентов'},
}

RENDER = {'es': 'Visualización del proyecto', 'en': 'Project visualisation', 'ru': 'Визуализация проекта'}
DESIGN = {'es': 'Diseño interior', 'en': 'Interior design', 'ru': 'Дизайн интерьера'}
FOUNDERS = {'es': 'Anna y Evgenii Dubinin · fundadores', 'en': 'Anna & Evgenii Dubinin · founders',
            'ru': 'Анна и Евгений Дубинины · основатели'}

CONTACT = ['thefacespeace.com', 'WhatsApp +62 821 4708 7927', 'Telegram @thefaces2025']
LEGAL = {
    'es': 'Información orientativa. No es una oferta pública. El beneficio varía y el capital puede perderse.',
    'en': 'Preliminary information. Not a public offer. Profit varies and capital can be lost.',
    'ru': 'Предварительная информация. Не публичная оферта. Прибыль меняется, капитал может быть потерян.',
}

FOUNDERS_CARD = ('card', ['A:founders.webp'], {'cap': FOUNDERS})

VIDEOS = [
  {
    'id': 'V1', 'slug': 'quienes-somos',
    'title': {'es': 'Quiénes somos', 'en': 'Who we are', 'ru': 'Кто мы'},
    'end': {'label': {'es': 'THE FACES · Bali', 'en': 'THE FACES · Bali', 'ru': 'THE FACES · Бали'},
            'cta': {'es': 'Habla con los fundadores', 'en': 'Talk to the founders', 'ru': 'Поговорите с основателями'}},
    'scenes': [
      {'shots': [('v', 'R:ubud-reel-4.mp4', 0.8)],
       'es': 'Hola. Somos *THE FACES*.',
       'en': "Hi. We're *THE FACES*.",
       'ru': 'Здравствуйте. Мы — *THE FACES*.'},
      {'shots': [('v', 'M:rice-terraces.mov', 0.0)],
       'es': 'Abrimos y gestionamos spas en Bali.',
       'en': 'We open and run spas in Bali.',
       'ru': 'Мы открываем спа-салоны на Бали и управляем ими.'},
      {'shots': [('i', 'D:spa-front.jpg'), ('lb', 'A:salon-sanur.mp4', 1.0)],
       'es': 'Hoy tenemos dos funcionando, en *Ubud* y en *Sanur*, con equipo propio y clientes de todo el mundo.',
       'en': 'Today we have two up and running, in *Ubud* and *Sanur*, with our own team and guests from all over the world.',
       'ru': 'Сейчас у нас два салона — в *Убуде* и в *Сануре*, со своей командой и гостями со всего мира.'},
      {'shots': [('v', 'M:guests-day.mp4', 9.5), ('v', 'R:ubud-reel-3.mp4', 1.0), ('v', 'M:foam-ritual.mp4', 12.5)],
       'es': 'Lo que mejor sabemos hacer es que un spa funcione cada día: el equipo, los rituales, los clientes y los números.',
       'en': 'What we do best is make a spa work, every single day: the team, the rituals, the guests and the numbers.',
       'ru': 'Лучше всего мы умеем делать так, чтобы спа работал каждый день: команда, ритуалы, гости и цифры.'},
      {'shots': [('i', 'A:dsc.webp')],
       'es': 'Por eso trabajamos de tres maneras.',
       'en': "That's why we work in three ways.",
       'ru': 'Поэтому мы работаем в трёх форматах.'},
      {'shots': [('v', 'R:ubud-reel-2.mp4', 1.0)],
       'es': 'Puedes *comprar parte de un spa* que ya funciona.',
       'en': 'You can *buy a share of a spa* that already works.',
       'ru': 'Можно *купить долю в спа*, который уже работает.'},
      {'shots': [('card', ['A:waterfall.webp'], {'tag': RENDER})],
       'es': 'Podemos abrir y gestionar *tu propio spa*, llevándote de la mano.',
       'en': 'We can open and run *your own spa*, and walk you through every step.',
       'ru': 'Мы можем открыть и вести *ваш собственный спа* — шаг за шагом, вместе с вами.'},
      {'shots': [('v', 'M:head-spa-pool.mov', 3.0)],
       'es': 'O llevar THE FACES *a tu ciudad o a tu hotel*.',
       'en': 'Or we can bring THE FACES *to your city or your hotel*.',
       'ru': 'Или привезти THE FACES *в ваш город или отель*.'},
      {'shots': [FOUNDERS_CARD],
       'es': 'Escríbenos y te lo contamos con calma, sin compromiso.',
       'en': "Write to us, and we'll tell you everything, calmly and with no obligation.",
       'ru': 'Напишите нам — спокойно всё расскажем, без обязательств.'},
    ],
  },
  {
    'id': 'V2', 'slug': 'gestion-de-la-mano',
    'title': {'es': 'Te llevamos de la mano', 'en': 'We walk you through it', 'ru': 'Ведём вас за руку'},
    'end': {'label': {'es': 'Gestión de spas · Bali', 'en': 'Spa management · Bali', 'ru': 'Управление спа · Бали'},
            'cta': {'es': 'Cuéntanos tu idea', 'en': 'Tell us your idea', 'ru': 'Расскажите о своей идее'}},
    'scenes': [
      {'shots': [('v', 'M:rice-walk.mov', 0.0)],
       'es': '¿Quieres abrir un spa en Bali, pero no sabes por dónde empezar?',
       'en': 'Want to open a spa in Bali, but not sure where to start?',
       'ru': 'Хотите открыть спа на Бали, но не знаете, с чего начать?'},
      {'shots': [('i', 'A:g08-interior.webp')],
       'es': 'Nosotros ya lo hemos hecho. Y lo hacemos *contigo*.',
       'en': "We've done it before. And we'll do it *with you*.",
       'ru': 'Мы уже прошли этот путь. И пройдём его *вместе с вами*.'},
      {'shots': [('v', 'P:ubud-aerial-sin-coming-soon.mp4', 3.0)],
       'es': 'Buscamos el local y revisamos el contrato.',
       'en': 'We find the location and check the lease.',
       'ru': 'Найдём помещение и проверим договор аренды.'},
      {'shots': [('i', 'D:spa-front.jpg')],
       'es': 'Te acompañamos con los permisos y con la empresa.',
       'en': 'We guide you through the permits and setting up the company.',
       'ru': 'Поможем с разрешениями и регистрацией компании.'},
      {'shots': [('card', ['D:design-upper-1.jpg', 'D:design-upper-2.jpg'], {'tag': DESIGN}), ('v', 'R:ubud-reel-3.mp4', 0.5)],
       'es': 'Diseñamos el spa, formamos al equipo y lo abrimos.',
       'en': 'We design the spa, train the team and open the doors.',
       'ru': 'Создадим дизайн, обучим команду и откроем салон.'},
      {'shots': [('v', 'M:guests-day.mp4', 0.5), ('v', 'M:guests-day.mp4', 24.0)],
       'es': 'Y después lo gestionamos *día a día*.',
       'en': 'And then we run it, *day by day*.',
       'ru': 'А потом будем *управлять им каждый день*.'},
      {'shots': [('v', 'M:rice-fields.mov', 0.0)],
       'es': 'Tú no tienes que estar aquí: cada mes recibes un informe con *los números reales*.',
       'en': "You don't need to be here: every month you get a report with *the real numbers*.",
       'ru': 'Вам не нужно быть здесь: каждый месяц вы получаете отчёт с *реальными цифрами*.'},
      {'shots': [('v', 'R:ubud-reel-1.mp4', 0.5)],
       'es': 'Nuestro trabajo es que *tu spa funcione*.',
       'en': 'Our job is to make *your spa work*.',
       'ru': 'Наша задача — чтобы *ваш спа работал*.'},
      {'shots': [FOUNDERS_CARD],
       'es': 'Hablemos de tu idea.',
       'en': "Let's talk about your idea.",
       'ru': 'Расскажите нам о своей идее.'},
    ],
  },
  {
    'id': 'V3', 'slug': 'compra-un-spa-que-ya-funciona',
    'title': {'es': 'Compra un spa que ya funciona', 'en': 'Buy into a spa that already works', 'ru': 'Купите долю в работающем спа'},
    'end': {'label': {'es': 'Spas que ya funcionan', 'en': 'Spas that already work', 'ru': 'Спа, которые уже работают'},
            'cta': {'es': 'Pide el dossier', 'en': 'Request the details', 'ru': 'Запросите презентацию'}},
    'scenes': [
      {'shots': [('v', 'P:ubud-aerial-sin-coming-soon.mp4', 6.0)],
       'es': '¿Y si, en vez de empezar de cero, entras en un spa *que ya funciona*?',
       'en': 'What if, instead of starting from zero, you stepped into a spa *that already works*?',
       'ru': 'А что, если не начинать с нуля, а войти в спа, *который уже работает*?'},
      {'shots': [('i', 'D:spa-front.jpg'), ('i', 'A:dsc.webp')],
       'es': 'En THE FACES puedes *comprar una parte* de nuestros spas en Bali.',
       'en': 'At THE FACES, you can *buy a share* of our spas in Bali.',
       'ru': 'В THE FACES можно *купить долю* в наших спа-салонах на Бали.'},
      {'shots': [('v', 'R:ubud-reel-2.mp4', 3.0), ('v', 'R:ubud-reel-3.mp4', 2.5)],
       'es': 'Ya están abiertos, con clientes reales y un equipo formado.',
       'en': "They're already open, with real guests and a trained team.",
       'ru': 'Они уже открыты: настоящие гости и обученная команда.'},
      {'shots': [('card', ['D:spa-room.jpg'], {'label': '49% · THE FACES Ubud'})],
       'es': 'Ahora mismo, por ejemplo, el *49%* de THE FACES Ubud.',
       'en': 'Right now, for example: *49%* of THE FACES Ubud.',
       'ru': 'Сейчас, например, — *49%* салона THE FACES в Убуде.'},
      {'shots': [('v', 'R:ubud-reel-1.mp4', 3.0), ('v', 'M:guests-day.mp4', 15.0)],
       'es': 'Nosotros seguimos llevando el spa. Tú recibes tu parte del beneficio, *según los resultados reales*.',
       'en': 'We keep running the spa. You get your share of the profit, *based on actual results*.',
       'ru': 'Мы продолжаем управлять салоном. Вы получаете свою долю прибыли *по фактическим результатам*.'},
      {'shots': [('v', 'M:guests-day.mp4', 0.5), ('v', 'R:ubud-reel-4.mp4', 2.5)],
       'es': 'Antes de decidir, ven a verlo, revisa los documentos y habla con nosotros.',
       'en': 'Before you decide, come and see it, review the documents and talk to us.',
       'ru': 'Прежде чем решать, приезжайте посмотреть, изучите документы и поговорите с нами.'},
      {'shots': [('v', 'M:guests-day.mp4', 24.0)],
       'es': 'Sin prisas y con todo sobre la mesa.',
       'en': 'No rush, and everything on the table.',
       'ru': 'Без спешки, всё открыто.'},
      {'shots': [FOUNDERS_CARD],
       'es': 'Escríbenos y te enviamos toda la información.',
       'en': "Write to us, and we'll send you all the details.",
       'ru': 'Напишите нам — пришлём всю информацию.'},
    ],
  },
  {
    'id': 'V4', 'slug': 'the-faces-en-tu-ciudad',
    'title': {'es': 'THE FACES en tu ciudad o tu hotel', 'en': 'THE FACES in your city or hotel', 'ru': 'THE FACES в вашем городе или отеле'},
    'end': {'label': {'es': 'THE FACES en tu ciudad', 'en': 'THE FACES in your city', 'ru': 'THE FACES в вашем городе'},
            'cta': {'es': 'Cuéntanos tu proyecto', 'en': 'Tell us about your project', 'ru': 'Расскажите о проекте'}},
    'scenes': [
      {'shots': [('v', 'M:head-spa-pool.mov', 0.5)],
       'es': '¿Tienes un hotel, un local o un proyecto, y quieres un spa *que la gente recuerde*?',
       'en': 'Have a hotel, a space or a project, and want a spa *people remember*?',
       'ru': 'У вас есть отель, помещение или проект, и вы хотите спа, который *запомнится гостям*?'},
      {'shots': [('lb', 'A:hero-1280.mp4', 1.0)],
       'es': 'Llevamos THE FACES hasta ti.',
       'en': "We'll bring THE FACES to you.",
       'ru': 'Мы привезём THE FACES к вам.'},
      {'shots': [('lb', 'A:hero-1280.mp4', 7.0), ('i', 'A:g09-proc-s.webp'), ('v', 'M:foam-ritual.mp4', 12.0)],
       'es': 'Nuestro concepto de los *cinco elementos*, nuestros rituales y nuestra forma de cuidar a cada cliente.',
       'en': 'Our *five-element* concept, our rituals and the way we care for every guest.',
       'ru': 'Нашу концепцию *пяти стихий*, наши ритуалы и наше отношение к каждому гостю.'},
      {'shots': [('v', 'R:ubud-reel-3.mp4', 3.0), ('i', 'A:g08-interior.webp')],
       'es': 'Formamos a tu equipo, te ayudamos a abrir y seguimos a tu lado.',
       'en': 'We train your team, help you open and stay by your side.',
       'ru': 'Обучим вашу команду, поможем открыться и останемся рядом.'},
      {'shots': [('v', 'M:guests-day.mp4', 27.0)],
       'es': 'Y si quieres, *también lo gestionamos por ti*.',
       'en': "And if you like, *we'll run it for you too*.",
       'ru': 'А если хотите — *возьмём управление на себя*.'},
      {'shots': [('i', 'A:dsc.webp'), ('i', 'A:g04-interior.webp'), ('card', ['A:invest.webp'], {'tag': RENDER})],
       'es': 'Ya lo hacemos en Ubud y en Sanur. El siguiente puede ser *el tuyo*.',
       'en': 'We already do it in Ubud and Sanur. The next one could be *yours*.',
       'ru': 'Мы уже делаем это в Убуде и Сануре. Следующим может стать *ваш салон*.'},
      {'shots': [FOUNDERS_CARD],
       'es': 'Cuéntanos tu proyecto.',
       'en': 'Tell us about your project.',
       'ru': 'Расскажите нам о своём проекте.'},
    ],
  },
]
