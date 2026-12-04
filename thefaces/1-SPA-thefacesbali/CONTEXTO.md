# THE FACES · SPA · thefacesbali.com — contexto de trabajo

Este documento sirve para empezar cualquier conversación nueva sobre la web del spa sin tener que repetir nada. Resume qué se ha hecho, dónde está cada archivo, cómo está la web hoy, qué falta y las reglas que hay que respetar.

> **Si algo falla:** `EMERGENCIAS.md`.

> El repositorio va en **privado**. Aun así, aquí no hay contraseñas, correos personales, enlaces a hojas de leads ni identificadores de cuentas publicitarias. Si hacen falta, se piden en el chat o se guardan como secreto del entorno, nunca en un archivo.

---

## 1. Qué es

- **THE FACES** es un spa de Bali con dos salones, **Ubud** y **Sanur**. Su concepto son los **cinco elementos**, tal como los describen los fundadores, Anna y Evgenii Dubinin.
- **thefacesbali.com** es la web del spa para clientes: tratamientos, precios, salones, reservas y journal.
- La web de socios e inversores es otra, **thefacespeace.com**, y tiene su propia carpeta y su propio chat: `../2-PARTNERS-thefacespeace/`.
- En esta web no se habla nunca de inversión ni de socios.

## 2. Cómo está montada

- WordPress con el plugin propio **THE FACES Spa** (`wordpress-plugin/thefaces-spa`, versión **1.7.2**).
  - El plugin se genera con `python3 src/build.py`: textos, precios, menú y diseño salen de `src/`.
  - Tiene **9 idiomas**: en, ru, es, de, th, id, ja, fr y uk. Detecta el idioma del dispositivo del visitante.
- **Reservas: Altegio**. La web no preselecciona nada: cada botón «Book» lleva directo a Altegio, y los botones imitan el estilo de Altegio para dar confianza.

  | Salón | Teléfono / WhatsApp | Horario | Reserva |
  |---|---|---|---|
  | Ubud | +62 822 6699 9965 | 10:00–22:00 | n831884.alteg.io |
  | Sanur | +62 813 3770 9190 | 10:00–20:00 | n811764.alteg.io (en Altegio aparece como «Denpasar») |

  - Donde salen los precios de los dos salones se usa el enlace `select-city` de Altegio.
- Otros plugins propios, cada uno en `wordpress-plugin/` con su `.zip`:

  | Plugin | Versión | Qué hace |
  |---|---|---|
  | `thefaces-shop` | 1.3.1 | Página de tienda de tratamientos (WooCommerce) en 9 idiomas. Está oculta: `/prepay-treatments/` va con noindex y fuera del sitemap, preparada para venderse desde anuncios más adelante. La página de tienda de WooCommerce siempre queda fuera del sitemap. |
  | `thefaces-journal-seo` | 1.1.1 | 13 artículos largos en inglés para el journal, con FAQ schema, metadatos de Yoast y enlaces internos. |
  | `thefaces-seo-sitemap` | 1.0.0 | Limpia el sitemap: categorías que redirigen, entradas canonicalizadas, páginas noindex de WooCommerce y autor. |
  | `thefaces-meta-domain` | 1.0.0 | Etiqueta de verificación de dominio de Meta (también va dentro de thefaces-spa 1.7.2). |
  | `thefaces-old-domain` | 1.0.0 | Redirección 301 del dominio antiguo thefacesworld.com si se apunta a este WordPress. Ver `SEO_INDEXACION.md`. |

- Dentro de thefaces-spa (`includes/`):
  - `gifts-off.php`: oculta los certificados de regalo en toda la web.
  - `media.php` + `media.json`: conecta las imágenes subidas a la biblioteca de medios para que salgan en el sitemap de imágenes.
  - `meta-pixel.php`: píxel de Meta con consentimiento. Eventos: PageView, ViewContent, Schedule y Contact.
  - `security.php`: endurecimiento básico.
- **Productos WooCommerce**: 56 productos con 100 variaciones por salón, con imágenes, descripciones y Yoast. Fuente: `woocommerce/thefaces-woocommerce-productos-v5.csv`, generado con `woocommerce/*.py`. Ya están importados.
- **Medición**:
  - GTM de la web, Google Analytics vía Site Kit y píxel de Meta.
  - No duplicar eventos de GA ni de GTM.
  - Mantener el consentimiento de cookies.

## 3. Lo que se ha hecho (por orden)

1. **Rediseño completo.** Contenido de thefacesworld.com y de thefacesspa.com, con el lenguaje visual de thefacespeace.com y estilo Aman:
   - vídeo en portada e imágenes en movimiento;
   - menú igual que los servicios de Altegio, con distintivos por salón;
   - páginas de salón distintas, cada una con su lista completa de tratamientos y su reserva directa;
   - los cinco elementos;
   - fundadores y certificados (marca y copyright, con la dirección privada difuminada);
   - reseñas de Google con enlace para dejar reseña;
   - pestaña dorada lateral de reserva en escritorio;
   - página «Waterfall Spa · coming soon»;
   - páginas legales (privacidad, protección de datos) y sitemap en el pie;
   - journal con categorías, buscador y artículos.
2. **SEO.**
   - Landings por idioma con CTA claro.
   - Corrección de canibalización entre páginas.
   - Yoast rellenado automáticamente.
   - Hreflang.
   - Arreglos de Seobility y PageSpeed.
