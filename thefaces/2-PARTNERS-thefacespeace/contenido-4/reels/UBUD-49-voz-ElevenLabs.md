# Ubud 49% · voice-over for ElevenLabs (EN · ES · RU)

Each text lasts about 30 seconds, follows the video cuts and matches the on-screen captions.
Paste it into ElevenLabs as it is: numbers are written out in words so the voice reads them correctly, and "…" adds a short pause.

## English
```
Three hundred thousand dollars… for forty-nine percent of an operating spa in Ubud.
Not a project on paper. A spa that already works.
Open for about three years. Real guests. A trained team.
Two floors: massage, face rituals and head spa.
In Ubud, the wellness heart of Bali.
You own up to forty-nine percent of the company. THE FACES runs the spa… and each month you receive a share of the profit, based on actual results.
Talk directly to the founders, and request the financial pack.
```

## Español
```
Trescientos mil dólares… por el cuarenta y nueve por ciento de un spa operativo en Ubud.
No es un proyecto sobre el papel. Es un spa que ya funciona.
Abierto desde hace unos tres años. Clientes reales. Un equipo formado.
Dos plantas: masajes, rituales faciales y head spa.
En Ubud, el corazón del bienestar de Bali.
Tienes hasta el cuarenta y nueve por ciento de la empresa. THE FACES gestiona el spa… y tú recibes cada mes una parte del beneficio, según los resultados reales.
Habla directamente con los fundadores y pide el dossier financiero.
```

## Русский
```
Триста тысяч долларов… за сорок девять процентов работающего спа в Убуде.
Это не проект на бумаге. Это спа-салон, который уже работает.
Открыт около трёх лет. Настоящие гости. Обученная команда.
Два этажа: массаж, уход за лицом и хэд-спа.
Убуд — сердце велнеса на Бали.
Вам принадлежит до сорока девяти процентов компании. Салоном управляет команда THE FACES… а вы каждый месяц получаете долю прибыли — по фактическим результатам.
Общайтесь напрямую с основателями и запросите финансовую презентацию.
```

## ElevenLabs settings
- **Model:** Eleven Multilingual v2. It is the most stable for Spanish and Russian.
- **Voice:** warm, calm and confident, in a narration or documentary style. Use a native voice for each language (Voice Library → filter by language: English, Spanish from Spain, Russian). Use the same voice gender in all three versions.
- **Settings:**

  | Setting | Value |
  |---|---|
  | Stability | 50 |
  | Similarity | 75 |
  | Style | 0–20 |
  | Speaker boost | on |
  | Speed | 1.0 (1.05 if the take is longer than 33 s) |
- **Pronunciation:**
  - If the Spanish voice reads "head spa" badly, write «jed spa».
  - If the Russian voice reads "THE FACES" badly, write «Зе Фейсес».
- **Export:** MP3 at 44.1 kHz, one file per language, named `voz-EN.mp3`, `voz-ES.mp3` and `voz-RU.mp3`.

## Next step
Upload the three MP3 files. The script `ubud_promo.py` puts them in `voz/`, fits the video to the voice and exports the final videos. Add music in Instagram or Meta from the licensed library, at a low volume under the voice.

The spoken text contains no amounts of earnings and no guarantees. The legal notice "not a public offer, profit varies, capital can be lost" appears on the end card of the video.
