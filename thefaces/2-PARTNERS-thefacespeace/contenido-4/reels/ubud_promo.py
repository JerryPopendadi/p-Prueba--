"""Ubud 49% promo in the fast 'Reels' style (short cuts, one caption per cut, gold highlight labels).
python3 ubud_promo.py -> out-ubud/THE-FACES-Ubud-49-promo-{EN,ES,RU}-9x16.mp4  (1080x1920, 30 fps).
Voice-over: put ElevenLabs files in voz/voz-EN.mp3, voz-ES.mp3, voz-RU.mp3; without them the track is silent."""
import os, subprocess, json
D = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'ubud-media') + os.sep
I = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'deck-ubud', 'img') + os.sep
OUT = os.path.join(D, 'out-ubud'); OV = os.path.join(D, '_ov-promo')
os.makedirs(OUT, exist_ok=True); os.makedirs(OV, exist_ok=True)
LOGO = os.path.join(D, 'logo-white.png')
W, H, FPS = 1080, 1920, 30

# (kind, source, start, duration, caption_html)
#   kind: v = video clip, i = still photo, card = framed photo(s) on dark grid, end = end card
def L(t): return '<span class="lab">%s</span>' % t
def A(t): return '<span class="acc">%s</span>' % t
def S(t): return '<div class="sm">%s</div>' % t

# shared cut list (kind, source, start, duration); captions per language follow the voice-over lines
CLIPS = [
  ('card', ['spa-room.jpg'], 0, 2.2),
  ('v', 'ubud-aerial.mp4', 2.0, 2.8),
  ('v', 'ubud-local.mp4', 0.3, 1.4),
  ('i', 'spa-front.jpg', 0, 1.4),
  ('v', 'ubud-reel-2.mp4', 1.0, 1.3),
  ('v', 'ubud-reel-1.mp4', 2.0, 1.2),
  ('v', 'ubud-reel-4.mp4', 1.2, 1.3),
  ('card', ['spa-interior.jpg', 'spa-detail.jpg'], 0, 1.6),
  ('v', 'ubud-reel-3.mp4', 1.5, 1.3),
  ('v', 'ubud-reel-1.mp4', 6.0, 1.2),
  ('i', 'ubud-sunrise.jpg', 0, 1.2),
  ('i', 'ubud-terraces.jpg', 0, 1.2),
  ('i', 'ubud-road.jpg', 0, 1.1),
  ('i', 'ubud-palms.jpg', 0, 1.6),
  ('v', 'ubud-reel-2.mp4', 6.0, 1.4),
  ('v', 'ubud-reel-3.mp4', 3.9, 1.6),
  ('i', 'spa-detail.jpg', 0, 1.4),
  ('card', ['founders.jpg'], 0, 1.9),
  ('v', 'ubud-reel-4.mp4', 4.0, 1.6),
  ('end', None, 0, 3.6),
]
def T(*lines): return ''.join('<div class="t">%s</div>' % x for x in lines)
CAPS = {
 'en': [L('$300,000'), T('for 49% of an', A('operating spa in Ubud')), T('not a project on paper'), T('a spa that already works'),
        T('open for about ' + A('3 years')), T('real guests'), T('a trained team'), L('169 m²') + T('on two floors'),
        T('massage, face rituals'), T('and ' + A('head spa')), L('Ubud, Bali'), T('the wellness heart'), T('of ' + A('Bali')),
        T('you own ' + A('up to 49%')), T('THE FACES runs the spa'), T('a monthly share of the profit'), T('based on ' + A('actual results')),
        T('talk directly', A('to the founders')), T('request the financial pack'), None],
 'es': [L('300.000 USD'), T('por el 49% de un', A('spa operativo en Ubud')), T('no es un proyecto sobre el papel'), T('es un spa que ya funciona'),
        T('abierto desde hace unos ' + A('3 años')), T('clientes reales'), T('un equipo formado'), L('169 m²') + T('en dos plantas'),
        T('masajes, rituales faciales'), T('y ' + A('head spa')), L('Ubud, Bali'), T('el corazón del bienestar'), T('de ' + A('Bali')),
        T('tienes ' + A('hasta el 49%')), T('THE FACES gestiona el spa'), T('una parte del beneficio cada mes'), T('según los ' + A('resultados reales')),
        T('habla directamente', A('con los fundadores')), T('pide el dossier financiero'), None],
 'ru': [L('$300 000'), T('за 49%', A('работающего спа в Убуде')), T('не проект на бумаге'), T('спа-салон, который уже работает'),
        T('открыт около ' + A('3 лет')), T('настоящие гости'), T('обученная команда'), L('169 м²') + T('на двух этажах'),
        T('массаж, уход за лицом'), T('и ' + A('хэд-спа')), L('Убуд, Бали'), T('сердце велнеса'), T('на ' + A('Бали')),
        T('вам принадлежит ' + A('до 49%')), T('салоном управляет THE FACES'), T('ваша доля прибыли каждый месяц'), T('по ' + A('фактическим результатам')),
        T('общайтесь напрямую', A('с основателями')), T('запросите финансовую презентацию'), None],
}
# cut times (s) synced to the ElevenLabs voice-over: start of each clip; the last value is where the end card starts
CUTS = {
 'en': [0, 2.25, 5.42, 7.17, 9.12, 10.93, 12.08, 13.42, 14.46, 16.15, 17.19, 18.08, 19.0, 19.76, 22.31, 24.09, 26.38, 28.19, 30.1, 31.9],
 'ru': [0, 1.87, 5.30, 7.26, 10.0, 11.73, 13.40, 14.85, 15.97, 17.82, 18.84, 19.66, 20.8, 21.68, 24.99, 27.78, 30.75, 32.52, 34.7, 37.1],
}
SEQ = {k: [c + (cap,) for c, cap in zip(CLIPS, v)] for k, v in CAPS.items()}
END = {
 'en': ('$300,000 · 49% · Ubud', 'Request the financial &amp; investment pack', 'Preliminary information. Not a public offer. Profit varies and capital can be lost.'),
 'es': ('300.000 USD · 49% · Ubud', 'Pide el dossier financiero y de inversión', 'Información preliminar. No es una oferta pública. El beneficio varía y el capital puede perderse.'),
 'ru': ('$300 000 · 49% · Убуд', 'Запросите финансовую презентацию', 'Предварительная информация. Не публичная оферта. Прибыль меняется, капитал может быть потерян.'),
}

