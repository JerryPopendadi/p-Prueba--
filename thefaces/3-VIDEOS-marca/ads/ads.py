# -*- coding: utf-8 -*-
"""THE FACES PARTNERS · ad videos for YouTube and Meta (EN, RU) in 9:16, 4:5 and 16:9, with original music.

  python3 ads.py                 all ads, languages and formats
  python3 ads.py A1 en 9x16      filter by ad, language and/or format

Voice-over: save the ElevenLabs MP3 as voz/A1-EN.mp3 (etc.) and run again: cuts and captions follow
the pauses of the voice and the music ducks under it. Without the MP3 the ad has music only.
Writes out/THE-FACES-PARTNERS-<ad>-<LANG>-<format>.mp4 and .srt, and TEXTOS-ADS.md.
"""
import html
import json
import os
import subprocess
import sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..'))
from videos_marca import timing, voice_text  # noqa: E402
from guiones import LEGAL  # noqa: E402

SRC = os.path.join(D, 'src')
OUT, TMP, VOZ = os.path.join(D, 'out'), os.path.join(D, '_tmp'), os.path.join(D, 'voz')
LOGO = os.path.join(D, '..', 'media', 'logo-white.png')
FPS = 30
LANGS = ['en', 'ru']
FORMATS = {'9x16': (1080, 1920), '4x5': (1080, 1350), '16x9': (1920, 1080), '1x1': (1080, 1080)}
PANEL = (110, 80, 518, 920)          # 16:9 layout: video panel x, y, w, h
END_DUR = {'A1': 4.2, 'A2': 4.2, 'A3': 3.0, 'A4': 4.5, 'A5': 5.0}
GAP = 0.45                           # breathing room after each line when there is no voice

# Source clips (Instagram exports of THE FACES Ubud, 720x1280). Regions keep burned-in captions out of frame.
CLIP = {
    'Y': 'y88b98pgu3c6.mp4',  # professional shoot: guest journey, facial, massage, tea
    'C': 'cgyapb97epim.mp4',  # professional shoot: client day, massages, embroidered towel
    'B': 'blqwyycnpw74.mp4',  # guest visit: entrance, reception, rituals, head spa
    'L': 'l7uzdm3flipt.mp4',  # staff preparing the spa (caption at the bottom: cropped out)
    'W': 'wlw6whnie1un.mp4',  # lounge, roses (caption at the top: cropped out)
    'A': 'ac6noj7s8dee.mp4',  # night entrance sign, interiors
    # Bali footage (464x848): rice fields, a walk through the fields, guests arriving and in the lounge
    'RF': os.path.join(D, '..', 'media', 'rice-fields.mov'),
    'RT': os.path.join(D, '..', 'media', 'rice-terraces.mov'),
    'RW': os.path.join(D, '..', 'media', 'rice-walk.mov'),
    'GD': os.path.join(D, '..', 'media', 'guests-day.mp4'),
}
SIZE = {'RF': (464, 848), 'RT': (464, 848), 'RW': (464, 848), 'GD': (464, 848)}
REGION = {'L': (0, 0, 1, 0.75), 'W': (0, 0.27, 1, 0.73)}

