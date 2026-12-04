# thefacespeace.com · Qué hacer si algo falla

Cada problema tiene su arreglo rápido, que normalmente se hace en 5 minutos. Si no se resuelve, pasa al chat **«THE FACES · PARTNERS (thefacespeace.com)»** con una captura y la dirección de la página.

---

## Lo primero, siempre (2 minutos)

1. Abre la página en **ventana de incógnito**, en el móvil y en el ordenador. Muchas veces es la caché.
2. Si has cambiado algo hoy (un plugin, una página, un fragmento de WPCode), **deshaz ese cambio primero**.
3. Vacía la caché: el plugin de caché de WordPress y, si lo hay, Cloudflare.
4. Haz una captura de lo que ves y apunta la hora.

---

## 1. El formulario no aparece o sale «The form could not load»

Las páginas toman el formulario **Forminator 703** de un fragmento que se carga en toda la web. Si no lo encuentran, muestran el email, WhatsApp y la agenda para no perder al contacto.

- **WordPress → Forminator:** el plugin está activo y el formulario 703 está **publicado**.
- **WPCode → Code Snippets:** el fragmento PHP del formulario 703 (archivo `wpcode-php-form-703-sitewide.php`) está **activo**, en «Run Everywhere».
- Vacía la caché y prueba en incógnito.
- **No edites ni dupliques el formulario 703**: lo usan todas las páginas.

## 2. Llegan contactos, pero no a la hoja o no llega el email

1. **Forminator → Submissions → 703.** ¿Está el envío?
   - **Sí** → el fallo está en la hoja (paso 2) o en el email (paso 3).
   - **No** → el problema es el formulario (punto 1).
2. **Hoja:**
   - **Forminator → 703 → Integrations → Webhook**: tiene que estar conectado a la dirección de Apps Script, la que termina en `/exec`.
   - En la hoja: **Extensiones → Apps Script → Implementar → Gestionar implementaciones**. Debe ser «Aplicación web», con acceso para «Cualquier usuario».
   - Si se cambió el código, hay que publicar una **versión nueva**.
   - Guía: `forminator-webhook-to-sheet.gs` (cabecera).
3. **Email:** **Forminator → 703 → Email Notifications**. Revisa también la carpeta de spam de info@thefacespeace.com.
4. Mientras tanto, **los contactos no se pierden**: están en Forminator → Submissions.

## 3. Google Ads no cuenta las conversiones

- La conversión se lanza **solo cuando el envío sale bien** (`generate_lead` + conversión directa).
- Comprobar:
  1. Haz un envío de prueba con **Tag Assistant** (tagassistant.google.com) abierto. Debe aparecer `generate_lead` y la etiqueta de Google Ads.
  2. **Google Ads → Objetivos → Conversiones**: la acción «Investor enquiry – Forminator 703», en **Principal**, Recuento «Una».
  3. Google tarda unas horas en mostrar conversiones. No cambies nada el mismo día.
- La web carga además otra etiqueta antigua de Google Ads. Si hay conversiones dobles o raras, empieza por ahí. Guías: `GUIA_FORMINATOR_CONVERSIONES.md` y `GUIA_CONVERSIONES_INVEST.md`.

## 4. Una página se ve rota, sale código o sale en otro idioma

- **Sale código en la página.** El HTML se pegó en un widget que no es «HTML», o el fragmento de WPCode está puesto con un tipo equivocado. Los `.php` van como «PHP Snippet» y los `.html` como «HTML Snippet».
- **Restaurar la página:**
  1. Elementor → icono de **Historial → Revisiones** → elegir la versión de antes del problema.
  2. Si no se arregla, vuelve a pegar el archivo `.html` de esta carpeta (**no el `.src.html`**) en el widget HTML. Tabla de qué archivo va en qué página: `CONTEXTO.md` §2.
- **Idioma:**
  - La landing y la página de Ubud detectan el idioma del móvil. Se puede forzar con `?lang=en` al final de la dirección.
  - Algunas páginas antiguas salen en español porque WordPress está en español: es un fallo conocido (`CONTEXTO.md` §5).

## 5. WhatsApp o Telegram llevan al número equivocado

