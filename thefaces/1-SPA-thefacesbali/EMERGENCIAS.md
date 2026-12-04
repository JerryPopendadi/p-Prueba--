# thefacesbali.com · Qué hacer si algo falla

Cada problema tiene su arreglo rápido, que normalmente se hace en 5 minutos. Si no se resuelve, pasa al chat **«THE FACES · SPA (thefacesbali.com)»** con una captura y la dirección de la página.

---

## Lo primero, siempre (2 minutos)

1. Abre la página en **ventana de incógnito**, en el móvil y en el ordenador. Muchas veces es la caché.
2. Si has cambiado algo hoy (un plugin, una página, un ajuste), **deshaz ese cambio primero**.
3. Vacía la caché: el plugin de caché y, si lo hay, Cloudflare.
4. Haz una captura y apunta la hora.

---

## 1. Los clientes no pueden reservar

Los botones de la web llevan **directamente a Altegio**: la web no guarda nada antes.

1. Abre directamente la reserva de cada salón:
   - Ubud: `https://n831884.alteg.io/company/780725/personal/select-services?o=m-1`
   - Sanur: `https://n811764.alteg.io/company/762669/personal/select-services?o=m-1`
2. **Si falla también ahí**, es Altegio, no la web. Escribe a su soporte. Mientras tanto, las reservas entran por teléfono y WhatsApp: Ubud **+62 822 6699 9965** y Sanur **+62 813 3770 9190**.
3. **Si ahí funciona pero el botón de la web no**, ha cambiado un enlace de Altegio. Pásalo al chat del SPA y sale una versión nueva del plugin.

## 2. La web no carga, pantalla blanca o «error crítico»

1. WordPress envía un email al administrador con un **enlace de modo de recuperación**: entra con él y desactiva el último plugin que cambiaste.
2. Si no llega: **hosting → Administrador de archivos** (o FTP) → `wp-content/plugins/` → cambia el nombre de la carpeta del último plugin instalado o actualizado (por ejemplo `thefaces-spa` → `thefaces-spa-OFF`). WordPress lo desactiva y la web vuelve.
3. Luego vuelve a instalar la **versión anterior** del plugin. El chat del SPA te la da, porque cada versión está guardada en GitHub.
4. Si sigue caída, restaura la **copia de seguridad del hosting** de antes del problema.

## 3. Faltan imágenes

- Las imágenes y los vídeos de la web van **dentro del plugin THE FACES Spa** (`wp-content/plugins/thefaces-spa/assets/media`), no en GitHub.
- Si faltan de golpe: comprueba que el plugin está activo y que su carpeta no se ha renombrado. Si se subió una versión incompleta, vuelve a subir el `.zip` completo (Plugins → Añadir nuevo → Subir → Reemplazar).
- Si falta solo una imagen de una entrada o de un producto, es de Medios de WordPress: vuelve a subirla (las imágenes con nombre SEO están en `THE-FACES-imagenes-web/`).

## 4. Un precio o un tratamiento está mal

- **Altegio manda.** La web copia los precios de `src/menu.py`.
- Pasa al chat del SPA el precio o el tratamiento correcto. Sale una versión nueva del plugin y se sube en 2 minutos (Plugins → Añadir nuevo → Subir → Reemplazar).

## 5. La web desaparece de Google o baja mucho

1. **Ajustes → Lectura:** la casilla «Disuadir a los motores de búsqueda» tiene que estar **desmarcada**.
2. **Search Console → Páginas:** mira qué páginas salen como «no indexadas» y por qué.
3. **Yoast:** que no se haya puesto una página importante en «noindex».
4. Guía completa: `SEO_INDEXACION.md`.

## 6. Aparecen de nuevo los certificados de regalo o la tienda

- Los certificados se ocultan desde el plugin **THE FACES Spa**. Si vuelven, comprueba que el plugin está activo y en la última versión.
- La tienda de tratamientos (`/prepay-treatments/`) está oculta a propósito. Si da problemas, desactiva el plugin **THE FACES · Treatments shop page**: la web del spa sigue funcionando igual.

## 7. Cookies, píxel o estadísticas raros

