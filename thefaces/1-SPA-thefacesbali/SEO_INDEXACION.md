# thefacesbali.com · Por qué no sale en Google y qué hacer

Revisión del 3 de diciembre de 2026. He revisado las 176 URL del sitemap tal como las ve Googlebot.

## Lo que está bien
- `robots.txt` no bloquea nada. Las 175 páginas responden 200 y llevan `index, follow`.
- Cada página tiene canonical propio y el `lang` correcto.
- Hay hreflang en 9 idiomas en todas las páginas.
- Cada página tiene un solo H1.
- Tiene datos estructurados: `DaySpa` de Ubud y Sanur, `Organization` y `FAQPage`.
- El sitemap de Yoast funciona: `https://thefacesbali.com/sitemap_index.xml`.

Por tanto, en la web no hay nada que impida a Google indexarla.

## Por qué no sale
1. **La web es muy nueva.** El contenido se publicó entre el 14 y el 28 de noviembre de 2026, hace 2 o 3 semanas. Sin ninguna ayuda, Google puede tardar semanas en encontrar un dominio nuevo.
2. **No parece estar dada de alta en Google Search Console.** La página no lleva la etiqueta de verificación de Google, y Site Kit está instalado pero sin Search Console conectado. Puede estar verificada por DNS; si es así, compruébalo en Search Console.
3. **La web antigua, thefacesworld.com (Tilda), sigue publicada** con el mismo spa: el mismo concepto «5 Elements & Love», las mismas reservas de Altegio y el mismo Instagram.
   - No enlaza a la nueva ni redirige.
   - Para Google son dos webs distintas del mismo negocio. La que tiene historial es la antigua.
   - Lo más probable es que las fichas de Google (Ubud y Sanur) e Instagram sigan apuntando a ella.
   - Además, tiene precios rotos: la página de limpieza facial muestra «Duration: 1500000000000 Min», «Rp.1.350.000000000».
4. **Casi nadie enlaza a thefacesbali.com.** Seobility contó 1 dominio, y ni thefacespeace.com ni thefacesworld.com la enlazan.

Un buscador independiente tampoco devuelve nada para `site:thefacesbali.com`, lo que encaja con que todavía no esté indexada.

## Qué hacer, por orden

### 1. Search Console (hoy, 15 minutos)
1. En WordPress, ve a **Site Kit → Ajustes → Conectar más servicios → Search Console**. Usa la cuenta de Google que gestiona las fichas de los salones. Si te pide verificar la web, acepta.
2. En Search Console:
   - Ve a **Sitemaps** y añade `sitemap_index.xml`.
   - En **Inspección de URLs**, pide la indexación de estas 10 páginas (es más o menos el máximo diario): `/`, `/ubud/`, `/sanur/`, `/menu/`, `/ru/`, `/ru/ubud/`, `/ru/sanur/`, `/ru/menu/`, `/five-elements/` y `/certificates/`. Al día siguiente, otras 10 en el resto de idiomas.
3. En **Bing Webmaster Tools**, usa «Importar desde Google Search Console». Bing alimenta también DuckDuckGo, Yahoo y la búsqueda de ChatGPT.

### 2. Redirigir thefacesworld.com a thefacesbali.com con 301 (lo que más ayuda)
Así Google traspasa el historial de la web antigua a la nueva, y quien tenga guardado el enlace antiguo (Instagram, códigos QR, tarjetas) llega a la nueva.

Tilda no puede redirigir a otro dominio: sus redirecciones 301 solo funcionan dentro del mismo dominio. Por eso el dominio tiene que apuntar al servidor de WordPress, donde lo redirige el plugin nuevo `thefaces-old-domain.zip`. Los pasos:

1. **WordPress:** ve a Plugins → Añadir nuevo → Subir `wordpress-plugin/thefaces-old-domain.zip` → Activar. No hace nada hasta que el dominio llegue al servidor, así que puedes activarlo ya.
2. **Hosting de thefacesbali.com:** añade `thefacesworld.com` (y `www`) como dominio adicional apuntando a la **misma carpeta** de WordPress, y activa su **certificado SSL**. Sin certificado, quien entre por `https://` verá un error antes de la redirección.
3. **Registrador de thefacesworld.com:** cambia solo los registros **A** de `@` y `www` a la IP del hosting, `74.208.236.243`. No toques los registros **MX** ni **TXT** (correo y verificaciones).
4. **Comprueba** que, al abrir `thefacesworld.com/prices`, llegas a `thefacesbali.com/menu/`.
5. **Tilda:** despublica el proyecto, pero no lo borres; queda como copia.
6. Si `thefacesworld.com` estaba en Search Console, ve a **Ajustes → Cambio de dirección** y elige `thefacesbali.com`.