3. **Móvil.** Portada más corta en móvil y completa en escritorio, con fundadores y certificados. El vídeo de los fundadores (EN y RU) va en una sección secundaria, no en la portada.
4. **Informe en ruso** (PDF, `informes/`): datos y estudio de mercado, sin términos técnicos. Lo firma la usuaria en femenino.
5. **Certificados de regalo ocultos** en toda la web y **menú que «bailaba»** corregido.
6. **Imágenes en el sitemap**: carpeta `THE-FACES-imagenes-web/` con nombres SEO para subir a Medios y conectarlas por el plugin.
7. **Google Tag Manager** de la web, instalado vía Site Kit. **Píxel de Meta y verificación de dominio**: plugin 1.7.x.
8. **Search Console**: la cobertura se arregló con `thefaces-seo-sitemap`.
9. **Tienda de tratamientos (WooCommerce)**: CSV v2–v5, plugin `thefaces-shop` y descripciones de lujo en 9 idiomas sin inventar datos.
10. **Revisión de seguridad** de la web y del código.
11. **«No sale en el buscador»** (diciembre 2026):
    - La web está técnicamente bien.
    - Causas: dominio nuevo, Search Console probablemente sin conectar, la web antigua en Tilda (thefacesworld.com) sigue viva sin redirección, y hay pocos enlaces.
    - Entregados `SEO_INDEXACION.md`, `thefaces-old-domain.zip` y `thefaces-shop.zip` 1.3.1.

## 4. Mapa de archivos

| Ruta | Qué es |
|---|---|
| `src/` | Fuente de toda la web: `build.py` + `content_*.py` + `menu.py` (precios y salones) + `site.css` / `site.js` |
| `wordpress-plugin/` | Plugins listos (`.zip`) y su código |
| `woocommerce/` | CSV de productos y scripts que los generan |
| `assets/` | Fotos, logos, vídeos y renders. El plugin lleva su propia copia (`wordpress-plugin/thefaces-spa/assets/media`), así que la web no carga nada de GitHub. Solo los bloques antiguos de Tilda (`tilda/`) apuntaban a GitHub vía jsDelivr, y ya no se usan. |
| `THE-FACES-imagenes-web/` | Imágenes con nombre SEO para subir a Medios de WordPress |
| `informes/` | Informe PDF en ruso |
| `preview/`, `capturas/` | Previsualización local y capturas |
| `tilda/`, `GUIA_TILDA.md` | Versión antigua para Tilda (histórico) |
| `GUIA_WORDPRESS.md` | Cómo instalar el plugin y crear las páginas |
| `SEO_ESTRUCTURA.md` | Mapa de páginas, títulos y descripciones |
| `SEO_INDEXACION.md` | Por qué no sale en Google y qué hacer, paso a paso |

## 5. Pendiente

**De vosotros:**
- Conectar **Search Console** (dominio) y enviar el sitemap. Ver `SEO_INDEXACION.md` §1.
- **Redirigir thefacesworld.com → thefacesbali.com con 301.** Decidme el registrador del dominio antiguo y el hosting y os doy los clics exactos.
- Mandar los enlaces **«Compartir»** de las dos fichas de Google (Ubud y Sanur), para el botón «Cómo llegar» y los datos estructurados.
- Instalar `thefaces-shop` 1.3.1 si no está.
- Tienda: pasarela de pago y WooCommerce «en vivo» cuando toque. Preguntar a Altegio por proveedores de prepago o por su API.
- Seguridad:
  - borrar `readme.html` y `license.txt`;
  - activar 2FA y copias de seguridad;
  - cambiar la contraseña del usuario de auditoría de WordPress que se compartió en el chat, o borrar ese usuario.

**Ideas para más adelante:**
- Reserva con profesional y hora concretos: Altegio API + WooCommerce. Necesita un token de partner; se guarda en WordPress, nunca en el chat.
- Eventos de compra en Meta para la tienda.
- Journal en ruso.
- Vídeos de cada tratamiento.

## 6. Reglas que no se rompen

- **Altegio no se toca.** Ni sus páginas ni su flujo, y nada se preselecciona en la web antes de reservar.
- **Nada de inversión, socios ni precios de compra de spas** en thefacesbali.com. Eso va en thefacespeace.com.
- **No inventar** reseñas, cifras ni datos de tratamientos.
- **Teléfonos de reservas separados** (Ubud y Sanur, tabla de arriba). El número de inversores es otro y no va aquí.
- **No duplicar eventos** de GA o GTM y **mantener el consentimiento** de cookies.
- **Google Ads:** no cambiar ninguna campaña sin permiso explícito. Ofrecer y explicar, no tocar.
- **Contraseñas:** no pedirlas ni escribirlas en el chat. Los accesos van por OAuth o por secretos del entorno.
- La dirección privada del fundador en los certificados sigue **difuminada**.
- La usuaria es mujer: en ruso, formas en femenino cuando habla ella.
- Los comandos se lanzan desde esta carpeta: `python3 src/build.py` regenera `wordpress-plugin/thefaces-spa`, `preview` y `tilda`. Revisar el diff antes de subir: la regeneración puede cambiar formato en archivos que no se querían tocar.