HEAD = ('<!doctype html><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,300;0,400;0,600;1,300&display=swap&subset=cyrillic" rel="stylesheet">'
        '<style>html,body{margin:0;background:transparent}'
        '.c{position:relative;width:1080px;height:1920px;font-family:Montserrat,Arial,sans-serif;color:#fff;overflow:hidden}'
        '.dark{background-color:#0d1511;background-image:linear-gradient(rgba(255,255,255,.045) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.045) 2px,transparent 2px);background-size:96px 96px}'
        '.wm{position:absolute;top:150px;left:50%;transform:translateX(-50%);height:66px;opacity:.6}'
        '.grad{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.28),rgba(0,0,0,0) 22%,rgba(0,0,0,0) 48%,rgba(0,0,0,.3) 70%,rgba(0,0,0,.45))}'
        '.cap{position:absolute;left:70px;right:70px;top:1130px;text-align:center}'
        '.t{font-size:58px;font-weight:400;line-height:1.18;letter-spacing:-.01em;text-shadow:0 2px 18px rgba(0,0,0,.55),0 0 2px rgba(0,0,0,.35)}'
        '.acc{font-style:italic}'
        '.lab{display:inline-block;background:#C9A35A;color:#14241B;font-weight:600;font-size:68px;line-height:1.1;padding:10px 28px 12px;margin:0 0 18px;border-radius:8px;box-shadow:0 10px 30px rgba(0,0,0,.3);letter-spacing:-.01em}'
        '.sm{font-size:34px;font-weight:300;margin-top:14px;opacity:.92;text-shadow:0 2px 14px rgba(0,0,0,.6)}'
        '.ph{position:absolute;left:130px;width:820px;object-fit:cover;border-radius:30px;box-shadow:0 30px 80px rgba(0,0,0,.5)}'
        '</style><body>')


def html_overlay(cap):
    return HEAD + '<div class="c"><div class="grad"></div><img class="wm" src="file://%s"><div class="cap">%s</div></div>' % (LOGO, cap)


def html_card(photos, cap):
    if len(photos) == 1:
        ph = '<img class="ph" style="top:330px;height:760px" src="file://%s%s">' % (I, photos[0])
        top = 1150
    else:
        ph = ('<img class="ph" style="top:300px;height:470px" src="file://%s%s">' % (I, photos[0]) +
              '<img class="ph" style="top:800px;height:470px" src="file://%s%s">' % (I, photos[1]))
        top = 1330
    # the gold label sits over the top edge of the photo, the line(s) of text under it
    return HEAD + ('<div class="c dark">%s<img class="wm" src="file://%s"><div class="cap" style="top:%dpx">%s</div></div>' % (ph, LOGO, top, cap))


def html_end(lang):
    lab, cta, legal = END[lang]
    return HEAD + ('<div class="c dark" style="text-align:center">'
                   '<img src="file://%s" style="position:absolute;left:50%%;top:330px;height:120px;transform:translateX(-50%%)">'
                   '<div style="position:absolute;left:70px;right:70px;top:640px">'
                   '<span class="lab" style="font-size:62px;white-space:nowrap">%s</span>'
                   '<div style="margin:40px auto 0;display:inline-block;background:#F6F1E8;color:#14241B;font-weight:600;font-size:34px;letter-spacing:.06em;text-transform:uppercase;padding:30px 44px;border-radius:999px;max-width:860px;line-height:1.3">%s</div>'
                   '<div style="font-size:42px;font-weight:300;margin-top:56px">thefacespeace.com</div>'
                   '<div style="font-size:36px;font-weight:300;margin-top:18px;opacity:.9">WhatsApp +62 821 4708 7927</div>'
                   '<div style="font-size:26px;font-weight:300;margin:70px auto 0;max-width:820px;line-height:1.5;opacity:.72">%s</div>'
                   '</div></div>') % (LOGO, lab, cta, legal)


