# THE FACES PARTNERS · thefacespeace.com — contexto de trabajo

Este documento sirve para empezar cualquier conversación nueva sobre la web de socios sin repetir nada. Resume qué se ha hecho, dónde está cada archivo, cómo está la web hoy, qué falta y las reglas que hay que respetar.

> **Si algo falla:** `EMERGENCIAS.md`. **Si escribe un inversor:** `KIT-INVERSION.md`.

> El repositorio es **público**, y los PDF y documentos de esta carpeta también se pueden ver.
>
> Por eso aquí no hay contraseñas, correos personales, el enlace a la hoja de leads, datos de leads ni identificadores de cuentas publicitarias o de Business Manager. Si hacen falta, se piden en el chat o se guardan como secreto del entorno, nunca en un archivo.
>
> Tampoco se guardan datos de campañas de la otra cuenta de Google Ads.

---

## 1. Qué es

- **THE FACES PARTNERS** es la parte de THE FACES que busca socios para los spas de Bali. Antes se llamaba «THE FACES INVEST». Se quitó «invest» para no tener problemas con la normativa.
- Hay tres formas de trabajar con THE FACES:
  1. **Comprar parte de un spa que ya funciona.** Ahora mismo: hasta el **49 % de THE FACES Ubud**.
  2. **Gestión:** abrimos y llevamos tu spa, de la mano, de principio a fin.
  3. **THE FACES en tu ciudad o en tu hotel:** concepto, rituales, formación y, si quieres, gestión.
- Los proyectos que aparecen en la web son Ubud (en funcionamiento), Sanur, WATERFALL, White Temple y las alianzas con hoteles. Su estado y sus condiciones se confirman siempre con los fundadores antes de publicar nada.
- La web del spa para clientes es otra, **thefacesbali.com**, y tiene su propia carpeta y su propio chat: `../1-SPA-thefacesbali/`.

## 2. Cómo está montada

- WordPress + Elementor. Cada página es un **widget HTML** que se pega entero.
  - Fuente: `*.src.html`.
  - `python3 build_pages.py` genera el `.html` para pegar: mete el script en base64 y comprueba que no haya `&&`.

  | Fuente | Página en vivo |
  |---|---|
  | `the-faces-partners-landing.src.html` | /spa-partnership-bali/ (landing de Google Ads, 10 idiomas) |
  | `the-faces-ubud-sale.src.html` | /own-49-of-operating-spa-in-ubud-bali/ (venta del 49 % de Ubud; se pega `PEGAR-the-faces-ubud-venta.html`) |
  | `the-faces-waterfall-v2.src.html` | /the-faces-invest-waterfall-bali/ |
  | `the-faces-book-meeting-v2.src.html` | /book-an-investor-meeting/ |
  | `the-faces-invest-hub-v2.src.html` | página principal de proyectos (hub) |
  | `the-faces-invest-global-v2.src.html` | página «global» (6 idiomas) |
  | `the-faces-ubud-invest-v2.src.html` | página antigua de Ubud |
  | `the-faces-hotels-v7.src.html` | alianzas con hoteles |

- **Formulario único: Forminator 703.** Va cargado en toda la web por WPCode (`wpcode-php-form-703-sitewide.php`) y cada página lo mueve a su hueco.
  - Campos ocultos: lead_id, idioma, ubicación, utm, gclid, página.
  - **Nunca se toca el formulario**: lo comparten todas las páginas.
- **Leads:**
  - Cada envío llega a una Google Sheet vía Apps Script (`google-apps-script-leads.gs`, `forminator-webhook-to-sheet.gs`) y por correo a info@thefacespeace.com.
  - El enlace de la hoja no se escribe en archivos.
- **Conversiones:**
  - Solo cuando el envío es correcto se lanza el evento `generate_lead` y la conversión directa de Google Ads `AW-18530799499/0rmsCJj8wLkdEIufloRF`, con conversiones mejoradas y Count «One».
  - La web también carga otra etiqueta, `AW-18528850470`, que conviene revisar con Tag Assistant.
  - No duplicar eventos de GA ni de GTM.
