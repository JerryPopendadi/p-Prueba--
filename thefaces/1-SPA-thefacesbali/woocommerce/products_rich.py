# Rich product descriptions (EN + RU) built on the THE FACES catalog. Keys = menu ids (thefaces/1-SPA-thefacesbali/src/menu.py).
# Each: lead, benefits (list), ideal, includes (optional list). Five Elements programs are built from the site data.

def P(lead_en, ben_en, ideal_en, lead_ru, ben_ru, ideal_ru, inc_en=None, inc_ru=None):
    return {'en': dict(lead=lead_en, benefits=ben_en, ideal=ideal_en, includes=inc_en or []),
            'ru': dict(lead=lead_ru, benefits=ben_ru, ideal=ideal_ru, includes=inc_ru or [])}

R = {
# ---------- Face massage ----------
'myo': P(
 "Our most requested face massage. The therapist works on the fascia, the thin layer between skin and muscle, across the face, neck and upper back, where most facial tension begins. As the fascia releases, the face lifts and opens.",
 ["Visible lifting effect from the first session", "Less puffiness and softer under-eye bags", "A relaxed jaw and forehead", "Helps with asymmetry, wrinkles and double chin"],
 "Guests who clench their jaw, spend long hours at a screen, or want a visible result before an event.",
 "Наш самый популярный массаж лица. Мастер работает с фасцией — тонким слоем между кожей и мышцами — на лице, шее и верхней части спины, где начинается большая часть напряжения. Когда фасция расслабляется, лицо подтягивается и раскрывается.",
 ["Заметный лифтинг уже после первого сеанса", "Меньше отёков и мешков под глазами", "Расслабленные челюсть и лоб", "Работа с асимметрией, морщинами и вторым подбородком"],
 "Тем, кто сжимает челюсть, много времени проводит за экраном или хочет видимый результат перед событием."),
'sculpt': P(
 "A non-surgical rejuvenation technique born in neurology. Slow, precise and deeply calming, it works on the whole face and its connection with the body, softening expression lines and restoring elasticity.",
 ["Softer expression lines and nasolabial folds", "More elastic, toned skin", "Deep relaxation of the nervous system", "A contour that improves gradually with a course"],
 "A first face massage, and anyone looking for long-term, natural well-ageing.",
 "Нехирургическая техника омоложения, рождённая в неврологии. Медленная, точная и глубоко успокаивающая, она работает со всем лицом и его связью с телом, смягчая мимические морщины и возвращая упругость.",
 ["Мягче мимические морщины и носогубные складки", "Более упругая и подтянутая кожа", "Глубокое расслабление нервной системы", "Овал лица улучшается постепенно, курсом"],
 "Для первого массажа лица и для всех, кто выбирает естественное долгосрочное омоложение."),
'buccal': P(
 "An intra-oral technique: part of the massage is done from inside the cheeks, with gloves, to reach the deep muscles that cannot be reached from outside. Intense, precise and remarkably effective for the lower face.",
 ["A more defined contour and cheekbones", "Deep release of the jaw muscles", "Deep rejuvenation of the lower face"],
 "Jaw tension, a softer lower contour or guests who want a stronger, more sculpting technique.",
 "Интраоральная техника: часть массажа выполняется изнутри щёк, в перчатках, чтобы проработать глубокие мышцы, недоступные снаружи. Интенсивно, точно и очень эффективно для нижней части лица.",
 ["Более чёткий контур и скулы", "Глубокое расслабление жевательных мышц", "Омоложение нижней трети лица"],
 "При напряжении в челюсти, нечётком нижнем контуре и тем, кто хочет более сильную скульптурирующую технику."),
'guasha': P(
 "Tradition and modernity in one ritual. The ancient gua sha stone glides along the face to drain, tone and awaken the skin, combined with modern massage methods for balance and harmony.",
 ["A glowing, rested complexion", "Less morning puffiness", "Toned skin and facial harmony"],
 "A natural glow before an evening out, and guests who love traditional techniques.",
 "Традиция и современность в одном ритуале. Камень гуаша скользит по лицу, дренирует, тонизирует и пробуждает кожу, а современные техники массажа добавляют баланс и гармонию.",
 ["Сияющий, отдохнувший цвет лица", "Меньше утренних отёков", "Тонус кожи и гармония черт"],
 "Для естественного сияния перед вечером и для любителей традиционных техник."),
'love-sig': P(
 "Our own signature ritual for the head, face, neck and décolleté, combining elements of buccal massage and gua sha into one flowing treatment. Created at THE FACES and performed only by our trained masters.",
 ["Visible results after one session", "Head, face, neck and décolleté in one ritual", "Deep relaxation with a sculpting effect"],
 "Guests who want the full THE FACES face experience in one visit.",
 "Наш авторский ритуал для головы, лица, шеи и зоны декольте, объединяющий элементы буккального массажа и гуаша в одну плавную процедуру. Создан в THE FACES и выполняется только нашими мастерами.",
 ["Видимый результат после одного сеанса", "Голова, лицо, шея и декольте в одном ритуале", "Глубокое расслабление со скульптурирующим эффектом"],
 "Тем, кто хочет почувствовать всё лучшее THE FACES за один визит."),
'faces-sig': P(
 "“Sculpting by hand”: lymphatic drainage, myofascial release, deep lifting and buccal massage combined in one signature session. Our answer to injections, done entirely with the hands.",
 ["Defined contours and cheekbones", "Less puffiness", "A lifted, rested face without injections"],
 "Before an important event, or as the signature experience of your stay in Bali.",
 "«Скульптурирование руками»: лимфодренаж, миофасциальное расслабление, глубокий лифтинг и буккальный массаж в одном авторском сеансе. Наш ответ инъекциям, выполненный только руками.",
 ["Чёткий овал и скулы", "Меньше отёков", "Подтянутое, отдохнувшее лицо без инъекций"],
 "Перед важным событием или как главный ритуал вашего отдыха на Бали."),
'author': P(
 "Two advanced face techniques enriched with a hyaluronic acid ampoule and professional tools: facial ball, roller, cryo stick and bulado wand. Lifting and deep hydration in one refined session.",
 ["Lifting and deep hydration", "Plumper, fresher skin", "A professional tool ritual for the face"],
 "Skin dehydrated by sun and air conditioning that also needs lift.",
 "Две продвинутые техники для лица с ампулой гиалуроновой кислоты и профессиональными инструментами: фейс-болом, роликом, крио-стиком и палочкой булао. Лифтинг и глубокое увлажнение за один изысканный сеанс.",
 ["Лифтинг и глубокое увлажнение", "Более наполненная, свежая кожа", "Ритуал с профессиональными инструментами"],
 "Для кожи, обезвоженной солнцем и кондиционерами, которой нужен и лифтинг."),
'hydrolift': P(
 "A treatment that works on the deep layers of the skin and the facial muscles at the same time. Hydration and tone together, for a face that looks fresh and defined.",
 ["Less puffiness", "Better tone and contour", "Fresh, hydrated skin"],
 "Skin tired by sun, sea and air conditioning. Available in Sanur.",
 "Процедура, которая одновременно работает с глубокими слоями кожи и мышцами лица. Увлажнение и тонус вместе — для свежего и чёткого лица.",
 ["Меньше отёков", "Лучше тонус и контур", "Свежая, увлажнённая кожа"],
 "Для кожи, уставшей от солнца, моря и кондиционеров. Доступно в Сануре."),
'hydro-face': P(
 "Hydrolift combined with a face massage: deep hydration and tone, followed by the lifting work of our masters' hands.",
 ["Deep hydration and tone", "A lifted, relaxed face", "Two treatments in one visit"],
 "Before an event or the last days of a holiday. Available in Sanur.",
 "Гидролифтинг в сочетании с массажем лица: глубокое увлажнение и тонус, а затем лифтинг руками наших мастеров.",
 ["Глубокое увлажнение и тонус", "Подтянутое, расслабленное лицо", "Две процедуры за один визит"],
 "Перед событием или в последние дни отпуска. Доступно в Сануре."),
'four-hands': P(
 "Two therapists work at the same time: one on your face, the other on your feet with reflexology. The mind cannot follow both, and lets go completely.",
 ["One of the deepest relaxations on our menu", "Face massage and foot reflexology at once", "Lighter feet and a rested face"],
 "Total switch-off, especially after a flight or a long day of walking. Available in Sanur.",
 "Два мастера работают одновременно: один с лицом, другой — со стопами (рефлексотерапия). Разум не успевает за обоими и полностью отпускает.",
 ["Одно из самых глубоких расслаблений в нашем меню", "Массаж лица и рефлексотерапия стоп одновременно", "Лёгкость в ногах и отдохнувшее лицо"],
 "Для полного отключения, особенно после перелёта или долгого дня на ногах. Доступно в Сануре."),
'candle': P(
 "A short candle ritual that can be added to any treatment, for warmth, aroma and a deeper sense of calm.",
 ["Adds warmth and aroma to your ritual", "Ten minutes of pure calm"],
 "An add-on to any treatment of your visit.",
 "Короткий ритуал со свечой, который можно добавить к любой процедуре — для тепла, аромата и более глубокого покоя.",
 ["Добавляет тепло и аромат ритуалу", "Десять минут чистого покоя"],
 "Дополнение к любой процедуре вашего визита."),
# ---------- Air kiss & foam ----------
'airkiss': P(
 "A hand-whipped amino-acid mousse that cleanses the skin like a cloud. Light, airy and surprisingly deep, it leaves the face clean, soft and luminous.",
 ["Visible glow after one session", "A gentle, deep cleanse", "Soft, fresh skin"],
 "A first visit, or before an evening when you want your skin to glow.",
 "Взбитый вручную мусс на аминокислотах, который очищает кожу, как облако. Лёгкий, воздушный и неожиданно глубокий — лицо становится чистым, мягким и сияющим.",
 ["Видимое сияние после одного сеанса", "Мягкое и глубокое очищение", "Нежная, свежая кожа"],
 "Для первого визита или перед вечером, когда хочется, чтобы кожа сияла."),
'airkiss-sculpt': P(
 "Our signature technique: the Airkiss foam ritual followed by a manual sculpting massage that combines lymphatic drainage, myofascial and buccal work.",
 ["Glow and contour in one ritual", "Less puffiness, a defined face", "Two hours of complete care"],
 "Guests who want both a radiant skin and a sculpted contour.",
 "Наша авторская техника: пенный ритуал Airkiss, а затем ручной скульптурирующий массаж, объединяющий лимфодренаж, миофасциальную и буккальную технику.",
 ["Сияние и контур в одном ритуале", "Меньше отёков, чёткий овал", "Два часа полного ухода"],
 "Тем, кто хочет и сияющую кожу, и скульптурный контур."),
'foamy-back': P(
 "Warm aromatic protein foam covers the back and legs, followed by a massage with heated stones. Warmth, softness and a deep release of tension.",
 ["Deep muscle relaxation", "Warm stones for back and legs", "Soft, nourished skin"],
 "Tired backs and legs after days of travel or activity.",
 "Тёплая ароматная белковая пена покрывает спину и ноги, а затем следует массаж горячими камнями. Тепло, мягкость и глубокое снятие напряжения.",
 ["Глубокое расслабление мышц", "Горячие камни для спины и ног", "Мягкая, напитанная кожа"],
 "Для уставших спины и ног после поездок и активных дней."),
'foamy-dream': P(
 "Our signature foam ritual: the body is wrapped in warm, airy foam during a long and deeply relaxing treatment. A feeling of floating that many guests remember long after Bali.",
 ["A unique, cloud-like experience", "Deep relaxation for body and mind", "Soft, glowing skin"],
 "A special treat, a celebration or the highlight of your holiday.",
 "Наш фирменный пенный ритуал: тело окутывает тёплая воздушная пена во время долгой, глубоко расслабляющей процедуры. Ощущение парения, которое гости вспоминают ещё долго после Бали.",
 ["Уникальное ощущение облака", "Глубокое расслабление тела и разума", "Мягкая, сияющая кожа"],
 "Особый подарок себе, праздник или главный момент отпуска."),
# ---------- Head spa & hair ----------
'water-spa': P(
 "Hair and scalp care created for Bali's tropical climate: scalp scan, gentle scrub, herbal infusions, a massage of the head, neck, shoulders and hands, and Darsonval. Warm water, calm and lightness.",
 ["A clean, balanced scalp", "Soft, light hair after sun and sea", "Release of head, neck and shoulder tension"],
 "A first head spa, and hair tired by sun, salt water and humidity.",
 "Уход за волосами и кожей головы, созданный для тропического климата Бали: диагностика кожи головы, мягкий скраб, травяные настои, массаж головы, шеи, плеч и рук, а также Дарсонваль. Тёплая вода, покой и лёгкость.",
 ["Чистая, сбалансированная кожа головы", "Мягкие, лёгкие волосы после солнца и моря", "Снятие напряжения головы, шеи и плеч"],
 "Для первого хэд-спа и для волос, уставших от солнца, солёной воды и влажности.",
 ["Scalp scan", "Gentle scrub", "Herbal infusions", "Head, neck, shoulder and hand massage", "Darsonval"],
 ["Диагностика кожи головы", "Мягкий скраб", "Травяные настои", "Массаж головы, шеи, плеч и рук", "Дарсонваль"]),
'ayur': P(
 "An Ayurvedic ritual that begins seated, with a short prayer and oils chosen for your constitution. A massage of the head that balances energy and brings inner peace.",
 ["Deep calm and inner peace", "Oils matched to your constitution", "Relief for a busy mind"],
 "Stress, jet lag and guests drawn to Ayurveda.",
 "Аюрведический ритуал, который начинается сидя, с короткой молитвы и масел, подобранных под вашу конституцию. Массаж головы, который уравновешивает энергию и дарит внутренний покой.",
 ["Глубокое спокойствие и внутренний покой", "Масла под вашу конституцию", "Отдых для перегруженного разума"],
 "При стрессе, джетлаге и для тех, кому близка аюрведа."),
'shiro': P(
 "Hair spa therapy, Ayurvedic head massage and a warm stream of oil flowing over the forehead. One of the most profound relaxations we offer: the mind goes quiet and sleep comes easily.",
 ["Deep calm and better sleep", "A quiet, rested mind", "Nourished scalp and hair"],
 "Stress, insomnia, burnout and a mind that never stops.",
 "Хэд-спа, аюрведический массаж головы и тёплая струя масла, льющаяся на лоб. Одно из самых глубоких расслаблений в нашем меню: разум затихает, а сон приходит легко.",
 ["Глубокий покой и лучший сон", "Тихий, отдохнувший разум", "Напитанные кожа головы и волосы"],
 "При стрессе, бессоннице, выгорании и мыслях, которые не останавливаются."),
'shine': P(
 "A hair spa ritual focused on the beauty and shine of hair tired by sun, sea and humidity. Deep care, a relaxing head massage and hair that feels alive again.",
 ["Shine and softness", "Care for sun- and sea-tired hair", "A relaxing head massage"],
 "Long holidays in the sun and guests who want beautiful hair for photos. Available in Ubud.",
 "Ритуал хэд-спа для красоты и блеска волос, уставших от солнца, моря и влажности. Глубокий уход, расслабляющий массаж головы и волосы, которые снова живые.",
 ["Блеск и мягкость", "Уход за волосами после солнца и моря", "Расслабляющий массаж головы"],
 "Для долгого отдыха на солнце и красивых волос на фото. Доступно в Убуде."),
'hair-face': P(
 "Water detox hair spa and a face massage in one session: a light head, a clean scalp and a rested face.",
 ["Head spa and face massage in one visit", "Lightness and calm", "A fresh, rested face"],
 "Guests who want the complete head-and-face reset.",
 "Водный детокс хэд-спа и массаж лица за один визит: лёгкая голова, чистая кожа головы и отдохнувшее лицо.",
 ["Хэд-спа и массаж лица за один визит", "Лёгкость и спокойствие", "Свежее, отдохнувшее лицо"],
 "Тем, кто хочет полностью перезагрузить голову и лицо."),
'detox-myo': P(
 "Detox hair spa followed by our myofascial facial massage. The scalp is cleansed and nourished, then the face is lifted by releasing the fascia.",
 ["Scalp care and visible lift", "Release of tension from head to jaw", "Two signature treatments in one ritual"],
 "Before an event, or when you want the strongest visible result. Available in Sanur.",
 "Детокс хэд-спа, а затем наш миофасциальный массаж лица. Кожа головы очищается и напитывается, а лицо подтягивается за счёт расслабления фасции.",
 ["Уход за кожей головы и заметный лифтинг", "Снятие напряжения от головы до челюсти", "Две авторские процедуры в одном ритуале"],
 "Перед событием или когда нужен максимальный видимый результат. Доступно в Сануре."),
'detox-sculpt': P(
 "Detox hair spa followed by our sculptural face massage: deep calm for the nervous system and a gradually redefined contour.",
 ["Deep calm and scalp care", "Softer lines, more elastic skin", "Three hours of unhurried care"],
 "Guests who want a long, slow ritual. Available in Sanur.",
 "Детокс хэд-спа, а затем наш скульптурный массаж лица: глубокий покой для нервной системы и постепенно обновлённый овал.",
 ["Глубокий покой и уход за кожей головы", "Мягче морщины, упругая кожа", "Три часа неспешного ухода"],
 "Тем, кто хочет долгий, медленный ритуал. Доступно в Сануре."),
'kids': P(
 "A gentle head spa designed for children: warm water, a soft massage and a calm, playful atmosphere, so the whole family can enjoy THE FACES.",
 ["Gentle and adapted to children", "A calm, happy experience", "Clean, soft hair"],
 "Families visiting together. Available in Ubud.",
 "Мягкий хэд-спа для детей: тёплая вода, нежный массаж и спокойная, игровая атмосфера — чтобы вся семья могла насладиться THE FACES.",
 ["Мягко и адаптировано для детей", "Спокойный, радостный опыт", "Чистые, мягкие волосы"],
 "Для семей, которые приходят вместе. Доступно в Убуде."),
# ---------- Cleansing & care ----------
'atraumatic': P(
 "A gentle multi-step facial cleansing: thermal mask, light acid and enzyme peels, care for your skin type, and cryomassage or LED if indicated. Deep cleansing without leaving the skin red for days.",
 ["Clean, clear pores", "Gentle on sensitive skin", "Care adapted to your skin type"],
 "Sensitive skin and a first professional cleansing.",
 "Мягкая многоэтапная чистка лица: термомаска, лёгкие кислотные и энзимные пилинги, уход по типу кожи, а также криомассаж или LED при показаниях. Глубокое очищение без покраснения на несколько дней.",
 ["Чистые поры", "Бережно для чувствительной кожи", "Уход по вашему типу кожи"],
 "Для чувствительной кожи и первой профессиональной чистки.",
 ["Thermal mask", "Light acid and enzyme peels", "Care for your skin type", "Cryomassage or LED if indicated"],
 ["Термомаска", "Лёгкие кислотные и энзимные пилинги", "Уход по типу кожи", "Криомассаж или LED при показаниях"]),
'vacuum': P(
 "Thermal mask, peels, vacuum cleansing and care for your skin type. A soft vacuum lifts impurities from the pores for a clean, even surface.",
 ["Clearer pores and fewer blackheads", "A smooth, even skin", "Care for your skin type"],
 "Combination skin with congested pores after sun, sweat and sunscreen.",
 "Термомаска, пилинги, вакуумная чистка и уход по типу кожи. Мягкий вакуум вытягивает загрязнения из пор — поверхность кожи становится чистой и ровной.",
 ["Чистые поры, меньше чёрных точек", "Гладкая, ровная кожа", "Уход по типу кожи"],
 "Для комбинированной кожи с забитыми порами после солнца, пота и SPF."),
'ultra': P(
 "Thermal mask, peels, ultrasonic cleansing and care for your skin type. Gentle vibrations exfoliate and cleanse without friction.",
 ["A fresh, even surface", "Gentle exfoliation without friction", "Care for your skin type"],
 "Dull skin and guests who prefer a gentle device cleansing.",
 "Термомаска, пилинги, ультразвуковая чистка и уход по типу кожи. Мягкие вибрации отшелушивают и очищают без трения.",
 ["Свежая, ровная поверхность кожи", "Мягкое отшелушивание без трения", "Уход по типу кожи"],
 "Для тусклой кожи и тех, кто предпочитает мягкую аппаратную чистку."),
'combo': P(
 "Our most complete facial cleansing: device and manual cleansing in five stages, for skin that needs a full reset.",
 ["A full reset for congested skin", "Device and manual methods combined", "Visibly clearer skin"],
 "Congested skin and guests who want the most thorough cleansing.",
 "Наша самая полная чистка лица: аппаратная и мануальная чистка в пять этапов — для кожи, которой нужна полная перезагрузка.",
 ["Полная перезагрузка для проблемной кожи", "Сочетание аппаратных и ручных методов", "Заметно более чистая кожа"],
 "Для забитой кожи и тех, кто хочет максимально тщательное очищение."),
'hydra': P(
 "Deep hydration for skin tired by sun, sea and air conditioning. The skin drinks in moisture and returns soft, plump and luminous.",
 ["Soft, plump skin", "A luminous complexion", "Comfort after sun and air conditioning"],
 "Dehydrated skin during or after a holiday in Bali.",
 "Глубокое увлажнение для кожи, уставшей от солнца, моря и кондиционеров. Кожа напитывается влагой и становится мягкой, упругой и сияющей.",
 ["Мягкая, упругая кожа", "Сияющий цвет лица", "Комфорт после солнца и кондиционеров"],
 "Для обезвоженной кожи во время или после отдыха на Бали."),
'oxy': P(
 "Serum is delivered into the skin with gas pressure, without needles, for deep nutrition and hydration. The skin looks fresh and rested.",
 ["Nutrition and hydration without needles", "A fresh, rested complexion", "Comfortable and gentle"],
 "Dull, tired skin and guests who want a radiant result.",
 "Сыворотка доставляется в кожу под давлением газа, без игл, для глубокого питания и увлажнения. Кожа выглядит свежей и отдохнувшей.",
 ["Питание и увлажнение без игл", "Свежий, отдохнувший цвет лица", "Комфортно и мягко"],
 "Для тусклой, уставшей кожи и сияющего результата."),
'cryo': P(
 "A low-temperature treatment for the face that calms swelling, redness and visible capillaries. Cool, refreshing and toning.",
 ["Less swelling and redness", "Toned, refreshed skin", "Calms visible capillaries"],
 "Puffiness, redness and skin that feels hot after the sun has calmed.",
 "Процедура низкими температурами для лица, которая уменьшает отёки, покраснения и видимые капилляры. Прохладно, освежающе и тонизирующе.",
 ["Меньше отёков и покраснений", "Подтянутая, освежённая кожа", "Успокаивает видимые капилляры"],
 "При отёках, покраснении и коже, которая «горит» (после того как солнечный ожог прошёл)."),
'lymph-glow': P(
 "A lymphatic glow facial: light, rhythmic movements that help the face release excess fluid, for a fresher, de-puffed and luminous result.",
 ["A de-puffed, defined face", "A fresh, luminous complexion", "Deeply relaxing"],
 "The morning before an event and faces swollen by heat and salt. Available in Ubud.",
 "Лимфодренажный уход для лица: лёгкие ритмичные движения помогают лицу избавиться от лишней жидкости — для свежего, сияющего результата без отёков.",
 ["Лицо без отёков, чёткий овал", "Свежий, сияющий цвет лица", "Глубоко расслабляет"],
 "Утром перед событием и для лица, отёкшего от жары и соли. Доступно в Убуде."),
# ---------- Packages ----------
'water-airkiss': P(
 "Water spa therapy with detox hair spa and our Airkiss Detox Ritual in one visit: a clean, light scalp and a glowing face.",
 ["Head spa and Airkiss glow together", "Lightness for the head, glow for the face", "Two favourites in one visit"],
 "A first visit when you want to try our two most loved rituals.",
 "Водная спа-терапия с детокс хэд-спа и наш ритуал Airkiss Detox за один визит: чистая, лёгкая кожа головы и сияющее лицо.",
 ["Хэд-спа и сияние Airkiss вместе", "Лёгкость для головы, сияние для лица", "Два любимых ритуала за один визит"],
 "Для первого визита, если хочется попробовать два наших самых любимых ритуала."),
'3in1': P(
 "Head massage, face massage and hair spa combined in one session: a complete reset from the scalp to the jawline.",
 ["Head, face and hair in one visit", "Deep relaxation and a rested face", "Great value for a complete ritual"],
 "Guests short on time who want everything at once.",
 "Массаж головы, массаж лица и хэд-спа в одном сеансе: полная перезагрузка от кожи головы до линии челюсти.",
 ["Голова, лицо и волосы за один визит", "Глубокое расслабление и отдохнувшее лицо", "Полный ритуал по выгодной цене"],
 "Тем, у кого мало времени и хочется всего сразу."),
'beauty-detox': P(
 "Myofascial face massage, Airkiss Detox Ritual and water spa with detox hair spa: three of our signature treatments in one three-hour package.",
 ["Lift, glow and scalp detox", "Three signature treatments", "Three hours of complete care"],
 "A special day, or before an important event.",
 "Миофасциальный массаж лица, ритуал Airkiss Detox и водный спа с детокс хэд-спа: три наших фирменных процедуры в одном трёхчасовом пакете.",
 ["Лифтинг, сияние и детокс кожи головы", "Три авторские процедуры", "Три часа полного ухода"],
 "Для особенного дня или перед важным событием.",
 ["Myofascial face massage", "Airkiss Detox Ritual", "Water spa with detox hair spa"],
 ["Миофасциальный массаж лица", "Ритуал Airkiss Detox", "Водный спа с детокс хэд-спа"]),
'before-flight': P(
 "Head spa, body and face care for the first or last day of your trip. The ritual that prepares you for a long journey, so that you travel rested.",
 ["Head spa, body and face in one ritual", "Travel rested and relaxed", "Perfect on arrival or departure day"],
 "The day you land or the afternoon before your flight. Leave enough time to reach the airport afterwards.",
 "Хэд-спа, уход за телом и лицом в первый или последний день поездки. Ритуал, который готовит к долгой дороге, чтобы вы летели отдохнувшими.",
 ["Хэд-спа, тело и лицо в одном ритуале", "Путешествуйте отдохнувшими", "Идеально в день прилёта или вылета"],
 "В день прилёта или днём перед рейсом. Оставьте время, чтобы доехать до аэропорта."),
# ---------- Couples ----------
'love-two': P(
 "The Element of Love ritual for two, side by side in the same room: sound therapy with singing bowls, our signature facial massage, a collagen facial and a head spa with Aqua Diadem.",
 ["A shared ritual for two", "Face, head and sound therapy", "Three hours together"],
 "Anniversaries, romantic dates and couples on holiday.",
 "Ритуал «Стихия любви» для двоих, рядом в одной комнате: звукотерапия с поющими чашами, наш авторский массаж лица, коллагеновый уход и хэд-спа с Aqua Diadem.",
 ["Общий ритуал для двоих", "Лицо, голова и звукотерапия", "Три часа вместе"],
 "Для годовщин, романтических свиданий и пар на отдыхе."),
'eternal': P(
 "A ritual for couples, side by side in the same room: time, care and presence for two, with warm oils and slow, attentive touch.",
 ["A shared experience for two", "Unhurried, attentive care", "Nearly three hours together"],
 "Anniversaries, vow renewals and special trips.",
 "Ритуал для пар, рядом в одной комнате: время, забота и присутствие для двоих, с тёплыми маслами и медленными, внимательными прикосновениями.",
 ["Общий опыт для двоих", "Неспешная, внимательная забота", "Почти три часа вместе"],
 "Для годовщин, обновления клятв и особенных поездок."),
'honeymoon': P(
 "Our longest ritual for couples, created for honeymoons: more than three hours of care for two, side by side, in our calm salon in Sanur.",
 ["Our longest ritual for two", "More than three hours together", "Created for honeymoons"],
 "Honeymoons and once-in-a-lifetime celebrations. Available in Sanur.",
 "Наш самый долгий ритуал для пар, созданный для медового месяца: более трёх часов заботы для двоих, рядом, в нашем спокойном салоне в Сануре.",
 ["Наш самый долгий ритуал для двоих", "Более трёх часов вместе", "Создан для медового месяца"],
 "Для медового месяца и праздников раз в жизни. Доступно в Сануре."),
# ---------- Men ----------
'power': P(
 "A programme designed for men to recover energy after travel, sport or demanding work. Deep work where men hold most tension, and time to reset.",
 ["Energy and focus restored", "Deep work on tense areas", "A complete reset for men"],
 "After surf, hikes, long flights or intense work periods. Available in Ubud.",
 "Программа для мужчин, чтобы восстановить энергию после перелёта, спорта или напряжённой работы. Глубокая проработка зон, где мужчины копят больше всего напряжения, и время на перезагрузку.",
 ["Возвращение энергии и концентрации", "Глубокая проработка напряжённых зон", "Полная перезагрузка для мужчин"],
 "После сёрфинга, походов, долгих перелётов или интенсивной работы. Доступно в Убуде."),
'stressfree': P(
 "A programme designed for men who arrive in Bali tired and want to switch off completely: two hours to calm the nervous system and leave stress behind.",
 ["Deep calm for the nervous system", "Release of physical tension", "Two hours to switch off"],
 "Men coming out of intense work periods or burnout. Available in Ubud.",
 "Программа для мужчин, которые приезжают на Бали уставшими и хотят полностью отключиться: два часа, чтобы успокоить нервную систему и оставить стресс позади.",
 ["Глубокий покой для нервной системы", "Снятие физического напряжения", "Два часа, чтобы отключиться"],
 "Для мужчин после интенсивной работы или выгорания. Доступно в Убуде."),
# ---------- Body ----------
'fire': P(
 "The warmth of the fire element releases muscle tension. Heat lets the therapist work deeper without pain, so tight muscles finally let go.",
 ["Deep release of muscle tension", "Warmth that relaxes the whole body", "Recovery after activity"],
 "After a Mount Batur hike, surf sessions or days on a scooter.",
 "Тепло стихии огня снимает мышечное напряжение. Благодаря теплу мастер работает глубже без боли, и зажатые мышцы наконец отпускают.",
 ["Глубокое снятие мышечного напряжения", "Тепло, расслабляющее всё тело", "Восстановление после активности"],
 "После восхождения на Батур, сёрфинга или дней на скутере."),
'aqua': P(
 "A signature body ritual of THE FACES Sanur, a moment of softness and glow for a body that has spent its days in the sun and the sea.",
 ["A signature Sanur ritual", "Softness and glow for the body", "Deeply relaxing"],
 "Beach days in Sanur. Available in Sanur.",
 "Фирменный ритуал для тела THE FACES Sanur — момент мягкости и сияния для тела, которое проводит дни на солнце и в море.",
 ["Фирменный ритуал Санура", "Мягкость и сияние для тела", "Глубоко расслабляет"],
 "Для пляжных дней в Сануре. Доступно в Сануре."),
}