ADS = [
    {'id': 'A1', 'slug': 'silent-partner', 'title': 'Silent partner',
     'scenes': [
         {'en': 'What if you owned part of a spa that *already works?*',
          'ru': 'Что, если стать совладельцем спа, который *уже работает?*',
          'shots': [('Y', 1.0), ('C', 3.0)], 'kicker': True},
         {'en': 'THE FACES Ubud, Bali. Three years open. Real guests, a full team.',
          'ru': 'THE FACES Ubud, Бали. Три года работы. Реальные гости, сильная команда.',
          'shots': [('A', 0.2), ('B', 13.5), ('L', 1.0)]},
         {'en': "You don't run it. *We do,* every single day.",
          'ru': 'Управлять не нужно. *Этим каждый день* занимаемся мы.',
          'shots': [('C', 18.0), ('Y', 14.0)]},
         {'en': 'Every month, you receive a report with *the real numbers.*',
          'ru': 'Каждый месяц вы получаете отчёт *с реальными цифрами.*',
          'shots': [('Y', 18.0), ('B', 21.2)]},
         {'en': 'Up to *49%* is open to partners.',
          'ru': 'Партнёрам открыто *до 49%* спа.',
          'shots': [('W', 12.6), ('L', 4.0)]},
         {'en': 'Book a 30-minute call with the founders.',
          'ru': 'Запишитесь на 30-минутный звонок с основателями.',
          'shots': [('Y', 5.0)]},
     ]},
    {'id': 'A2', 'slug': 'family-capital', 'title': 'A place you can visit',
     'scenes': [
         {'en': 'Most assets live *on paper.*',
          'ru': 'Большинство активов существует *только на бумаге.*',
          'shots': [('C', 9.0), ('B', 40.0)], 'kicker': True},
         {'en': 'This one you can *walk into.*',
          'ru': 'В этот можно *просто зайти.*',
          'shots': [('B', 0.0), ('L', 6.2)]},
         {'en': 'A Bali spa brand, run by its founders *since 2013.*',
          'ru': 'Спа-бренд на Бали, которым *с 2013 года* управляют сами основатели.',
          'shots': [('B', 5.0), ('A', 16.0)]},
         {'en': 'Partner shares through an Indonesian company, PT PMA. *Your lawyer can verify it.*',
          'ru': 'Доля партнёра — через индонезийскую компанию PT PMA. *Ваш юрист может это проверить.*',
          'shots': [('B', 21.0), ('Y', 2.0)]},
         {'en': 'Lease, licences and accounts can be *reviewed before you sign.*',
          'ru': 'Аренду, лицензии и отчётность можно *проверить до подписания.*',
          'shots': [('B', 30.0), ('B', 17.0)]},
         {'en': 'A real place your family can visit, see and *be proud of.*',
          'ru': 'Настоящее место, куда ваша семья может приехать и *которым можно гордиться.*',
          'shots': [('Y', 7.0), ('C', 13.0), ('Y', 18.6)]},
         {'en': 'Meet the founders. Book a call.',
          'ru': 'Познакомьтесь с основателями. Запишитесь на звонок.',
          'shots': [('L', 1.0)]},
     ]},
    {'id': 'A3', 'slug': 'bumper-15s', 'title': '15-second cut',
     'scenes': [
         {'en': 'A working spa in *Bali.*', 'ru': 'Работающий спа *на Бали.*',
          'shots': [('A', 0.2), ('Y', 1.0)], 'kicker': True},
         {'en': 'A partner seat. *We run it.*', 'ru': 'Место партнёра. *Управляем мы.*',
          'shots': [('C', 18.5), ('Y', 8.0)]},
         {'en': 'Monthly reports. Seats from *USD 250,000.*', 'ru': 'Ежемесячные отчёты. Доля — *от 250 000 USD.*',
          'shots': [('B', 17.0), ('W', 15.4)]},
     ]},
    {'id': 'A4', 'slug': 'life-in-bali', 'title': 'A life in Bali, a business that already works',
     'formats': ['1x1'],
     'scenes': [
         {'en': 'Dreaming of a life *in Bali?*',
          'ru': 'Мечтаете о жизни *на Бали?*',
          'shots': [('RW', 0.3), ('RT', 0.2)], 'kicker': True},
         {'en': 'What if it came with a business *that already works?*',
          'ru': 'А если к ней прилагается бизнес, *который уже работает?*',
          'shots': [('B', 4.0), ('B', 8.4)]},
         {'en': 'THE FACES Ubud. Open daily for three years, *with real guests.*',
          'ru': 'THE FACES Ubud. Работает каждый день уже три года, *с реальными гостями.*',
          'shots': [('C', 4.4), ('B', 14.0)]},
         {'en': '*No headaches:* our team runs the spa every day.',
          'ru': '*Без головной боли:* спа каждый день управляет наша команда.',
          'shots': [('W', 12.6), ('B', 22.0), ('L', 13.6)]},
         {'en': 'You receive a monthly report. *We take care of the rest.*',
          'ru': 'Вы получаете ежемесячный отчёт. *Остальное — наша забота.*',
          'shots': [('B', 18.0), ('A', 42.0)]},
         {'en': 'Partner stakes of up to *49%*, from *USD 250,000.*',
          'ru': 'Доля партнёра до *49%* — от *250 000 USD.*',
          'shots': [('L', 4.6), ('C', 7.2)]},
         {'en': 'Visit the spa. Meet the founders. *Then decide.*',
          'ru': 'Приезжайте в спа. Познакомьтесь с основателями. *Потом решайте.*',
          'shots': [('GD', 0.3), ('GD', 28.4)]},
     ]},
    {'id': 'A5', 'slug': 'rituals', 'title': 'The Five Elements rituals (web film, quiet style)',
     'formats': ['16x9'], 'style': 'quiet',
     'end': {'label': {'en': 'THE FACES Ubud', 'ru': 'THE FACES Ubud'},
             'cta': {'en': 'Five Elements rituals · Bali', 'ru': 'Ритуалы пяти стихий · Бали'},
             'kicker': {'en': 'THE FACES Ubud · Bali', 'ru': 'THE FACES Ubud · Бали'}},
     'scenes': [
         {'en': 'Not just a treatment. *A ritual.*',
          'ru': 'Не просто процедура. *Ритуал.*',
          'shots': [('B', 0.5), ('B', 6.0)], 'kicker': True},
         {'en': 'Every visit begins *with a cup of tea.*',
          'ru': 'Каждый визит начинается *с чашки чая.*',
          'shots': [('Y', 0.0), ('B', 16.0)]},
         {'en': 'Five Elements guide every ritual: *Earth, Water, Fire, Air and Love.*',
          'ru': 'Пять стихий ведут каждый ритуал: *Земля, Вода, Огонь, Воздух и Любовь.*',
          'shots': [('A', 26.0), ('Y', 2.4), ('B', 27.0)]},
         {'en': 'The head spa: *warm water and silence.*',
          'ru': 'Хед-спа: *тёплая вода и тишина.*',
          'shots': [('B', 56.6), ('B', 59.0)]},
         {'en': 'Face care with natural textures, *slow and precise.*',
          'ru': 'Уход за лицом с натуральными текстурами, *медленно и точно.*',
          'shots': [('Y', 6.0), ('B', 48.6)]},
         {'en': 'And afterwards, *tea by the window.*',
          'ru': 'А после — *чай у окна.*',
          'shots': [('Y', 17.6), ('B', 61.0)]},
         {'en': 'A house guests *come back to.*',
          'ru': 'Дом, в который *хочется возвращаться.*',
          'shots': [('W', 13.0), ('A', 68.0)]},
     ]},
]
END = {
    'label': {'en': 'THE FACES PARTNERS', 'ru': 'THE FACES PARTNERS'},
    'cta': {'en': 'Book a call with the founders', 'ru': 'Звонок с основателями'},
    'site': 'thefacespeace.com',
    'kicker': {'en': 'Spa partnerships · Bali', 'ru': 'Партнёрство в спа · Бали'},
}