- **Píxel de Meta:** THE FACES PEACE, vía WPCode (`wpcode-meta-pixel-thefacespeace.html`), con verificación de dominio. La versión con consentimiento está en `legal/WPCODE-2-meta-pixel-con-consentimiento.html`.
- **Contacto de inversores:**

  | Canal | Dato |
  |---|---|
  | WhatsApp | **+62 821 4708 7927** (sustituyó a +62 823 2322 3433) |
  | Telegram | **@thefaces2025** |
  | Correo | info@thefacespeace.com |
  | Agenda | botón de Google Calendar en las páginas |

  - La barra de contacto de toda la web: `whatsapp-fix/WPCODE-contact-bar-whatsapp-telegram.html` (se genera con `build_contact_bar.py`).
- **Idiomas:**
  - La landing y la página de Ubud tienen 10 idiomas (en, es, ru, uk, ar en RTL, zh, ja, th, fr, de).
  - Detectan el idioma del dispositivo y aceptan `?lang=`.
  - Los textos están en `partners_i18n*.py` y `ubud_i18n.py`.

## 3. Lo que se ha hecho (por orden)

1. **Páginas nuevas, una tras otra:**
   - página de inversores v03–v05 con los vídeos de los fundadores (YouTube EN `M43ffm_eK9o`, RU `uaOdDmGgYvE`) y Forminator 703;
   - barra de contacto v2 en toda la web;
   - Ubud v2, Hoteles v7, Hub v2 (4 proyectos), Global v2 con el logo original, Book-meeting v2 y WATERFALL v2.
2. **Leads y conversiones:**
   - hoja de Google sin Google Cloud;
   - corrección de los mensajes vacíos;
   - conversión directa por gtag cuando GTM no enviaba nada;
   - corrección de la doble conversión de la barra de contacto;
   - columna de país.
3. **Rebranding a THE FACES PARTNERS:** sin «invest» en textos públicos ni en anuncios.
4. **Contenido:**
   - 10 artículos de blog SEO (`blog-wordpress/`, más `wpcode-css-blog-legible.css` para el texto blanco);
   - tandas de carruseles de Instagram y posts de LinkedIn (`contenido*/`);
   - carruseles de vídeo y reels para Meta (`contenido-4/`);
   - tarjetas QR para los salones (`contenido-4/tarjetas-qr`).
5. **Presentaciones PDF** de las 4 opciones de compra, en EN y RU, completa y minimalista (`presentacion/`). En `legal/pdf/` hay versiones con página de aviso.
6. **Google Ads:**
   - campaña **TFP | PARTNERS | SEARCH | EN** (y RU), con anuncios por grupo y negativas (`google-ads/`);
   - limpieza de TFI 01;
   - explicación de las búsquedas basura de inmobiliaria (concordancia amplia);
   - plan completo de la campaña Ubud 49 % para Google, YouTube y Meta.
7. **Meta:**
   - estrategia `contenido-4/reels/ESTRATEGIA-META-INVERSORES.md`;
   - formularios de leads EN/RU;
   - categoría especial «financiera»;
   - países sin verificación obligatoria.
8. **Estrategia de mercado:** `ESTRATEGIA-PARTNERS-MERCADO.md`.
9. **Página Ubud 49 %:**
   - diseño inmersivo y accesible, 10 idiomas;
   - botones y tipografía con el estilo THE FACES (Montserrat + Inter, botones finos en mayúsculas, dorado `#c9a35a`);
   - botones de WhatsApp y Telegram con mensaje automático, también en la barra móvil.
10. **Auditoría de WhatsApp** (3 de diciembre de 2026): número nuevo en las 17 páginas y fragmento de corrección para toda la web. Ver `whatsapp-fix/INFORME-auditoria-whatsapp.md`.
11. **Revisión legal** de la web y de la publicidad (`legal/INFORME-legal.md`):
    - consentimiento de cookies;
    - políticas de privacidad A (empresa) y B (persona), cookies y condiciones;
    - aviso «no es una oferta pública»;
    - países de riesgo en anuncios;
    - derechos de imagen.
12. **SEO de thefacespeace.com:** `seo/SEO-thefacespeace.md`, con títulos y descripciones para Yoast.
13. **Vídeos de marca** con voz de ElevenLabs. Están en su propia carpeta, `../3-VIDEOS-marca/`.

## 4. Mapa de archivos

