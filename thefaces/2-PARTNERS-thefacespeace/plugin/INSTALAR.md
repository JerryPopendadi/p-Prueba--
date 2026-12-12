# Instalar las 5 páginas de Ubud en thefacespeace.com (unos 10 minutos)

Archivo que se sube: **`thefaces-ubud-landings.zip`**, en esta carpeta.

Pone de una vez **5 páginas** en **10 idiomas**: inglés (por defecto), español, ruso, ucraniano, árabe, chino, japonés, tailandés, francés y alemán.

- Cada idioma tiene su propia dirección: `?lang=es`, `?lang=ru`, `?lang=ar`, etc.
- El selector de arriba cambia de idioma.
- En la primera visita se abre en el idioma del móvil del visitante.
- Google ve cada idioma por separado gracias a las etiquetas `hreflang`.

Las cinco páginas son:

- `thefacespeace.com/own-49-of-operating-spa-in-ubud-bali/` (la página principal de Ubud 49 %, la de Google Ads)

- `thefacespeace.com/ubud-lifestyle/`
- `thefacespeace.com/ubud-investor/`
- `thefacespeace.com/ubud-operating-partner/`
- `thefacespeace.com/ubud-family/`

La página Ubud 49 % la sirve el plugin en lugar de la versión de Elementor; la página de Elementor no se borra. Si quitas la casilla **«Ubud 49% page»** en los ajustes, o desactivas el plugin, vuelve a verse la versión de Elementor. El plugin no toca el formulario Forminator 703 ni el tema. Si lo desactivas, las cuatro landings desaparecen y todo lo demás queda igual.

---

## Versión 2.5.0 · Para un público de 35+ · vídeos · 10 idiomas

- Letra más grande, más contraste y botones más grandes y fáciles de pulsar en el móvil.
- Vídeos en cada página: una película corta del local (se reproduce sola, sin sonido, con botón de pausa), el vídeo horizontal de los rituales de los Cinco Elementos (ruso en ?lang=ru, inglés en los demás idiomas) y el vídeo de YouTube de los fundadores con pestañas English / Русский.
- 5 páginas × 10 idiomas (en, es, ru, uk, ar, zh, ja, th, fr, de). La primera vez, el visitante ve la página en el idioma de su móvil u ordenador; si elige otro en el menú, se respeta su elección.
- Los parámetros de Google Ads (gclid, utm) se conservan al cambiar de idioma.
- El plugin pesa unos 18 MB (fotos y vídeos). Si WordPress no deja subirlo por tamaño, hay que subirlo por FTP a wp-content/plugins/.
- Textos y traducciones: `quiet/i18n/src/<idioma>.txt` (línea = número|texto). Después: `python3 quiet/i18n/apply.py all`, `python3 quiet/build_quiet.py` y `python3 landings-ubud/build_landings.py`.
- Vídeo de rituales: `3-VIDEOS-marca/ads/ads.py A5` (formato 16:9, EN y RU).

## Versión 2.4.0 · Diseño «Quiet Luxury»

- Las 5 páginas (Ubud 49 %, investor, family, lifestyle y operating partner) tienen ahora el diseño nuevo, cada una con su portada propia.
- Ajustes → THE FACES Ubud → **Design**: «Quiet Luxury» (nuevo) o «Classic» (el anterior). Si algo no te gusta, marca Classic y guarda: vuelve todo como estaba.
- El diseño nuevo está en inglés. Los demás idiomas (?lang=ru, es…) siguen con el diseño clásico hasta que se traduzcan.
- WhatsApp y Telegram: en la portada, en la barra del móvil, en el bloque de contacto y en el pie, siempre con la ventana de filtro antes.
- Formulario por pasos: envía a través de Forminator 703, sin tocarlo.
- Para regenerar: `python3 quiet/build_quiet.py` y luego `python3 landings-ubud/build_landings.py`.

## 1 · Subir el plugin

1. Entra en el escritorio de WordPress (`thefacespeace.com/wp-admin`).
2. Ve a **Plugins → Añadir nuevo → Subir plugin**.
3. Elige `thefaces-ubud-landings.zip` y pulsa **Instalar ahora**, luego **Activar**.

## 2 · Ajustes (Ajustes → THE FACES Ubud)

| Campo | Qué poner |
|---|---|
| **Leads** | «Forminator form» (recomendado). El formulario de las páginas es el 703 de siempre. |
| **Forminator form ID** | `703` (ya viene puesto). |
| **Print the form** | **Sin marcar.** El formulario lo carga el fragmento de WPCode «form 703 site-wide». Márcalo solo si ese fragmento está desactivado. |
| **Booking link** | El enlace de la agenda de llamadas con los fundadores. Si lo dejas vacío, el botón «Book a private call» abre WhatsApp. |
| **Google Ads conversion** | **Vacío al principio.** Mira el paso 4. |
| **Hide from Google** | **Marcado**, hasta que el abogado dé el visto bueno. |
| **Draft banner** | **Marcado** mientras se revisan. Desmárcalo para publicar. |

Pulsa **Guardar cambios**.

## 3 · Comprobar las páginas

1. En la misma pantalla de ajustes hay enlaces a las 4 páginas: ábrelas.
2. Si alguna dice «Página no encontrada», ve a **Ajustes → Enlaces permanentes** y pulsa **Guardar**, sin cambiar nada. Vuelve a abrirla.
3. Prueba el selector de idioma (sobre todo العربية, que va de derecha a izquierda, y 中文), mueve el simulador y abre las páginas en el móvil.
4. Abajo, en el formulario, debe aparecer el formulario de Forminator, con los campos de siempre. Si no aparece en unos 10 segundos, las páginas muestran un formulario más sencillo que prepara el mensaje para email o WhatsApp. Eso significa que el fragmento de WPCode no está activo: activa **Print the form**.

## 4 · Comprobar la conversión (una vez, con Tag Assistant)

1. Abre [tagassistant.google.com](https://tagassistant.google.com) y conéctalo a `thefacespeace.com/ubud-investor/`.
2. Envía el formulario con tus datos.
3. Tiene que aparecer el evento **`generate_lead`** (y antes, `thefaces_form_start`).
4. **Si también aparece la conversión de Google Ads**, no hagas nada más.
5. **Si no aparece**, pega en **Google Ads conversion** la misma etiqueta que usan las demás páginas (`AW-…/…`) y repite la prueba. Solo se envía cuando Forminator confirma el envío.
6. Borra el lead de prueba de la hoja.

## 5 · Publicar (después de la validación legal y financiera)

1. Desmarca **Hide from Google** y **Draft banner**.
2. Pon en los anuncios las URL con UTM de `landings-ubud/ANUNCIOS.md`.

## Cambiar textos o fotos más adelante

Pídeme el cambio en el chat de PARTNERS. Te paso un `.zip` nuevo con el mismo nombre. Lo subes en **Plugins → Añadir nuevo → Subir plugin**, eliges «Reemplazar el actual» y los ajustes se mantienen.

## Si algo va mal

- **Desaparece el diseño o se ve raro:** vacía la caché (plugin de caché o Cloudflare) y prueba en incógnito.
- **Cualquier otro problema:** **Plugins → THE FACES · Ubud landings → Desactivar**. Las 4 páginas dejan de existir y el resto de la web no cambia.