# ---------- helpers ----------


def ff(args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + args, check=True)


def hl(t):
    """*accent* -> gold span."""
    out, acc = '', False
    for part in html.escape(t).split('*'):
        out += ('<span class="acc">%s</span>' % part) if acc else part
        acc = not acc
    return out


def plain(t):
    return t.replace('*', '')


FONT = ('<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@200;300;400;500;600&display=swap&subset=cyrillic" rel="stylesheet">')
BASE_CSS = ('html,body{margin:0;background:transparent}*{box-sizing:border-box}'
            '.c{position:relative;overflow:hidden;font-family:Montserrat,Arial,sans-serif;color:#fff}'
            '.acc{color:#E3C27E}'
            '.kick{font-size:22px;font-weight:500;letter-spacing:.32em;text-transform:uppercase;color:#E3C27E}'
            '.rule{width:64px;height:2px;background:#C9A35A;margin:26px 0 30px}'
            '.dark{background:#0d1511;background-image:radial-gradient(1200px 900px at 50% 40%,rgba(201,163,90,.10),transparent 70%),'
            'linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);'
            'background-size:auto,72px 72px,72px 72px}')


QUIET = {'on': False}
QFONT = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400'
         '&family=Manrope:wght@400;500;600&display=swap&subset=cyrillic" rel="stylesheet">')