def render(pages):
    files = []
    for path, h in pages:
        hp = path.replace('.png', '.html'); open(hp, 'w', encoding='utf-8').write(h); files.append(hp)
    lst = os.path.join(OV, 'list.json'); json.dump(files, open(lst, 'w'))
    subprocess.run(['node', os.path.join(D, 'render.js'), lst], check=True)


GRADE = 'eq=saturation=1.22:contrast=1.07:brightness=0.012,colorbalance=rs=0.03:bs=-0.03'


def seg(kind, src, start, dur, png, out):
    zoom = "scale=w='iw*(1+0.06*t/%.2f)':h=-2:eval=frame,crop=%d:%d" % (dur, W, H)
    if kind == 'v':
        inp = ['-ss', str(start), '-t', '%.2f' % dur, '-i', M + src]
        base = '[0:v]fps=%d,scale=%d:%d:force_original_aspect_ratio=increase:flags=lanczos,crop=%d:%d,unsharp=5:5:0.7,tpad=stop_mode=clone:stop_duration=3,%s,%s,setsar=1[v]' % (FPS, W, H, W, H, GRADE, zoom)
    elif kind == 'i':
        inp = ['-loop', '1', '-t', '%.2f' % dur, '-i', M + src if os.path.exists(M + src) else I + src]
        base = '[0:v]fps=%d,scale=%d:%d:force_original_aspect_ratio=increase:flags=lanczos,crop=%d:%d,%s,%s,setsar=1[v]' % (FPS, W, H, W, H, GRADE, zoom)
    else:  # card / end: the whole frame is the PNG, gentle push-in
        inp = ['-loop', '1', '-t', '%.2f' % dur, '-i', png]
        z = "scale=w='iw*(1+0.03*t/%.2f)':h=-2:eval=frame,crop=%d:%d" % (dur, W, H)
        base = '[0:v]fps=%d,format=rgb24,%s,setsar=1[v]' % (FPS, z)
        fc = base + (';[v]format=yuv420p[o]' if out.endswith('-00.mp4') else ';[v]fade=t=in:st=0:d=0.12,format=yuv420p[o]')  # no fade on frame 1 (thumbnail)
        subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-filter_complex', fc, '-map', '[o]', '-t', '%.2f' % dur, '-r', str(FPS),
                        '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-an', out], check=True)
        return
    fc = base + ';[1:v]format=rgba,fade=t=in:st=0:d=0.16:alpha=1[ov];[v][ov]overlay=0:0,format=yuv420p[o]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-loop', '1', '-t', '%.2f' % dur, '-i', png, '-filter_complex', fc, '-map', '[o]',
                    '-t', '%.2f' % dur, '-r', str(FPS), '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-an', out], check=True)


def adur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                capture_output=True, text=True).stdout)


def make(lang):
    pages, plan = [], []
    voz = os.path.join(D, 'voz', 'voz-%s.mp3' % lang.upper())
    seq = list(SEQ[lang])
    if os.path.exists(voz) and lang in CUTS:
        c = CUTS[lang]; assert len(c) == len(seq), (len(c), len(seq))
        fr = [round(t * FPS) for t in c] + [round((c[-1] + seq[-1][3]) * FPS)]  # whole frames, so the cuts never drift
        seq = [x[:3] + ((fr[i + 1] - fr[i]) / FPS,) + x[4:] for i, x in enumerate(seq)]
    elif os.path.exists(voz):
        extra = adur(voz) + 0.6 - sum(x[3] for x in seq)
        if extra > 0:
            k, s0, st, du, cp = seq[-1]; seq[-1] = (k, s0, st, du + extra, cp)
    for k, (kind, src, start, dur, cap) in enumerate(seq):
        png = os.path.join(OV, '%s-%02d.png' % (lang, k))
        if kind == 'card': pages.append((png, html_card(src, cap)))
        elif kind == 'end': pages.append((png, html_end(lang)))
        else: pages.append((png, html_overlay(cap)))
        plan.append((kind, src, start, dur, png, os.path.join(OV, '%s-%02d.mp4' % (lang, k))))
    render(pages)
    for p in plan: seg(*p)
    lst = os.path.join(OV, 'concat-%s.txt' % lang)
    open(lst, 'w').write(''.join("file '%s'\n" % p[5] for p in plan))
    out = os.path.join(OUT, 'THE-FACES-Ubud-49-promo-%s-9x16.mp4' % lang.upper())
    aud = ['-i', voz, '-filter_complex', '[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo,apad[a]', '-map', '0:v', '-map', '[a]'] if os.path.exists(voz) else \
          ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-map', '0:v', '-map', '1:a']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst] + aud + ['-shortest', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
    print(out, sum(p[3] for p in plan))


if __name__ == '__main__':
    import sys
    for lang in (sys.argv[1:] or ['en', 'ru']):
        make(lang)