| Ruta | Qué es |
|---|---|
| `*.src.html` → `build_pages.py` → `*.html` | Páginas de Elementor (fuente → para pegar) |
| `PEGAR-the-faces-ubud-venta.html` | Página Ubud 49 % lista para pegar (`build_pages.py` y luego `whatsapp-fix/pegar_ubud49.py`) |
| `ubud49_build/` | Generador de la página Ubud 49 % (`make_ubud.py`, `patch_ux.py`) |
| `ubud-media/`, `deck-ubud/img/` | Fotos y vídeos de Ubud usados en páginas y anuncios |
| `partners_i18n*.py`, `ubud_i18n.py` | Traducciones (10 idiomas) |
| `whatsapp-fix/` | Barra de contacto, corrección de WhatsApp y Telegram, informe |
| `legal/` | Informe legal, páginas legales, consentimiento, PDF con aviso |
| `google-ads/` | CSV de campañas y anuncios, guías, plan Ubud 49 % |
| `contenido/`, `contenido-2/`, `contenido-3/` | Carruseles de Instagram, LinkedIn y blog (tandas 1–3) |
| `contenido-4/` | Carrusel de vídeo, reels de inversores y de Ubud, tarjetas QR, textos de Meta |
| `blog-wordpress/` | 10 artículos SEO listos para WordPress |
| `presentacion/` | PDF de las 4 opciones (EN, RU) |
| `seo/` | SEO de thefacespeace.com |
| `GUIA_*.md`, `*.gs`, `wpcode-*` | Guías de conversiones y Forminator, Apps Script, fragmentos WPCode |

## 5. Pendiente

**Decisiones vuestras:**
- Responsable de los datos en la política de privacidad: **PT INDO SINTEZ GROUP** (variante A, con el NIB) o **Evgenii Dubinin** como persona (variante B).
- ¿Se mantiene **+62 851 9022 8802** en /privacy-policy/?
- ¿Se mantiene **+34 644 744 557** en dos páginas y en el pie?
- ¿Aplico yo en Google Ads las exclusiones de países y los avisos de riesgo (`legal/INFORME-legal.md` §1.2 y §1.3)? **Sin permiso no se toca nada.**
- Datos que faltan de la página Ubud 49 %.

**Para hacer en WordPress:**
- Publicar el fragmento de WhatsApp en WPCode (el acceso automático está bloqueado por el anti-robots de Jetpack Protect).
- Corregir el email mal escrito en /premium-wellness-investment-opportunities/: `thefacespace` → `thefacespeace`.
- Páginas que salen en español por defecto.
- Selector de idioma del formulario «Request a call» en 5 páginas (fallo antiguo).
- Pegar las páginas legales y el consentimiento.
- Search Console: dar de alta la web y el sitemap (`seo/SEO-thefacespeace.md`).

**Fuera de la web:**
- El vídeo promocional de Ubud y la presentación para inversores todavía muestran el número antiguo +62 851 9022 8802.

**Seguridad:**
- Cambiar la contraseña del usuario de auditoría de WordPress que se compartió en el chat, o borrar ese usuario.

**Revisión semanal (lunes):**
- Términos de búsqueda.
- Campañas: clics, CTR, CPC, conversiones y cuota perdida.
- Filas nuevas en la hoja de leads.

## 6. Reglas que no se rompen

- **No prometer beneficios ni rentabilidades.**
  - Nada de «garantizado» ni de ROI.
  - Las cifras de beneficio, solo en el dossier privado; nunca en la web ni en anuncios.
  - Siempre el aviso «Información orientativa · no es una oferta pública · el capital puede perderse».
- **No usar «franquicia»** en textos públicos. En Indonesia la *waralaba* exige registro y años de historial, y en algunos estados de EE. UU. los anuncios de franquicia se registran. Decir «THE FACES en tu ciudad o en tu hotel».
- **THE FACES PARTNERS**, no «invest», en textos públicos y anuncios.
- **Forminator 703 no se toca.**
- **Google Ads:** no cambiar campañas sin permiso explícito. **TFI 01 no se pausa**: es la que convierte.
- **No duplicar eventos** de GA o GTM y mantener el consentimiento.
- **Elementor:**
  - Nada de texto entre corchetes (parece un shortcode) en comentarios ni en scripts.
  - Nada de `&&` en el HTML final.
- **No inventar datos**, ni reseñas ni cifras.
- **Contraseñas:** no pedirlas ni escribirlas en el chat. Los accesos van por OAuth o por secretos del entorno.
- **Teléfonos de reservas del spa** (Ubud +62 822 6699 9965, Sanur +62 813 3770 9190): no se mezclan con el de inversores.
- La usuaria es mujer: en ruso, formas en femenino cuando habla ella.