QCSS = ('html,body{margin:0;background:transparent}*{box-sizing:border-box}'
        '.c{position:relative;overflow:hidden;font-family:"Cormorant Garamond",Georgia,serif;color:#F5F1E9}'
        '.acc{color:#C5B6A1;font-style:italic}'
        '.kick{font-family:Manrope,Arial,sans-serif;font-size:19px;font-weight:500;letter-spacing:.3em;text-transform:uppercase;color:#A18A64}'
        '.rule{width:64px;height:1px;background:#A18A64;margin:26px 0 30px}'
        '.dark{background:#1B2B24;background-image:radial-gradient(1100px 800px at 60% 45%,rgba(197,182,161,.07),transparent 70%)}')


def page(w, h, body, extra=''):
    if QUIET['on']:
        body = body.replace('rgba(201,163,90,.55)', 'rgba(161,138,100,.6)').replace('#C9A35A', '#A18A64')
        return ('<!doctype html><meta charset=utf-8>%s<style>%s.c{width:%dpx;height:%dpx}%s</style><body><div class="c">%s</div>'
                % (QFONT, QCSS, w, h, extra, body))
    return ('<!doctype html><meta charset=utf-8>%s<style>%s.c{width:%dpx;height:%dpx}%s</style><body><div class="c">%s</div>'
            % (FONT, BASE_CSS, w, h, extra, body))


def ov_text(fmt, text, kicker, lang):
    w, h = FORMATS[fmt]
    n = len(plain(text))
    kick = '<div class="kick">%s</div><div class="rule"></div>' % html.escape((QUIET.get('kick') or END['kicker'])[lang]) if kicker else ''
    if fmt == '16x9':
        size = 62 if n < 60 else 52
        if QUIET['on']:
            size = 80 if n < 45 else 70 if n < 70 else 62
        body = ('<div style="position:absolute;left:760px;right:120px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">'
                '%s<div style="font-size:%dpx;font-weight:%d;line-height:1.14;letter-spacing:-.01em;text-wrap:balance">%s</div></div>'
                % (kick, size, 400 if QUIET['on'] else 300, hl(text)))
        return page(w, h, body)
    if fmt == '1x1':
        size = 54 if n < 45 else 48 if n < 70 else 43
    else:
        size = (64 if n < 55 else 56 if n < 80 else 50) if fmt == '9x16' else (58 if n < 55 else 50 if n < 80 else 45)
    top = {'9x16': 1010, '4x5': 820, '1x1': 640}[fmt]
    shade = ('<div style="position:absolute;left:0;right:0;top:%dpx;height:%dpx;'
             'background:linear-gradient(rgba(8,12,10,0),rgba(8,12,10,.55) 35%%,rgba(8,12,10,.55) 70%%,rgba(8,12,10,0))"></div>'
             % (top - 160, 560))
    if fmt == '1x1':   # square: darker band and a slightly heavier weight, so the line stays readable on bright shots
        shade = ('<div style="position:absolute;left:0;right:0;top:%dpx;bottom:0;'
                 'background:linear-gradient(rgba(8,12,10,0),rgba(8,12,10,.72) 40%%,rgba(8,12,10,.78))"></div>' % (top - 170))
    body = shade + ('<div style="position:absolute;left:80px;right:80px;top:%dpx;text-align:center">'
            '<div style="display:inline-block;text-align:center">%s</div>'
            '<div style="font-size:%dpx;font-weight:%d;line-height:1.2;letter-spacing:-.01em;text-wrap:balance;'
            'text-shadow:0 2px 18px rgba(0,0,0,.45)">%s</div></div>') % (top, kick.replace('class="rule"', 'class="rule" style="margin:22px auto 26px"'), size, 400 if fmt == '1x1' else 300, hl(text))
    return page(w, h, body)