- Los correctos son **WhatsApp +62 821 4708 7927** y **Telegram @thefaces2025**.
- En **WPCode**, el fragmento `whatsapp-fix/WPCODE-whatsapp-fix-sitewide.html` debe estar **activo**: corrige toda la web.
- La barra de contacto es `whatsapp-fix/WPCODE-contact-bar-whatsapp-telegram.html`.
- Informe completo: `whatsapp-fix/INFORME-auditoria-whatsapp.md`.

## 6. La web no carga, pantalla blanca o «error crítico»

1. WordPress envía un email al administrador con un **enlace de modo de recuperación**: entra con él y desactiva el último plugin que cambiaste.
2. Si no llega el email: **hosting → Administrador de archivos** (o FTP) → `wp-content/plugins/` → cambia el nombre de la carpeta del último plugin instalado o actualizado (por ejemplo, añade `-OFF`). WordPress lo desactiva y la web vuelve.
3. Si sigue caída: restaurar la **copia de seguridad del hosting** de antes del problema y avisar al hosting.

## 7. Google rechaza un anuncio

- **Motivo habitual:** «Servicios financieros» o promesas de rentabilidad.
- **Qué hacer:**
  1. Lee el motivo exacto en Google Ads → Anuncios → Estado.
  2. Quita del texto cualquier promesa de beneficio y palabras como «invest», «ROI» o «garantizado».
  3. Comprueba que la campaña no apunta a países que exigen la verificación de servicios financieros (`legal/INFORME-legal.md` §1.2).
  4. Edita el anuncio y vuelve a enviarlo, o recurre la decisión desde la misma pantalla.
- **Pausar o editar tú misma está bien.** Claude no cambia campañas sin tu permiso. **TFI 01 no se pausa**: es la que convierte.

## 8. Meta rechaza un anuncio o bloquea la cuenta

- La campaña tiene que estar en la **categoría especial «Servicios financieros»**.
- Nada de rentabilidades ni de «invest».
- Usa los textos de `contenido-4/reels/TEXTOS-INVERSORES-v2.md` y las reglas de `contenido-4/reels/ESTRATEGIA-META-INVERSORES.md`.
- Para recurrir: Business Support Home → Calidad de la cuenta → solicitar revisión.

## 9. Se dispara el gasto o llegan búsquedas basura

- Google Ads → campaña → **Palabras clave → Términos de búsqueda**.
- Añade como negativas las que no son de socios: pisos, casas, islas, yoga, retiros, empleo… Las listas están en `google-ads/`.
- Si el gasto se dispara, **pausa la campaña** (no TFI 01) y escribe en el chat de PARTNERS con una captura de la tabla de campañas.

## 10. Un inversor o una autoridad pregunta algo delicado

- **Un inversor:** usa `KIT-INVERSION.md` (respuestas rápidas, materiales, plantillas).
- **Una queja, un regulador o un abogado:** no respondas con cifras ni promesas. Responde que es «información orientativa, no una oferta pública», guarda el mensaje y habla con el abogado. Las preguntas preparadas para el abogado están en `legal/INFORME-legal.md` §8.

---

## Revisión de cada lunes (15 minutos)

1. **Hoja de leads:** filas nuevas y si se ha contestado a todas (menos de 24 h).
2. **Google Ads:**
   - campañas: clics, CTR, CPC, conversiones y cuota de impresiones perdida;
   - términos de búsqueda: añadir negativas.
3. **Meta:** resultados de los formularios, coste por contacto y comentarios sin contestar.
4. **Formulario:** un envío de prueba al mes con Tag Assistant.
5. Pega las capturas en el chat de PARTNERS si quieres un análisis.

## Accesos que hay que tener a mano (sin contraseñas aquí)

| Para | Dónde |
|---|---|
| WordPress | thefacespeace.com/wp-admin |
| Formularios y envíos | WordPress → Forminator |
| Fragmentos de toda la web | WordPress → WPCode |
| Hoja de leads | Google Drive de la cuenta de la empresa |
| Google Ads | ads.google.com (cuenta de PARTNERS) |
| Etiquetas | tagmanager.google.com y tagassistant.google.com |
| Meta | business.facebook.com (cuenta publicitaria THE FACES PARTNERS) |
| Búsqueda | search.google.com/search-console |

> Las contraseñas van en un gestor de contraseñas (Bitwarden, 1Password o el de Google), **nunca** en el chat ni en este repositorio. Activa la verificación en dos pasos en WordPress, Google y Meta.
