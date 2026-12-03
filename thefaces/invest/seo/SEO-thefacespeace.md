# thefacespeace.com · Por qué no sale en Google y qué hacer

Revisión del 3 de diciembre de 2026: 53 URL del sitemap, revisadas como las ve Googlebot.

## Lo que está bien
- Google y Bing pueden entrar: `robots.txt` no bloquea nada, todas las páginas responden 200 a Googlebot y llevan `index, follow`.
- El sitemap de Yoast funciona: `https://thefacespeace.com/sitemap_index.xml`, con 53 páginas y entradas.

Por tanto, no hay nada que impida la indexación. La web no sale porque **es nueva** (el primer contenido es de agosto de 2026), **casi nadie enlaza a ella** y, probablemente, **todavía no se ha dado de alta en Search Console**. A eso se suman varios fallos que empeoran la primera impresión que se lleva Google.

## Fallos que hay que arreglar (en WordPress)

| # | Fallo | Dónde se arregla |
|---|---|---|
| 1 | **Todos los títulos acaban en « -»** («The Faces -», «Book an Investor Meeting -»…): el nombre del sitio está vacío | Ajustes → Generales → Título del sitio: `THE FACES`. Después, en Yoast → Ajustes → Básicos del sitio, revisa el separador |
| 2 | **Todas las páginas dicen estar en español** (`<html lang="es">`), aunque están en inglés o en ruso | Ajustes → Generales → Idioma del sitio: **English (UK)**. No cambia las URL |
| 3 | **20 páginas sin meta descripción**, y la de Ubud 49% solo tiene 37 caracteres | Yoast, en cada página: los textos están más abajo, listos para pegar |
| 4 | **11 páginas tienen dos `<title>` y dos `<html>`**: se pegó un documento HTML completo dentro del contenido. En una, el título que ve Google es solo «-» | En esas páginas, deja solo la parte del `<body>`. Son: anna-and-evgenii-dubinini-founders, from-bali-to-the-world, global-wellness-market-trends…, investing-in-a-spa-business… (título «-»), invest-in-a-spa-in-sanur…, meeting-presentation, partnership-offer-sanur-bali-2026, potential-collaboration…kronos, wellness-businesses-as-investment-assets…, wellness-industry-investment-outlook-2027, why-private-investors… |
| 5 | **La página de inicio no tiene H1** (y la de investor-catalogue tampoco) | Elementor: pon el titular principal como «Título H1» |
| 6 | **Páginas de prueba o basura indexables**: hello-world, sample-page, «prueba 1», privacy-policy1, Kronos, meeting-presentation | A la papelera o en privado (ver el informe legal) |
| 7 | **Páginas a medias, indexables**: membership (texto provisional), prepay-treatments (código `[thefaces_shop]` a la vista), from-bali-to-the-world (muestra «[год]») | Complétalas, o en Yoast → Avanzado → «¿Permitir que los motores de búsqueda muestren esta página?» → **No** hasta que estén listas |
| 8 | **Sitemap con basura**: la página de pago (que redirige), 18 etiquetas de producto, las plantillas de cabecera y pie de Elementor y la página de autor | Yoast → Ajustes → Taxonomías → Etiquetas de producto: «Mostrar en resultados» → No. Tipos de contenido → Elementor Header & Footer → No. Archivos de autor → desactivar |
| 9 | **Unas 10 páginas compiten por lo mismo** («invertir en un spa en Bali»): wellness-investment-opportunities, premium-wellness-investment-opportunities, global-wellness-investment, spa-business-investment-in-bali, invest-in-a-spa-in-bali-3-projects, own-a-premium-spa, spa-partnership-bali, investment-returns… | A medio plazo, fusiona las páginas más parecidas en una sola y redirige las demás con 301. Una web nueva posiciona mejor 5 páginas fuertes que 12 parecidas |
| 10 | **Páginas muy pesadas**: Ubud 49% pesa unos 800 KB de HTML y la página de inicio unos 450 KB | Afecta a la velocidad en el móvil. Pendiente de optimizar las imágenes incrustadas |

## Dar de alta la web (lo que más acelera)
1. **Google Search Console** (ya tenéis Site Kit): WordPress → Site Kit → conecta Search Console.
   - En Search Console, ve a Sitemaps → añade `sitemap_index.xml`.
   - En «Inspección de URLs», pide la indexación de las páginas clave: inicio, own-49-of-operating-spa-in-ubud-bali, the-faces-invest-waterfall-bali, invest-in-a-spa-in-sanur…, partnership-offer-sanur-bali-2026, book-an-investor-meeting e investment-returns.
2. **Bing Webmaster Tools** → «Importar desde Google Search Console». Bing alimenta también DuckDuckGo, Yahoo y la búsqueda de ChatGPT.
3. **Enlaces desde lo vuestro**:
   - Ficha de Google (Google Business Profile) de Ubud y de Sanur → campo «sitio web» o un enlace «Partnerships».
   - Biografía de Instagram.
   - thefacesworld.com y thefacesspa.com → un enlace «Invest / Partners» a thefacespeace.com.
4. **Enlaces de fuera**: el anuncio en BusinessesForSale y en SMERGERS con enlace a la página de Ubud 49%, LinkedIn de los fundadores y directorios de wellness de Bali.