def ov_frame(fmt):
    """Static layer: logo (and, in 16:9, the dark background with the panel frame)."""
    w, h = FORMATS[fmt]
    if fmt == '16x9':
        x, y, pw, ph = PANEL
        body = ('<div class="dark" style="position:absolute;inset:0"></div>'
                '<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:#000"></div>'
                '<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;border:1px solid rgba(201,163,90,.55)"></div>'
                '<img src="file://%s" style="position:absolute;left:760px;top:96px;height:46px;opacity:.9">'
                '<div style="position:absolute;left:760px;bottom:92px;font-family:Manrope,Montserrat,sans-serif;font-size:18px;letter-spacing:.28em;color:rgba(255,255,255,.55)">THEFACESPEACE.COM</div>'
                ) % (x, y, pw, ph, x - 14, y - 14, pw + 28, ph + 28, LOGO)
        return page(w, h, body)
    top = {'9x16': 140, '4x5': 70, '1x1': 54}[fmt]
    body = ('<div style="position:absolute;left:0;right:0;top:0;height:%dpx;background:linear-gradient(rgba(0,0,0,.42),rgba(0,0,0,0))"></div>'
            '<img src="file://%s" style="position:absolute;top:%dpx;left:50%%;transform:translateX(-50%%);height:%dpx;opacity:.85">'
            ) % (top + 200, LOGO, top, {'9x16': 58, '4x5': 48, '1x1': 44}[fmt])
    return page(w, h, body)


def ov_end(fmt, lang, ad=None):
    w, h = FORMATS[fmt]
    E = dict(END, **((ad or {}).get('end') or {}))
    s = {'4x5': .86, '1x1': .78}.get(fmt, 1)
    body = ('<div class="dark" style="position:absolute;inset:0"></div>'
            '<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 90px">'
            '<img src="file://%s" style="height:%dpx;opacity:.95">'
            '<div class="kick" style="margin-top:%dpx">%s</div><div class="rule" style="margin:26px auto 34px"></div>'
            '<div style="font-size:%dpx;font-weight:300;line-height:1.2;max-width:900px">%s</div>'
            '<div style="margin-top:%dpx;border:1.5px solid #C9A35A;color:#fff;font-size:%dpx;font-weight:500;letter-spacing:.24em;'
            'text-transform:uppercase;padding:22px 44px;border-radius:2px">%s</div>'
            '<div style="margin-top:%dpx;font-size:%dpx;font-weight:300;opacity:.8;max-width:880px;line-height:1.5">%s</div>'
            '</div>') % (LOGO, 104 * s, 40 * s, html.escape(E['label'][lang]), 60 * s, html.escape(E['cta'][lang]),
                         44 * s, 26 * s, html.escape(END['site']), 70 * s, 24 if fmt == '1x1' else 22 * s, html.escape(LEGAL[lang]))
    return page(w, h, body)


def render(pages):
    todo = []
    for png, w, h, doc in pages:
        hp = png[:-4] + '.html'
        open(hp, 'w', encoding='utf-8').write(doc)
        todo.append([hp, w, h])
    lst = os.path.join(TMP, 'list.json')
    json.dump(todo, open(lst, 'w'))
    subprocess.run(['node', os.path.join(D, 'render.js'), lst], check=True)


# ---------- video ----------