BODY = lambda mins_en, mins_ru, note_en, note_ru: P(
 "Full body massage: back, legs, arms, neck and shoulders, with pressure adapted to you. " + note_en,
 ["Muscle tension released", "Pressure adapted to you", "Deep relaxation for body and mind"],
 "After a day of exploring Bali, long flights or simply to rest.",
 "Массаж всего тела: спина, ноги, руки, шея и плечи, с давлением под вас. " + note_ru,
 ["Снятие мышечного напряжения", "Давление под ваши ощущения", "Глубокое расслабление тела и разума"],
 "После дня на Бали, долгого перелёта или просто для отдыха.")
R['body60'] = BODY('60', '60', "A relaxing classic after a day of exploring Bali.", "Расслабляющая классика после дня на Бали.")
R['body90'] = BODY('90', '90', "Ninety minutes give the therapist time for the areas that need it most.", "Девяносто минут, чтобы проработать самые напряжённые зоны.")
R['body120'] = BODY('120', '120', "Our longest body massage, for deep and unhurried relaxation.", "Наш самый долгий массаж для глубокого, неспешного отдыха.")

REFL = lambda note_en, note_ru: P(
 "Pressure on the active points of the feet, combined with relaxing strokes of the feet, ankles and calves. " + note_en,
 ["Better circulation", "Less tension and fatigue", "Restored energy balance"],
 "After walking the rice terraces, temples or the beach, and after long flights.",
 "Воздействие на активные точки стоп в сочетании с расслабляющим массажем стоп, лодыжек и икр. " + note_ru,
 ["Лучше кровообращение", "Меньше напряжения и усталости", "Баланс энергии"],
 "После прогулок по рисовым террасам, храмам и пляжу, а также после долгих перелётов.")