| Página antigua (thefacesworld.com) | Página nueva (thefacesbali.com) |
|---|---|
| `/` | `/` |
| `/prices` | `/menu/` |
| `/certificate` | `/certificates/` |
| `/page64689419.html` (Vegan head spa rituals) | `/head-spa/` |
| `/page64689801.html` (Timeless beauty rituals) | `/face-massage/` |
| `/page64689905.html` (Foot & leg bliss) | `/body-massage/` |
| `/page64689967.html` (Conceptual spa programs) | `/five-elements/` |
| `/page64690089.html` (Cleansing menu) | `/skin-care/` |
| Cualquier otra dirección | `/` |

El plugin conserva los parámetros `utm_*`, `gclid` y `fbclid`. Lo he probado con todas las direcciones de la tabla.

Si no podéis tocar el hosting, queda la opción de que el registrador reenvíe el dominio a `https://thefacesbali.com/`. Es peor: todo va a la portada y a veces el reenvío no es 301.

### 3. Enlaces desde lo vuestro (esta semana)
- **Fichas de Google** (Google Business Profile), en el campo «Sitio web»:
  - Ubud: `https://thefacesbali.com/ubud/?utm_source=google&utm_medium=organic&utm_campaign=gbp-ubud`
  - Sanur: `https://thefacesbali.com/sanur/?utm_source=google&utm_medium=organic&utm_campaign=gbp-sanur`

  El enlace de reservas sigue siendo el de Altegio. Es el enlace más importante: las fichas ya tienen cientos de reseñas.
- **Biografía de Instagram** (@thefacesubud, @thefacesspaubud), TikTok y TripAdvisor: `thefacesbali.com`.
- **thefacespeace.com:** un enlace «Spa · Book a treatment» a thefacesbali.com en el menú o en el pie.

### 4. Enlaces de fuera (el primer mes)
- Pedid aparecer en las listas de «best spas in Ubud / Sanur» de Honeycombers Bali, NOW! Bali, Tripcanvas y What's New Indonesia.
- Pedid un enlace a los hoteles y villas partners y a los blogs de viajes que ya os conocen.

### 5. Plugin de la tienda 1.3.1
Instala `wordpress-plugin/thefaces-shop.zip`. Quita del sitemap la página `/tienda/`, que siempre redirige a `/prepay-treatments/`; Search Console la marcaría como «Página con redirección».

### 6. Más adelante: la tienda en Google
Las 56 fichas de tratamientos, en 9 idiomas, llevan `noindex` a propósito porque la tienda está en «modo oculto». Cuando los precios y las fotos sean los definitivos, actívala en **Ajustes → Lectura → THE FACES · Tienda → Mostrar la tienda en Google**. Son unas 500 páginas más que responden a búsquedas concretas, como «aqua glow ritual bali» o «head spa ubud price».

## Cuánto tarda (orientativo, nadie lo puede garantizar)
| Qué | Tiempo habitual desde que se da de alta en Search Console |
|---|---|
| Aparecer al buscar `site:thefacesbali.com` | De unos días a 2 semanas |
| Salir al buscar la marca («The Faces Spa Ubud», «The Faces Sanur») | De 1 a 4 semanas. Con la redirección 301 y las fichas enlazando, suele ser más rápido |
| Búsquedas largas («head spa ubud», «myofascial face massage bali», «спа в Убуде») | De 1 a 3 meses |
| Búsquedas competitivas («spa ubud», «massage sanur») | De 3 a 9 meses, según los enlaces y las reseñas. Ahí manda Google Maps: las fichas con reseñas salen antes que cualquier web |

## Pendiente de vosotros
- ¿Quién gestiona el dominio thefacesworld.com (registrador) y el hosting de thefacesbali.com? Si me lo decís, os doy los clics exactos.
- Mandadme los enlaces «Compartir» de las dos fichas de Google. Los pondré en el botón «Cómo llegar» y en los datos estructurados de la web; ahora son búsquedas de Maps, no la ficha exacta.