ENC = ['-c:v', 'libx264', '-crf', '20', '-maxrate', '9M', '-bufsize', '18M', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
GRADE = ('eq=contrast=1.06:saturation=1.06:gamma=0.98,'
         'colorbalance=rs=0.02:bs=-0.03:rm=0.01:bm=-0.015:rh=0.015:bh=-0.02,vignette=angle=0.55')


def shot(code, start, frames, w, h, out):
    sw, sh = SIZE.get(code, (720, 1280))
    rx, ry, rw, rh = REGION.get(code, (0, 0, 1, 1))
    rx, ry, rw, rh = rx * sw, ry * sh, rw * sw, rh * sh
    a = w / h
    if rw / rh > a:
        cw, ch = rh * a, rh
    else:
        cw, ch = rw, rw / a
    cx, cy = rx + (rw - cw) / 2, ry + (rh - ch) / 2
    dur = frames / FPS
    vf = ('fps=%d,crop=%d:%d:%d:%d,scale=%d:%d:flags=lanczos,%s,'
          "scale=w='%d*(1+0.055*t/%.3f)':h=-2:eval=frame:flags=bicubic,crop=%d:%d,"
          'unsharp=5:5:0.45,noise=alls=2:allf=t,setsar=1,format=yuv420p'
          ) % (FPS, cw, ch, cx, cy, w, h, GRADE, w, dur, w, h)
    ff(['-ss', '%.2f' % start, '-i', os.path.join(SRC, CLIP[code]), '-vf', 'tpad=stop_mode=clone:stop_duration=4,' + vf,
        '-frames:v', str(frames)] + ENC + [out])


def make(ad, lang, fmt, music_cache):
    aid = ad['id']
    QUIET['on'] = ad.get('style') == 'quiet'
    QUIET['kick'] = (ad.get('end') or {}).get('kicker')
    tmp = os.path.join(TMP, '%s-%s-%s' % (aid, lang, fmt))
    os.makedirs(tmp, exist_ok=True)
    W, H = FORMATS[fmt]
    vw, vh = (PANEL[2], PANEL[3]) if fmt == '16x9' else (W, H)
    voz = os.path.join(VOZ, '%s-%s.mp3' % (aid, lang.upper()))
    voz = voz if os.path.exists(voz) else None
    scenes = ad['scenes']
    starts, speech_end, mode = timing(scenes, lang, voz)
    if not voz:  # music only: give every line time to be read
        durs = [max(2.2, len(voice_text(s[lang], lang)) / (14.0 if lang == 'en' else 12.5) + GAP) for s in scenes]
        starts = [sum(durs[:i]) for i in range(len(durs))]
        speech_end = sum(durs) - GAP * 0.5
    body_end = speech_end + 0.5
    bounds = starts + [body_end]
    fr = [round(t * FPS) for t in bounds]
    end_frames = round(END_DUR[aid] * FPS)

    pages = [(os.path.join(tmp, 'frame.png'), W, H, ov_frame(fmt)), (os.path.join(tmp, 'end.png'), W, H, ov_end(fmt, lang, ad))]
    for i, sc in enumerate(scenes):
        pages.append((os.path.join(tmp, 'txt-%02d.png' % i), W, H, ov_text(fmt, sc[lang], sc.get('kicker'), lang)))
    render(pages)

    segs = []
    for i, sc in enumerate(scenes):
        n = len(sc['shots'])
        cut = [fr[i] + round((fr[i + 1] - fr[i]) * j / n) for j in range(n + 1)]
        for j, (code, st) in enumerate(sc['shots']):
            seg = os.path.join(tmp, 'seg-%02d-%d.mp4' % (i, j))
            shot(code, st, cut[j + 1] - cut[j], vw, vh, seg)
            segs.append(seg)
    lst = os.path.join(tmp, 'concat.txt')
    open(lst, 'w').write(''.join("file '%s'\n" % s for s in segs))
    body = os.path.join(tmp, 'body.mp4')
    ff(['-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', body])

    # composite: frame + video + texts (fading)
    T = fr[-1] / FPS
    inputs = ['-i', body, '-loop', '1', '-framerate', str(FPS), '-t', '%.3f' % T, '-i', os.path.join(tmp, 'frame.png')]
    if fmt == '16x9':
        fc = '[1:v]format=yuv420p[bg];[bg][0:v]overlay=%d:%d[v0]' % (PANEL[0], PANEL[1])
    else:
        fc = '[0:v][1:v]overlay=0:0[v0]'
    last = 'v0'
    for i in range(len(scenes)):
        a, b = fr[i] / FPS, fr[i + 1] / FPS
        d = b - a
        inputs += ['-loop', '1', '-framerate', str(FPS), '-t', '%.3f' % d, '-i', os.path.join(tmp, 'txt-%02d.png' % i)]
        k = i + 2
        fc += (';[%d:v]format=rgba,fade=t=in:st=0.15:d=0.45:alpha=1,fade=t=out:st=%.3f:d=0.3:alpha=1,setpts=PTS-STARTPTS+%.3f/TB[t%d]'
               ';[%s][t%d]overlay=0:0:eof_action=pass[v%d]') % (k, max(0.5, d - 0.32), a, i, last, i, i + 1)
        last = 'v%d' % (i + 1)
    fc += ';[%s]format=yuv420p[vo]' % last
    comp = os.path.join(tmp, 'comp.mp4')
    ff(inputs + ['-filter_complex', fc, '-map', '[vo]', '-frames:v', str(fr[-1])] + ENC + [comp])
    endseg = os.path.join(tmp, 'end.mp4')
    ff(['-loop', '1', '-framerate', str(FPS), '-i', os.path.join(tmp, 'end.png'), '-vf',
        "format=rgb24,scale=w='%d*(1+0.025*t/%.2f)':h=-2:eval=frame,crop=%d:%d,fade=t=in:st=0:d=0.35,setsar=1,format=yuv420p"
        % (W, END_DUR[aid], W, H), '-frames:v', str(end_frames)] + ENC + [endseg])
    lst2 = os.path.join(tmp, 'concat2.txt')
    open(lst2, 'w').write("file '%s'\nfile '%s'\n" % (comp, endseg))
    video = os.path.join(tmp, 'video.mp4')
    ff(['-f', 'concat', '-safe', '0', '-i', lst2, '-c', 'copy', video])

    # music (one track per ad and timing) + optional voice
    total = (fr[-1] + end_frames) / FPS
    key = (aid, round(T, 2), round(total, 2))
    if key not in music_cache:
        wav = os.path.join(TMP, 'music-%s-%.2f-%.2f.wav' % key)
        subprocess.run([sys.executable, os.path.join(D, 'musica.py'), wav, '%.3f' % total, '%.3f' % T,
                        str({'A1': 7, 'A2': 11, 'A3': 5, 'A4': 13, 'A5': 17}[aid])], check=True)
        music_cache[key] = wav
    wav = music_cache[key]
    name = 'THE-FACES-PARTNERS-%s-%s-%s-%s' % (aid, ad['slug'], lang.upper(), fmt)
    out = os.path.join(OUT, name + '.mp4')
    if voz:
        afc = ('[1:a]loudnorm=I=-27:TP=-3,aresample=48000,aformat=channel_layouts=stereo[m];'
               '[2:a]loudnorm=I=-16:TP=-1.5,aresample=48000,aformat=channel_layouts=stereo,apad,asplit[v][sc];'
               '[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];'
               '[md][v]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[ao]')
        ins = ['-i', video, '-i', wav, '-i', voz]
    else:
        afc = '[1:a]loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000[ao]'
        ins = ['-i', video, '-i', wav]
    ff(ins + ['-filter_complex', afc, '-map', '0:v', '-map', '[ao]', '-t', '%.3f' % total, '-c:v', 'copy',
              '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    # captions file (for YouTube)
    with open(os.path.join(OUT, name + '.srt'), 'w', encoding='utf-8') as fh:
        for i, sc in enumerate(scenes):
            a, b = fr[i] / FPS, fr[i + 1] / FPS
            fh.write('%d\n%s --> %s\n%s\n\n' % (i + 1, srt(a), srt(b - 0.05), plain(sc[lang])))
    print('%s  %.1f s  (%s)' % (os.path.relpath(out, D), total, mode if voz else 'music only'))


def srt(t):
    ms = int(round(t * 1000))
    return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
    args = sys.argv[1:]
    want_a = [a.upper() for a in args if a.upper() in [x['id'] for x in ADS]]
    want_l = [a.lower() for a in args if a.lower() in LANGS]
    want_f = [a for a in args if a in FORMATS]
    cache = {}
    for ad in ADS:
        if want_a and ad['id'] not in want_a:
            continue
        for lang in (want_l or LANGS):
            for fmt in (want_f or ad.get('formats') or [f for f in FORMATS if f != '1x1']):
                make(ad, lang, fmt, cache)
