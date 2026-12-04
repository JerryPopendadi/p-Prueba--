"""Ubud 49% ad videos (Google Ads / YouTube / Meta). python3 ubud_ads.py -> out-ubud/*.mp4
Formats: 9:16 1080x1920 (Reels, Stories, Shorts), 4:5 1080x1350 (Meta feed). EN + RU."""
import os, subprocess, json, html, sys
D = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'ubud-media') + os.sep
OUT = os.path.join(D, 'out-ubud'); OV = os.path.join(D, '_ov-ubud')
os.makedirs(OUT, exist_ok=True); os.makedirs(OV, exist_ok=True)

SCENES = {
 'en': [
  ('THE FACES UBUD · BALI', 'Own 49% of an operating spa', 'reel-1.mp4'),
  ('THE PARTICIPATION', 'US$300,000<br>for up to 49% of the shares', 'reel-2.mp4'),
  ('MONTHLY REPORTS', 'Up to 50% of the profit,<br>paid monthly', 'reel-3.mp4'),
  ('OPEN FOR ABOUT 3 YEARS', '4.9 ★ · 855 Google reviews<br>Real guests. A trained team.', 'reel-4.mp4'),
  ('UBUD, BALI', 'Visit the spa<br>before you decide', 'aerial.mp4'),
 ],
 'ru': [
  ('THE FACES UBUD · БАЛИ', 'Владейте 49% работающего SPA', 'reel-1.mp4'),
  ('УЧАСТИЕ', '300 000 US$<br>за долю до 49% акций', 'reel-2.mp4'),
  ('ЕЖЕМЕСЯЧНЫЕ ОТЧЁТЫ', 'До 50% прибыли,<br>выплата каждый месяц', 'reel-3.mp4'),
  ('РАБОТАЕТ ОКОЛО 3 ЛЕТ', '4.9 ★ · 855 отзывов в Google<br>Настоящие гости. Обученная команда.', 'reel-4.mp4'),
  ('УБУД, БАЛИ', 'Приезжайте посмотреть<br>до решения', 'aerial.mp4'),
 ],
}
END = {
 'en': ('REQUEST THE INVESTOR PACK', 'thefacespeace.com', 'Preliminary information. Not a public offer. Profit varies and capital can be lost.'),
 'ru': ('ЗАПРОСИТЕ ПРЕЗЕНТАЦИЮ', 'thefacespeace.com', 'Предварительная информация. Не публичная оферта. Прибыль меняется, капитал может быть потерян.'),
}
FORMATS = {'9x16': (1080, 1920, 300, 380), '4x5': (1080, 1350, 120, 150)}  # W,H, top safe, bottom safe
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500&family=Montserrat:wght@400;600;700&display=swap&subset=cyrillic" rel="stylesheet">'


def page(W, H, top, bot, body, grad=True):
    g = 'background:linear-gradient(180deg,rgba(8,14,10,.55) 0%%,rgba(8,14,10,0) 35%%,rgba(8,14,10,.82) 100%%);' if grad else ''
    return ('<!doctype html><meta charset=utf-8>' + FONTS + '<style>html,body{margin:0;background:transparent}'
            '.c{position:relative;width:%dpx;height:%dpx;font-family:Montserrat,sans-serif;color:#fff;%s}'
            '.t{position:absolute;left:70px;right:70px;bottom:%dpx}'
            '.eye{font-size:30px;letter-spacing:.22em;font-weight:600;color:#F2C45C;margin-bottom:26px}'
            'h1{margin:0;font-family:"Cormorant Garamond",serif;font-weight:500;font-size:%dpx;line-height:1.05;text-shadow:0 2px 26px rgba(0,0,0,.45)}'
            '.logo{position:absolute;left:70px;top:%dpx;height:64px}'
            '</style><body>' % (W, H, g, bot, 112 if W == 1080 and H == 1920 else 100, top - 120)
            + body)


