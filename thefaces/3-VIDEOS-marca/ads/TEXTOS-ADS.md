# THE FACES PARTNERS · Anuncios en vídeo · textos para la voz y para las plataformas

Generado a partir de `ads.py`. Si cambias una frase, cámbiala allí y vuelve a ejecutar `python3 ads.py`.

## Qué hay

| Anuncio | Idea | Duración | Para |
|---|---|---|---|
| **A1 · Silent partner** | Ser copropietario de un spa que ya funciona: lo gestionamos nosotros e informamos cada mes | ~33 s | YouTube in-stream, Reels e historias de Meta |
| **A2 · A place you can visit** | Un activo que no está en un papel: se puede visitar, verificar y enseñar a la familia | ~38 s | YouTube in-stream, feed de Meta, inversores familiares |
| **A3 · 15-second cut** | Versión corta con el precio de entrada, para filtrar | ~11–15 s | YouTube no omitible (máx. 15 s), Shorts, historias |

Cada uno en **inglés y ruso** y en tres formatos:

- `9x16` (1080×1920): Reels, historias, YouTube Shorts.
- `4x5` (1080×1350): feed de Instagram y Facebook.
- `16x9` (1920×1080): YouTube in-stream y Discovery.

Llevan música original compuesta para estos anuncios (`musica.py`, sin derechos de terceros). También se puede quitar y poner música de la biblioteca de YouTube o de Meta.

## Cómo grabar la voz (ElevenLabs)

Los bloques de abajo ya están escritos para que la voz los lea bien: números en letra, «Зе Фейсес» en ruso, siglas separadas. Los subtítulos del vídeo no cambian.


1. Copia el bloque del anuncio y del idioma tal cual, con las líneas en blanco: cada línea es una escena y la pausa entre líneas coloca los cortes.
2. Genera un archivo por anuncio e idioma y guárdalo en `ads/voz/` con el nombre indicado (`A1-EN.mp3`, `A1-RU.mp3`…), o mándamelo por el chat.
3. Ejecuta `python3 ads.py A1 en`. Los cortes y los textos se ajustan a la voz, y la música baja sola cuando hablas.
4. Ajustes: la misma voz que en los vídeos de marca. Stability 50 · Similarity 75 · Style 15 · Speed 0.95, más pausado y con más peso, que suena más premium. Si la voz rusa lee mal «THE FACES», escribe «Зе Фейсес» solo en ElevenLabs.

## A1 · Silent partner

### English · archivo `A1-EN.mp3`

```
What if you owned part of a spa that already works?

THE FACES Ubud, Bali. Three years open. Real guests, a full team.

You don't run it. We do, every single day.

Every month, you receive a report with the real numbers.

Up to forty-nine percent is open to partners.

Book a thirty-minute call with the founders.
```

### Русский · archivo `A1-RU.mp3`

```
Что, если стать совладельцем спа, который уже работает?

Зе Фейсес Убуд, Бали. Три года работы. Реальные гости, сильная команда.

Управлять не нужно. Этим каждый день занимаемся мы.

Каждый месяц вы получаете отчёт с реальными цифрами.

Партнёрам открыто до сорока девяти процентов спа.

Запишитесь на тридцатиминутный звонок с основателями.
```

## A2 · A place you can visit

### English · archivo `A2-EN.mp3`

```
Most assets live on paper.

This one you can walk into.

A Bali spa brand, run by its founders since twenty thirteen.

Partner shares through an Indonesian company, a P-T P-M-A. Your lawyer can verify it.

Lease, licences and accounts can be reviewed before you sign.

A real place your family can visit, see and be proud of.

Meet the founders. Book a call.
```

### Русский · archivo `A2-RU.mp3`

```
Большинство активов существует только на бумаге.

В этот можно просто зайти.

Спа-бренд на Бали, которым с две тысячи тринадцатого года управляют сами основатели.

Доля партнёра — через индонезийскую компанию «Пэ-Тэ Пэ-Эм-А». Ваш юрист может это проверить.

Аренду, лицензии и отчётность можно проверить до подписания.

Настоящее место, куда ваша семья может приехать и которым можно гордиться.

Познакомьтесь с основателями. Запишитесь на звонок.
```

## A3 · 15-second cut

### English · archivo `A3-EN.mp3`

```
A working spa in Bali.

A partner seat. We run it.

Monthly reports. Seats from two hundred and fifty thousand dollars.
```

### Русский · archivo `A3-RU.mp3`

