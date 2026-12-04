# Auditoría de WhatsApp · thefacespeace.com · 3 de diciembre de 2026

Número correcto para inversiones y colaboraciones: **+62 821 4708 7927**. Número antiguo: +62 823 2322 3433. Telegram: **@thefaces2025**.

## Alcance
- Se han revisado las 95 URL del sitemap: páginas, entradas, productos, categorías, etiquetas, autor y encabezado de Elementor.
- Se ha buscado en el HTML publicado y también dentro de los scripts codificados en base64.
- Se han buscado todas las formas de escribir el número: con espacios, con guiones y solo dígitos.

## Páginas con el número antiguo (17)
| Página | Dónde estaba el número antiguo | Mensaje que se añade |
|---|---|---|
| /invest-in-an-operating-spa-in-ubud-bali/ | Enlace y texto «WhatsApp +62 823…» | Inversión en THE FACES Ubud |
| /the-faces-invest-waterfall-bali/ | TF_CONFIG en base64 y texto visible | Proyecto Waterfall |
| /partnership-offer-sanur-bali-2026/ | CONFIG.whatsapp, window.CONTACT, texto | Colaboración en Sanur |
| /invest-in-a-spa-in-sanur-bali-the-faces-450k-50-50/ | CONFIG.whatsapp y texto | Colaboración en Sanur |
| /invest-in-a-spa-in-bali-3-projects-the-faces-invest/ | Enlace, texto y JSON-LD «telephone» | Oportunidades de inversión |
| /global-wellness-investment/ | Enlaces data-wa y CONFIG en base64 | Oportunidades de inversión |
| /book-an-investor-meeting/ | Enlaces data-wa y CONFIG en base64 | Reunión con inversores |
| /hotel-spa-management-wellness-development-the-faces/ | Botón flotante, formulario y CONFIG en base64 | Colaboración con hoteles |
| /spa-partnership-bali/ | Enlace del formulario y barra móvil | Colaboración de spa |
| /partner-trip-bali-3-days/ | Botón con texto fijo en inglés | Visita de socio |
| /premium-wellness-investment-opportunities/ | Botón y texto | Oportunidades de inversión |
| /from-bali-to-the-world/ | CONFIG.whatsapp y texto | Oportunidades de inversión |
| /wellness-investment-opportunities-the-faces/ | Dos CONFIG y texto | Oportunidades de inversión |
| /own-a-premium-spa/ | Dos CONFIG y texto | Oportunidades de inversión |
| /anna-and-evgenii-dubinini-founders/ | Botón y texto | Mensaje a los fundadores |

