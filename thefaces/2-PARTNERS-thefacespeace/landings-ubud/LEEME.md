# THE FACES Ubud · 4 landings (EN por defecto + RU) · v2

| Ruta | Público | Llamada a la acción |
|---|---|---|
| `/ubud-lifestyle/` | Vida en Bali y libertad de tiempo | Explore the Ubud opportunity |
| `/ubud-investor/` | Inversor experimentado | Request the financial pack |
| `/ubud-operating-partner/` | Socio silencioso | Discuss the investor role |
| `/ubud-family/` | Parejas y familias | Arrange a private family briefing |

- **Instalar en WordPress:** plugin `../plugin/thefaces-ubud-landings.zip`. Los pasos están en `../plugin/INSTALAR.md`.
- **Ver en local:** `python3 -m http.server` en esta carpeta y abrir `http://localhost:8000/`.
- **Cambiar textos o fotos:** se editan en `build_landings.py` y se ejecuta `python3 build_landings.py`. Eso regenera las páginas y el `.zip` del plugin.
- **Qué hay en las páginas:**
  - las tres fotos del spa que mandó la usuaria;
  - fotogramas de los vídeos de Ubud y fotos de thefacesbali.com;
  - un vídeo-recorrido de 16 s (`assets/tour.mp4`, sin sonido);
  - gráficos en directo: el paso de la facturación al pago del socio, los 12 meses con estrés, y precio ÷ beneficio de los comparables;
  - fundadores, pasos del proceso, preguntas frecuentes, navegación por secciones y CTA fijo en el móvil.
- **Simulador:** es un único modelo (`assets/app.js`).
- **Anuncios y medición:** `ANUNCIOS.md`.
- **Estado:** borrador con `noindex` hasta tener la validación financiera, la legal y la del canal de contacto.