- **No instales un segundo Google Tag Manager, Analytics ni píxel**: duplicaría los datos.
- El píxel de Meta y la verificación de dominio están dentro del plugin THE FACES Spa.
- GTM y Analytics van por Site Kit.
- Si un número se dispara de repente (visitas ×2, por ejemplo), es casi siempre una etiqueta repetida. Pásalo al chat con una captura.

## 8. Usuarios raros, spam o posible hackeo

1. **Usuarios:** borra los administradores que no conozcas.
2. **Contraseñas:** cámbialas todas (WordPress, hosting y correo) y activa la verificación en dos pasos.
3. **Plugins:** actualízalos y quita los que no se usen.
4. **Copia de seguridad:** si hay archivos cambiados, restaura una copia limpia del hosting.
5. **Usuario de auditoría:** la contraseña del usuario de auditoría de WordPress se escribió en un chat. **Cámbiala o borra ese usuario** si no está hecho.

---

## Antes de actualizar nada (para no romperlo)

1. Copia de seguridad en el hosting.
2. Actualiza **un plugin cada vez** y mira la web después de cada uno.
3. Prueba en el móvil:
   - la portada;
   - una página de salón;
   - el botón «Book» de Ubud y el de Sanur;
   - el cambio de idioma.

## Copias de seguridad y cómo recuperar

Hay dos cosas distintas que copiar:

**A. Los archivos del spa** (plugins, precios, textos, imágenes, guías). Están en GitHub con **puntos de recuperación fijos**: cada uno es un código de commit que no cambia aunque luego se modifique todo lo demás.

| Punto de recuperación | Qué contiene |
|---|---|
| 4 dic 2026 · `4906fea809e0` | Todo `1-SPA-thefacesbali/` con el plugin THE FACES Spa 1.7.2, thefaces-shop 1.3.1 y el resto de plugins |

- **Para recuperar:** pide en el chat del SPA «recupera la copia del spa del 4 de diciembre de 2026» (todo o solo un archivo o plugin).
- **Para descargarla tú misma:** `https://github.com/jerrypopendadi/p-prueba--/archive/4906fea809e0cd5c39142e839311cff6cf6f98a1.zip`. Con el repositorio en privado, el enlace solo funciona con tu sesión de GitHub abierta. Guarda también el `.zip` de la copia en tu ordenador o en Google Drive.
- Antes de cada cambio grande se hace un punto nuevo. Pídelo cuando quieras: «haz copia del spa».

**B. La web en vivo** (páginas de WordPress, ajustes, Medios subidos, productos y pedidos de WooCommerce). **Esto no está en GitHub** y solo se copia desde el hosting:

1. **Panel del hosting → Copias de seguridad:** activa la copia **diaria automática** y descarga ahora una completa (archivos + base de datos).
2. Si el hosting no las ofrece: instala **UpdraftPlus** (gratis) en WordPress → Ajustes → UpdraftPlus → programa copia **diaria** de la base de datos y **semanal** de archivos, con destino **Google Drive**. Pulsa «Hacer copia ahora».
3. **Para recuperar:** hosting → Copias → Restaurar la fecha anterior al problema. Con UpdraftPlus: Ajustes → UpdraftPlus → Copias existentes → Restaurar.

## Revisión de cada mes (10 minutos)

- **Search Console:** clics, páginas indexadas y errores nuevos.
- **Reseñas de Google** de los dos salones: contestarlas.
- **Reservas:** un clic en cada botón «Book» de la web.
- **Plugins:** pendientes de actualizar.
- **Copia de seguridad:** comprobar que la copia automática del hosting (o UpdraftPlus) tiene fecha reciente.

## Accesos que hay que tener a mano (sin contraseñas aquí)

| Para | Dónde |
|---|---|
| WordPress | thefacesbali.com/wp-admin |
| Reservas | Altegio (las dos sucursales) |
| Búsqueda | search.google.com/search-console |
| Estadísticas | WordPress → Site Kit, o analytics.google.com |
| Etiquetas | tagmanager.google.com |
| Meta (píxel) | business.facebook.com → Administrador de eventos |
| Fichas de Google | business.google.com (Ubud y Sanur) |
| Hosting y dominios | panel del hosting y del registrador (thefacesbali.com y thefacesworld.com) |

> Las contraseñas van en un gestor de contraseñas, **nunca** en el chat ni en este repositorio.