Además:
- **/own-49-of-operating-spa-in-ubud-bali/** ya tenía el número correcto. Se le añade el mensaje sobre la participación del 49% por 300.000 USD.
- El encabezado, el pie de página y el botón flotante de toda la web ya usaban +62 821 4708 7927.

## Qué hace la corrección
- **Número:** cambia +62 823 2322 3433 por +62 821 4708 7927 en todos los enlaces, en el texto visible y en los enlaces que se crean por JavaScript al hacer clic. Esto incluye los botones en pestaña nueva (window.open) y los scripts en base64 de los archivos de origen.
- **Mensaje automático:** cada enlace a +62 821 4708 7927 de las páginas de inversión lleva un mensaje según el proyecto y el idioma elegido en la página. Hay 12 idiomas: EN, ES, RU, UK, FR, DE, IT, AR, ZH, JA, TH e ID. Al final se añade de dónde viene la persona: la página, más la campaña UTM, Google Ads, Meta o la web de origen.
- **Telegram:** junto a cada botón de WhatsApp con texto aparece «Telegram @thefaces2025», con el mismo estilo de la página y el mismo mensaje automático. No se duplican los botones flotantes ni las barras fijas del móvil.
- **Lo que no se toca:**
  - Los enlaces que construye un formulario, porque llevan los datos que ha escrito la persona.
  - Los teléfonos de reservas: +62 822 6699 9965 y +62 813 3770 9190.
  - El diseño, los formularios, el consentimiento de cookies, las campañas y las condiciones comerciales.
- **Analítica:** no se crea ningún evento nuevo de GA, GTM ni Meta, así que no hay conversiones duplicadas. Los botones de Telegram no llevan los atributos `data-wa`, así que tampoco se cuentan como clics de WhatsApp.

## Pruebas realizadas (en ordenador y en móvil)
Con copias de las 17 páginas publicadas más la corrección se ha comprobado:
- Ninguna conserva el número antiguo, ni en los enlaces ni en el texto.
- Todos los enlaces de inversión van a 6282147087927.
- Al cambiar a ruso, el mensaje de WhatsApp y de Telegram, y el texto del botón de Telegram, también cambian a ruso.
- El clic abre `wa.me/6282147087927?text=…`.
- La página de los 3 proyectos sigue enviando las reservas al +62 822 6699 9965.
- La política de privacidad conserva su contacto legal.

## Página Ubud 49% (/own-49-of-operating-spa-in-ubud-bali/)
Revisión completa del 3 de diciembre, en ordenador (1366 px) y en móvil (390 y 360 px), en inglés, español, ruso y árabe.

**Cambios en la página** (archivo `PEGAR-the-faces-ubud-venta.html`):
- **Formulario (#tfl-form):** debajo del formulario aparece «Message us on Telegram» junto a «WhatsApp us instead». Está traducido a los 10 idiomas de la página.
- **Bloque final:** se añade «Telegram @thefaces2025» junto al email y el WhatsApp.
- **Aviso «el formulario no ha cargado»:** ahora ofrece también WhatsApp y Telegram, además del email y la llamada.
- **Asunto del email:** era «Spa partnership Bali», que es de otra página. Ahora es «THE FACES Ubud 49%», en el formulario y en el bloque final.
- **Mensaje automático:** WhatsApp y Telegram llevan el texto del 49% por 300.000 USD en el idioma elegido, más el origen de la visita: la página y la campaña UTM, Google Ads o Meta.
- **Traducciones que fallaban en la web publicada:**
  - «…need the partner’s approval» no se traducía, porque WordPress cambia el apóstrofo recto por uno tipográfico. El buscador de traducciones ya acepta las dos formas.
  - «Open daily 10:00–22:00» junto a la dirección no se traducía. Corregido.
  - «Include your country code», en el formulario, no se traducía. Añadida la traducción. El formulario no se ha tocado: solo se traduce el texto que ve el visitante.

**Comprobado:**
- No queda ningún número antiguo. Todos los WhatsApp van a 6282147087927.
- No hay botones de Telegram duplicados, ni con el fragmento de WPCode ni sin él.
- No hay desbordamiento horizontal en el móvil. No hay imágenes rotas. El JSON-LD es válido.
- La página no da errores de JavaScript propios.
- Al cambiar de idioma, cambian los textos de los botones y los mensajes de WhatsApp y Telegram.
- **Analítica:**
  - El clic en WhatsApp envía los mismos eventos que antes: `thefaces_whatsapp_click` de la página y `contact_link_click` de Site Kit.
  - El clic en Telegram lo mide Site Kit automáticamente como `contact_link_click` con `link_type: telegram`.
  - No se ha creado ningún evento nuevo.

**No se pudo comprobar desde aquí:** la red de este entorno no deja abrir t.me, wa.me, Instagram, Google Maps ni Google Calendar. Hay que probar en el móvil que @thefaces2025 es una cuenta personal o de empresa. Si es un canal, no se le pueden escribir mensajes. También hay que probar que Telegram abre el chat con el texto ya escrito; las versiones antiguas de Telegram abren el chat vacío.

**Errores de la web en general**, que no son de esta página. Aparecen en todas las páginas:
- `elementorFrontendConfig is not defined`: falta la configuración de Elementor en el HTML. Puede fallar lo que depende del JavaScript de Elementor: menús desplegables, popups, animaciones y botones flotantes de Elementor. La causa probable es un plugin de optimización o caché que quita ese script, o un conflicto con Essential Addons.
- `Function rdt not implemented` y `Function snaptr not implemented`: los plugins «Reddit for WooCommerce» y «Snapchat for WooCommerce» están activos sin su píxel. Si no se usan, se pueden desactivar.

## Barra de contacto de toda la web («Contact us»)
El fragmento `WPCODE-contact-bar-whatsapp-telegram.html` sustituye al fragmento actual de la barra en WPCode. Parte de la versión publicada y, además, incluye:
- **Opción Telegram** (@thefaces2025) debajo de WhatsApp, con el mismo paso de consentimiento: sin marcar la casilla no se abre.
- **Origen en el mensaje:** WhatsApp y Telegram llevan el mensaje automático más de dónde viene la persona (página y campaña). En las páginas de inversión el mensaje es el del proyecto y el del idioma.
- **Texto de consentimiento:** ahora nombra Telegram como destino de los datos, en los 10 idiomas.
- **Errata corregida:** el botón «Call» en español decía «Ll am ar»; ahora dice «Llamar».
- **El arreglo de WhatsApp y Telegram va dentro:** no hace falta activar también `WPCODE-whatsapp-fix-sitewide.html`.
- **Corrección del arreglo:** fuera de las páginas de inversión, el arreglo ya no cambia los enlaces de Telegram. Antes ponía el mensaje de inversiones en cualquier página.

Se ha probado en la portada, Ubud 49%, Ubud inversión y la política de privacidad, en ordenador y en móvil:
- Sin consentimiento, el enlace no se abre.
- Los eventos son los mismos de siempre: `thefaces_contact_click` con `contact_method: telegram` y el `contact_link_click` de Site Kit.
- No hay errores de JavaScript.
- La página Ubud 49% oculta esta barra a propósito, porque tiene su propia barra de contacto.

Queda por decidir:
- El «Call» de la barra sigue en +34 644 744 557, como en la versión publicada.
- La política de privacidad debería mencionar Telegram como canal de contacto.

## Archivos
- `WPCODE-contact-bar-whatsapp-telegram.html`: la barra de contacto con Telegram más el arreglo de WhatsApp y Telegram, en un solo fragmento. Se genera con `build_contact_bar.py` a partir de `contact-bar-live-base.html`, que es la copia de la versión publicada.
- `PEGAR-the-faces-ubud-venta.html`: la página Ubud 49% completa, lista para pegar en su widget HTML. Lleva WhatsApp y Telegram con mensaje automático. Se genera con `build_pages.py` y después `whatsapp-fix/pegar_ubud49.py`.
- `WPCODE-whatsapp-fix-sitewide.html`: el fragmento para WPCode que lo corrige todo en la web en vivo.
- `wa_fix.py` y `messages.json`: el script que limpia el código de cada página y los mensajes por proyecto e idioma.
- Archivos de origen en `thefaces/2-PARTNERS-thefacespeace/`: todos usan ya +62 821 4708 7927.

## Pendiente
1. **Publicar en la web en vivo.** El acceso automático a WordPress está bloqueado. La pantalla de acceso tiene una verificación anti-robots (Jetpack Protect) y no puedo resolverla automáticamente. Hay dos opciones:
   - **A, rápida:** pegar el fragmento en WPCode (instrucciones en el chat). Corrige todo de inmediato.
   - **B, completa:** guardar una contraseña de aplicación como Network secret del entorno. Así se puede limpiar también el código de origen de cada página.
2. **Número español +34 644 744 557** en /meeting-presentation/ y /potential-collaboration-opportunity-the-faces-x-kronos-sathorn/, y como «Tel» en el pie de página de toda la web. ¿Se cambia por +62 821 4708 7927?
3. **/privacy-policy/** muestra +62 851 9022 8802 como contacto legal. ¿Se mantiene?
4. **Email mal escrito** en /premium-wellness-investment-opportunities/: `info@thefacespace.com` en lugar de `info@thefacespeace.com`. Los correos se pierden.
5. **Español por defecto:** algunas páginas (por ejemplo /invest-in-an-operating-spa-in-ubud-bali/) salen en español aunque el visitante no lo sea. Ocurre porque el idioma del WordPress es español y esas páginas lo toman como preferencia.
6. **Formulario de 5 páginas:** el selector de idioma del formulario («Request a call») no deja cambiar de idioma y siempre lo muestra en español. Ocurre en Sanur ×2, Own a premium spa, From Bali to the world y Wellness investment opportunities. El fallo ya existía.
7. **Fuera de la web:** el vídeo promocional de Ubud y la presentación para inversores todavía muestran +62 851 9022 8802. Los textos para Meta ya están corregidos.
8. **Seguridad:** la contraseña del usuario de auditoría de WordPress quedó escrita en el chat. Hay que cambiarla o borrar ese usuario.
