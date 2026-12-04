# THE FACES · Vídeos de marca (9:16, con subtítulos y voz de ElevenLabs)

Son cuatro vídeos cortos, de 30 a 45 s, que cuentan quiénes somos y a qué nos dedicamos con un tono cercano. Cada uno está en **español, inglés y ruso**. Llevan subtítulos incrustados y salen en vertical 1080×1920, listos para Reels, Stories, TikTok y Shorts.

| Vídeo | De qué habla | Para quién |
|---|---|---|
| **V1 · Quiénes somos** | THE FACES abre y gestiona spas en Bali: hoy dos (Ubud y Sanur). Explica las tres formas de trabajar con nosotros. | Todos: primer contacto, perfil, anuncios de alcance |
| **V2 · Gestión, de la mano** | Quieres abrir un spa: buscamos el local y te acompañamos con los permisos, el diseño, el equipo y la apertura. Luego lo gestionamos día a día y cada mes recibes un informe con los números reales. | Quien quiere su propio spa |
| **V3 · Compra un spa que ya funciona** | Entrar en un spa abierto, con clientes y equipo, en vez de empezar de cero. Ahora, el 49 % de THE FACES Ubud. | Socios (lo más importante) |
| **V4 · THE FACES en tu ciudad** | Hoteles, locales y proyectos: concepto de los cinco elementos, rituales, formación y, si quieres, gestión. | Hoteles y emprendedores |

Todos terminan con la tarjeta de los fundadores y una pantalla final que reúne la llamada a la acción, la web, WhatsApp, Telegram y el aviso legal.

## Archivos

| Ruta | Qué es |
|---|---|
| `out/THE-FACES-V*-*-ES/EN/RU-9x16.mp4` | Los 12 vídeos. Ahora llevan subtítulos y van **sin voz**; el ritmo está calculado para la voz. |
| `out/*.srt` | Subtítulos aparte, por si la plataforma los pide como archivo |
| `ELEVENLABS-textos.md` | **Textos para grabar**, con la voz, los ajustes y el nombre de cada archivo |
| `voz/` | Aquí van las voces grabadas: `V1-ES.mp3`, `V1-EN.mp3`… |
| `guiones.py` | Los guiones, las escenas y las imágenes de cada vídeo. **Para cambiar un texto, se cambia aquí.** |
| `videos_marca.py` | El generador (Playwright + ffmpeg) |
| `media/` | Vídeos y logo propios usados en los montajes |

Los vídeos también usan fotos y vídeos de las otras dos carpetas: `../1-SPA-thefacesbali/assets/` y `../2-PARTNERS-thefacespeace/ubud-media/`, `deck-ubud/img/`.

## Cómo poner la voz

1. Abre `ELEVENLABS-textos.md`, copia el bloque del vídeo y el idioma, y genéralo en ElevenLabs con los ajustes indicados: un archivo por vídeo e idioma.
2. Guarda el MP3 en `voz/` con su nombre (`V3-ES.mp3`), o mándalo por el chat.
3. Ejecuta `python3 videos_marca.py V3 es`, o `python3 videos_marca.py` para todos.
   - El generador detecta las pausas de la voz.
   - Coloca cada corte y cada subtítulo donde empieza cada frase.
   - Ajusta el volumen a −16 LUFS.
4. La música se añade en Instagram o Meta, de su biblioteca con licencia y baja.

## Lo que dicen y lo que no dicen (a propósito)

- **No prometen beneficios.** En vez de «aseguramos que haya beneficios» dicen «nuestro trabajo es que tu spa funcione» y «cada mes recibes un informe con los números reales». Una promesa de beneficio en un anuncio de inversión es lo primero que rechazan Google y Meta, y en muchos países es ilegal.
- **No usan la palabra «franquicia».** En Indonesia la *waralaba* exige registro y años de historial, y en algunos estados de EE. UU. los anuncios de franquicia se registran. Dicen «llevar THE FACES a tu ciudad o a tu hotel», que es lo mismo sin el riesgo.
- **Aviso legal en la pantalla final:** «Información orientativa. No es una oferta pública. El beneficio varía y el capital puede perderse.»
- **V3 menciona el 49 % de Ubud.** Cuando se venda, hay que cambiar esa frase en `guiones.py` y volver a generar.
- Las imágenes del proyecto (renders) llevan la etiqueta «Visualización del proyecto» o «Diseño interior» para que nadie las confunda con un spa ya abierto.

## Otros vídeos de anuncios (ya hechos antes)

- `../2-PARTNERS-thefacespeace/contenido-4/reels/`: reels de inversores (v1–v3) y promo de Ubud 49 % con su voz (`UBUD-49-voz-ElevenLabs.md`).
- `../2-PARTNERS-thefacespeace/contenido-4/carrusel-video/`: carrusel de vídeo para Meta (EN y RU).
