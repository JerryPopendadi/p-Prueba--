# THE FACES Ubud · 4 landings (EN por defecto + RU)

| Ruta | Público | Llamada a la acción |
|---|---|---|
| `/ubud-lifestyle/` | Vida en Bali y libertad de tiempo | Explore the Ubud opportunity |
| `/ubud-investor/` | Inversor experimentado | Request the financial pack |
| `/ubud-operating-partner/` | Socio silencioso | Discuss the investor role |
| `/ubud-family/` | Parejas y familias | Arrange a private family briefing |

- **Ver en local:** `python3 -m http.server` dentro de esta carpeta y abrir `http://localhost:8000/`. `index.html` enlaza las cuatro.
- **Cambiar textos:** se editan en `build_landings.py` y se ejecuta `python3 build_landings.py`. Cada texto está en inglés y en ruso uno al lado del otro.
- **Simulador:** es un único modelo, el mismo en las cuatro páginas (`assets/app.js`). La página del inversor añade la tabla de 12 meses y el estrés.
- **Anuncios y medición:** `ANUNCIOS.md`.
- **Estado:** borrador con `noindex`. No se publica hasta tener la validación financiera, la legal y la del canal de contacto.
- **Antes de publicar:** rellenar `leadEndpoint` y `calendarUrl` en `assets/app.js`.
- **Si van a WordPress:** pegarlas como widget HTML, cambiando las rutas `../assets/` por la URL de Medios, o subir la carpeta tal cual como páginas estáticas.