```
Работающий спа на Бали.

Место партнёра. Управляем мы.

Ежемесячные отчёты. Доля — от двухсот пятидесяти тысяч долларов.
```
## Textos para subir los anuncios

### YouTube (Google Ads · campaña de vídeo)

| | EN | RU |
|---|---|---|
| Título A1 | Own part of a spa in Bali that already works | Совладелец работающего спа на Бали |
| Título A2 | A Bali asset your family can visit | Актив на Бали, который можно увидеть своими глазами |
| Título A3 | A partner seat in a working Bali spa | Место партнёра в работающем спа на Бали |
| Titular largo | THE FACES Ubud: up to 49% for partners. We run the spa, you get a monthly report. | THE FACES Ubud: до 49% для партнёров. Спа управляем мы, вы получаете ежемесячный отчёт. |
| Descripción | Operating spa in Ubud, Bali. Book a call with the founders. Information only, not a public offer; capital can be lost. | Работающий спа в Убуде, Бали. Звонок с основателями. Только информация, не публичная оферта; капитал может быть потерян. |
| CTA | Book a call · Learn more | Записаться · Подробнее |

### Meta (Facebook / Instagram)

| | EN | RU |
|---|---|---|
| Texto principal A1 | THE FACES Ubud has been open for three years, with real guests and a full team. Partners can own up to 49%. We run the spa every day, and you receive a monthly report with the real numbers. Book a thirty-minute call with the founders. *Information only · not a public offer · capital can be lost.* | THE FACES Ubud работает три года: реальные гости, сильная команда. Партнёрам открыто до 49%. Спа ежедневно управляем мы, а вы каждый месяц получаете отчёт с реальными цифрами. Запишитесь на тридцатиминутный звонок с основателями. *Только информация · не публичная оферта · капитал может быть потерян.* |
| Texto principal A2 | Most assets live on paper. This one you can walk into. A Bali spa brand run by its founders since 2013. Lease, licences and accounts can be reviewed before you sign, and your lawyer can verify the structure. *Information only · not a public offer · capital can be lost.* | Большинство активов существует только на бумаге. В этот можно просто зайти. Спа-бренд на Бали, которым с две тысячи тринадцатого года управляют сами основатели. Аренду, лицензии и отчётность можно проверить до подписания, а структуру — с вашим юристом. *Только информация · не публичная оферта · капитал может быть потерян.* |
| Titular | Own part of a working spa in Bali | Доля в работающем спа на Бали |
| Descripción | Book a call with the founders | Звонок с основателями |
| Botón | Learn more / Book now | Подробнее / Записаться |

## A quién mostrarlos (el texto no menciona inversión: la segmentación hace ese trabajo)

- **Meta:**
  - Categoría especial **«Servicios financieros»**, obligatoria. Limita la edad, el sexo, el código postal y parte de la segmentación detallada.
  - Con esas limitaciones, funciona mejor la **audiencia Advantage+** con el vídeo como filtro, más públicos similares a quien ya dejó sus datos (hoja de leads) o vio el 75 % del vídeo.
  - Países sin verificación obligatoria: `legal/INFORME-legal.md` §1.2.
- **YouTube:**
  - **Segmentos personalizados** por búsquedas y webs, por ejemplo: *family office*, *private equity*, *angel investing*, *passive income business*, *buy business Bali*, *Bali property*, *PT PMA*, *семейный офис*, *пассивный доход бизнес*, *бизнес на Бали*.
  - Más **intereses afines**: «Inversores», «Viajeros de lujo».
  - **Remarketing** de visitantes de thefacespeace.com.
  - Excluye el contenido infantil y las apps de juegos.
- **Embudo:**
  - A1 y A2 para alcance y para crear públicos de quien vio el vídeo.
  - A3 para remarketing de quien vio más del 50 %.
  - Destino: la landing que corresponda (`landings-ubud/`).

## Antes de publicar

- No se promete beneficio ni rentabilidad, no se usa «franquicia» ni «invest», y el aviso legal va al final de cada vídeo y en el texto.
- A3 dice «desde USD 250.000» (precio de entrada de The White Temple). Si solo se anuncia Ubud, cambia la frase a «USD 300,000» en `ads.py`.
- **Derechos de imagen:** confirma que las personas que salen en los vídeos (huéspedes y modelos) firmaron autorización para anuncios.
- Los vídeos de origen son de 720p. Si tenéis los originales en 4K o 1080p, los anuncios saldrán más nítidos: ponlos en `src/` con el mismo nombre.