## Cuánto tarda (orientativo, nadie lo puede garantizar)
| Qué | Tiempo habitual desde que se da de alta en Search Console |
|---|---|
| Aparecer al buscar `site:thefacespeace.com` | De unos días a 2–4 semanas |
| Salir al buscar la marca («THE FACES Bali», «the faces peace») | De 2 a 6 semanas |
| Primeras impresiones con búsquedas largas («invest in a spa in Ubud», «купить спа на Бали») | De 1 a 3 meses |
| Posiciones estables con búsquedas competitivas («invest in Bali», «бизнес на Бали») | De 4 a 12 meses, según los enlaces y la calidad del contenido |

Mientras tanto, lo que trae inversores es Google Ads, Meta y los portales de venta de negocios.

## Títulos y descripciones para Yoast (copiar y pegar)
Están en el idioma de cada página. Ninguno promete rentabilidad.

| Página | Título SEO | Meta descripción |
|---|---|---|
| `/` (inicio) | THE FACES · Wellness Spas & Partnerships in Bali | Design spas in Ubud and Sanur, Bali: signature rituals, wellness programs and four partnership projects with the founders. Visit us or book a call. |
| `/own-49-of-operating-spa-in-ubud-bali/` | Own 49% of an Operating Spa in Ubud, Bali · $300,000 | One 49% stake in THE FACES Ubud, a design spa open for about 3 years. Review the lease, licences and accounts before you decide. Not a public offer. |
| `/invest-in-an-operating-spa-in-ubud-bali/` | Partner in an Operating Spa in Ubud, Bali · THE FACES | THE FACES Ubud is an operating spa with real guests and its own team. Visit it, see the documents and meet the founders before you decide. |
| `/the-faces-invest-waterfall-bali/` | WATERFALL Ubud · New Wellness Destination in Bali | A new spa and wellness destination by THE FACES in Ubud, open to one partner. Built, staffed and run by our team, with monthly reporting. |
| `/partnership-offer-sanur-bali-2026/` | The White Temple, Sanur · Spa Partnership Project 2026 | A ritual spa under renovation in Sanur, Bali, with a signed 10-year lease. THE FACES operates it. Request the project pack and a call. |
| `/book-an-investor-meeting/` | Book a Private Call with the Founders · THE FACES | A free 30-minute call with Anna and Evgenii Dubinin, founders of THE FACES spas in Bali. Ask about projects, documents and visits. No obligation. |
| `/investment-returns/` | How Partners Earn in THE FACES Spas · Explained | How a THE FACES spa makes money and how profit is shared with partners. Statements on request under NDA. No guaranteed returns. |
| `/global-wellness-investment/` | Global Wellness Investment · THE FACES, Bali & Beyond | Ownership in premium spa businesses, managed operations and new wellness destinations. Real locations, real guests, documents on request. |
| `/wellness-investment-opportunities-the-faces/` | Wellness Partnership Formats · THE FACES Bali | Join an operating spa, partner in a new location or bring THE FACES to your hotel. Compare the formats and see what we share in due diligence. |
| `/premium-wellness-investment-opportunities/` | Premium Wellness Investment Opportunities · THE FACES | Our business model, projects in Bali and international plans, explained by the founders. Book a meeting or open the investor catalogue. |
| `/own-a-premium-spa/` | Open a THE FACES Spa in Your City or Hotel | Bring THE FACES to your city, hotel or development: a proven concept, signature treatments and a team with 20+ years in wellness. |
| `/investor-catalogue/` | Investor Catalogue (PDF) · THE FACES Bali | THE FACES investor catalogue in English, Russian, Japanese and Indonesian: our spas, concept and partnership formats. |
| `/gift-cards/` | Подарочные карты THE FACES · SPA на Бали | Подарите ритуал в THE FACES Ubud или Sanur: выберите формат, оплатите и получите карту. Ритуалы, программы и персональные впечатления. |
| `/programs/` | Wellness-программы на Бали · THE FACES Ubud и Sanur | Персональные программы восстановления, расслабления и естественной красоты по философии пяти стихий. Ubud и Sanur, Бали. |
| `/концепция/` | Концепция THE FACES · Пять стихий и Love | Философия осознанной красоты и благополучия: гармония тела, разума и состояния. Как устроены ритуалы THE FACES на Бали. |
| `/записаться/` | Записаться в THE FACES · SPA в Убуде и Сануре | Выберите ритуал THE FACES и забронируйте удобное время онлайн в Ubud или Sanur, Бали. |
| `/shop-rituals/` | Ритуалы THE FACES · Массаж, лицо, head spa на Бали | Шесть авторских ритуалов по философии пяти стихий: Earth, Water, Fire, Air, Silence, Love. Выберите свой и запишитесь. |
| `/wellness-longevity-bali/` | Wellness и долголетие на Бали · THE FACES | Персональная система восстановления, красоты и долголетия: современные технологии и философия пяти стихий. Первый шаг — консультация. |
| `/investing-in-a-spa-business-what-investors-should-know/` | Investing in a Spa Business: What to Know · THE FACES | What to check before you invest in a spa: location, lease, team, licences and real numbers. A practical guide from operators in Bali. |
| `/privacy-policy/` | Privacy Policy · THE FACES | How THE FACES collects, uses and protects personal data on its websites, in its spas and in partnership enquiries. |