R['refl30'] = REFL("A quick reset, perfect as an add-on.", "Быстрая перезагрузка, идеально как дополнение.")
R['refl60'] = REFL("A complete session for feet, ankles and calves.", "Полноценный сеанс для стоп, лодыжек и икр.")
R['refl90'] = REFL("A long, deep session that also reaches the lower legs.", "Долгий глубокий сеанс, включающий голени.")

LEG = lambda note_en, note_ru: P(
 "Gentle lymphatic drainage for the legs: light, rhythmic movements that help the body release excess fluid. " + note_en,
 ["Less swelling and fatigue", "A feeling of lightness", "Deeply relaxing"],
 "Heavy, swollen legs after a long flight or hot days.",
 "Мягкий лимфодренаж для ног: лёгкие ритмичные движения помогают телу избавиться от лишней жидкости. " + note_ru,
 ["Меньше отёков и усталости", "Ощущение лёгкости", "Глубоко расслабляет"],
 "Для тяжёлых, отёкших ног после долгого перелёта или жарких дней.")
R['leg30'] = LEG("A quick relief for tired legs.", "Быстрое облегчение для уставших ног.")
R['leg60'] = LEG("Our most booked option on arrival day.", "Самый популярный вариант в день прилёта.")
R['leg90'] = LEG("A long session for the deepest feeling of lightness.", "Долгий сеанс для максимальной лёгкости.")

LABELS = {
 'en': dict(benefits='Benefits', ideal='Ideal for', includes='The ritual includes', exp='At THE FACES',
            exp_text='Candlelight, warm aromatic oils and fresh flowers set the scene; every master is trained in our signature methods, and a warm herbal infusion closes the ritual, returning you gently to the day.'),
 'ru': dict(benefits='Эффект', ideal='Кому подойдёт', includes='Ритуал включает', exp='Атмосфера THE FACES',
            exp_text='Свечи, тёплые ароматные масла и свежие цветы создают настроение; каждый мастер обучен нашим авторским методам, а тёплый травяной настой завершает ритуал и мягко возвращает вас в день.'),
}