def shot(path, html_str, W, H):
    hp = path.replace('.png', '.html'); open(hp, 'w').write(html_str)
    open(os.path.join(D, '_shot.js'), 'w').write(
        "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:%d}});"
        "await p.goto('file://%s');await p.waitForTimeout(1800);await p.screenshot({path:'%s',omitBackground:true});await b.close()})()" % (W, H, hp, path))
    subprocess.run(['node', os.path.join(D, '_shot.js')], check=True)


def make(lang, fmt):
    W, H, top, bot = FORMATS[fmt]
    clips = []
    logo = os.path.join(D, 'logo-white.png')
    for i, (eye, h, src) in enumerate(SCENES[lang]):
        png = os.path.join(OV, 'ub-%s-%s-%d.png' % (lang, fmt, i))
        body = '<div class="c"><img class="logo" src="file://%s"><div class="t"><div class="eye">%s</div><h1>%s</h1></div></div>' % (logo, eye, h)
        shot(png, page(W, H, top, bot, body), W, H)
        clip = os.path.join(OV, 'sc-%s-%s-%d.mp4' % (lang, fmt, i))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '1', '-i', MEDIA + 'ubud-' + src, '-loop', '1', '-i', png, '-t', '4.0',
                        '-filter_complex', '[0:v]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,zoompan=z=\'min(zoom+0.0004,1.08)\':d=1:s=%dx%d:fps=30,setsar=1[v];'
                        '[1:v]format=rgba,fade=t=in:st=0.15:d=0.5:alpha=1[o];[v][o]overlay=0:0,format=yuv420p' % (W, H, W, H, W, H),
                        '-r', '30', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-an', clip], check=True)
        clips.append(clip)
    # end card
    cta, url, legal = END[lang]
    png = os.path.join(OV, 'ub-%s-%s-end.png' % (lang, fmt))
    body = ('<div class="c" style="background:#0f1a14"><img src="file://%s" style="position:absolute;left:50%%;top:%dpx;height:120px;transform:translateX(-50%%)">'
            '<div style="position:absolute;left:70px;right:70px;top:%dpx;text-align:center"><div class="eye">THE FACES UBUD</div><h1 style="font-size:96px">49%% · US$300,000</h1>'
            '<div style="display:inline-block;margin-top:56px;background:#F2C45C;color:#14110D;font-size:34px;letter-spacing:.12em;font-weight:700;padding:30px 54px;border-radius:6px">%s</div>'
            '<div style="font-size:40px;margin-top:40px;letter-spacing:.06em">%s</div>'
            '<div style="font-size:24px;color:rgba(255,255,255,.7);margin-top:40px;line-height:1.5">%s</div></div></div>'
            ) % (logo, top + 20, int(H * 0.30), cta, url, legal)
    shot(png, page(W, H, top, bot, body, grad=False), W, H)
    endclip = os.path.join(OV, 'end-%s-%s.mp4' % (lang, fmt))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=0x0f1a14:s=%dx%d:r=30:d=5' % (W, H), '-loop', '1', '-i', png, '-t', '5',
                    '-filter_complex', '[1:v]format=rgba,fade=t=in:st=0:d=0.6:alpha=1[o];[0:v][o]overlay=0:0,format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-an', endclip], check=True)
    clips.append(endclip)
    n = len(clips); d = 0.4; inputs = []; fc = ''
    for c in clips: inputs += ['-i', c]
    last = '[0:v]'; off = 0
    for i in range(1, n):
        off += (4.0 if i - 1 < n - 1 else 5) - d
        fc += '%s[%d:v]xfade=transition=fade:duration=%s:offset=%.2f[x%d];' % (last, i, d, off, i); last = '[x%d]' % i
    total = off + 5
    outp = os.path.join(OUT, 'THE-FACES-Ubud-49-%s-%s.mp4' % (lang.upper(), fmt))
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-filter_complex', fc.rstrip(';'),
                    '-map', last, '-map', '%d:a' % n, '-t', '%.2f' % total, '-c:v', 'libx264', '-crf', '20', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', outp], check=True)
    print(outp, total)


if __name__ == '__main__':
    for lang in ('en', 'ru'):
        for fmt in ('9x16', '4x5'):
            make(lang, fmt)
