# -*- coding: utf-8 -*-
"""THE FACES · brand videos with subtitles (9:16, 1080x1920, 30 fps) and ElevenLabs voice-over.

  python3 videos_marca.py              all videos, all languages
  python3 videos_marca.py V3 es        only video V3 in Spanish

Writes out/THE-FACES-<V>-<slug>-<LANG>-9x16.mp4, the matching .srt and ELEVENLABS-textos.md.

Voice-over: save the ElevenLabs MP3 as voz/<V>-<LANG>.mp3 (e.g. voz/V3-ES.mp3) and run the script again.
It finds the pauses between sentences, moves every cut and subtitle onto the voice and adds the audio.
Without the MP3 the video is silent and timed for a calm ElevenLabs reading of the same text.
"""
import html
import json
import os
import re
import subprocess
import sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from guiones import VIDEOS, LANGS, SAY, CONTACT, LEGAL  # noqa: E402

ROOT = os.path.join(D, '..')
PFX = {
    'M': os.path.join(D, 'media'),
    'R': os.path.join(ROOT, '2-PARTNERS-thefacespeace', 'ubud-media'),
    'A': os.path.join(ROOT, '1-SPA-thefacesbali', 'assets'),
    'D': os.path.join(ROOT, '2-PARTNERS-thefacespeace', 'deck-ubud', 'img'),
    'P': os.path.join(ROOT, '2-PARTNERS-thefacespeace'),
}
OUT, TMP, VOZ = os.path.join(D, 'out'), os.path.join(D, '_tmp'), os.path.join(D, 'voz')
LOGO = os.path.join(D, 'media', 'logo-white.png')
W, H, FPS = 1080, 1920, 30
CPS = {'es': 15.4, 'en': 15.4, 'ru': 13.5}   # characters per second of a calm ElevenLabs read, pauses included
MAXC = {'es': 36, 'en': 36, 'ru': 34}        # max characters per subtitle
TAIL, END_DUR = 0.6, 3.8                     # seconds after the last word, end card
GRADE = 'eq=saturation=1.15:contrast=1.05:brightness=0.01'


def src(p):
    k, f = p.split(':', 1)
    path = os.path.join(PFX[k], f)
    assert os.path.exists(path), path
    return path


def tr(v, lang):
    return v[lang] if isinstance(v, dict) else v


# ---------- text ----------

def plain(t):
    return t.replace('*', '')


def voice_text(t, lang):
    t = plain(t)
    for a, b in SAY[lang].items():
        t = t.replace(a, b)
    return t


def words(t):
    """[(plain_word, html_word)] keeping the *accent* state across words."""
    out, acc = [], False
    for ph in NOBREAK:
        t = t.replace(ph, ph.replace(' ', '\u00a0'))
    for w in t.split(' '):
        if not w:
            continue
        h, p = '', ''
        for ch in w:
            if ch == '*':
                h += '</span>' if acc else '<span class="acc">'
                acc = not acc
                continue
            h += html.escape(ch)
            p += ch
        if acc:
            h += '</span>'
            nxt_open = True
        else:
            nxt_open = False
        out.append((p, h))
        if nxt_open:  # reopen on the next word
            out.append(('', '<span class="acc">'))
    # merge the reopen markers into the following word
    res = []
    pending = ''
    for p, h in out:
        if p == '' and h == '<span class="acc">':
            pending = h
            continue
        res.append((p, pending + h))
        pending = ''
    return res


NOBREAK = ['THE FACES', 'шаг за шагом', 'day by day', 'día a día', 'step by step']
FUNC = {
    'es': {'de', 'del', 'a', 'al', 'y', 'e', 'o', 'u', 'en', 'el', 'la', 'los', 'las', 'un', 'una', 'con', 'por', 'para', 'que', 'tu', 'tus', 'su', 'mi', 'lo', 'te', 'se', 'nos', 'es', 'sin', 'si', 'nuestro', 'nuestra', 'nuestros', 'nuestras'},
    'en': {'a', 'an', 'the', 'of', 'to', 'and', 'or', 'in', 'on', 'at', 'for', 'with', 'your', 'our', 'their', 'my', 'we', 'you', 'is', 'are', 'that', 'it', 'by', 'from', 'into', "we'll", "we're", "you'll"},
    'ru': {'в', 'во', 'и', 'с', 'со', 'к', 'ко', 'на', 'по', 'о', 'об', 'у', 'за', 'из', 'от', 'до', 'не', 'а', 'но', 'что', 'как', 'для', 'мы', 'вы',
           'наш', 'ваш', 'наше', 'наша', 'наши', 'ваше', 'ваша', 'ваши', 'свою', 'свой', 'своей', 'своё'},
}
# object pronouns stay with the verb before them
STICK = {'es': set(), 'en': {'it', 'you', 'them', 'us'}, 'ru': {'им', 'её', 'его', 'вам', 'нам'}}


def chunks(t, lang):
    """Split a sentence into subtitles of at most MAXC characters.
    Strong punctuation always ends a subtitle; long clauses are split into balanced pieces,
    preferring breaks after commas and never leaving a short function word at the end of a line."""
    ws, mx = words(t), MAXC[lang]
    # clauses: break after . ? ! (and after : when the clause is long enough)
    clauses, cur = [], []
    for w in ws:
        cur.append(w)
        if re.search(r'[.?!]$', w[0]) or (w[0].endswith(':') and len(' '.join(p for p, _ in cur)) > 18):
            clauses.append(cur)
            cur = []
    if cur:
        clauses.append(cur)
    out = []
    for cl in clauses:
        n = len(cl)
        L = [len(p) for p, _ in cl]

        def seglen(i, j):
            return sum(L[i:j]) + (j - i - 1)

        total = seglen(0, n)
        if total <= mx:
            out.append(cl)
            continue
        k = max(1, -(-total // mx))
        best = None
        for kk in (k, k + 1):
            target = total / kk
            INF = float('inf')
            # dp[j][m] = min cost to cover words[:j] with m pieces
            dp = [[INF] * (kk + 1) for _ in range(n + 1)]
            bk = [[0] * (kk + 1) for _ in range(n + 1)]
            dp[0][0] = 0
            for j in range(1, n + 1):
                for m in range(1, kk + 1):
                    for i in range(m - 1, j):
                        if dp[i][m - 1] == INF:
                            continue
                        ln = seglen(i, j)
                        if ln > mx and j - i > 1:
                            continue
                        c = (ln - target) ** 2 / 4
                        last = cl[j - 1][0]
                        c += 120  # every extra subtitle costs something: prefer fewer, fuller lines
                        if j < n:
                            nxt = cl[j][0]
                            if (last.lower() in FUNC.get(lang, ()) and not re.search(r'[,;:.?!]$', last)) or nxt.startswith('—'):
                                c += 400
                            if nxt.lower().strip(',.') in STICK.get(lang, ()):
                                c += 300
                            if re.search(r'[,;:—]$', last) and ln >= 16:
                                c -= 150
                            if j - i == 1:
                                c += 300
                        v = dp[i][m - 1] + c
                        if v < dp[j][m]:
                            dp[j][m], bk[j][m] = v, i
            if dp[n][kk] < INF and (best is None or dp[n][kk] < best[0]):
                pieces, j = [], n
                for m in range(kk, 0, -1):
                    i = bk[j][m]
                    pieces.append(cl[i:j])
                    j = i
                best = (dp[n][kk], pieces[::-1])
        out += best[1]
    # merge a very short piece into its neighbour when it fits
    def ln(c):
        return len(' '.join(p for p, _ in c))
    res = []
    for c in out:
        if res and (ln(c) < 9 or ln(res[-1]) < 9) and ln(res[-1] + c) <= mx + 4:
            res[-1] = res[-1] + c
        else:
            res.append(c)
    return [(' '.join(p for p, _ in c).replace('\u00a0', ' '), ' '.join(h for _, h in c if h).replace('\u00a0', '&nbsp;')) for c in res]


# ---------- timing ----------

def probe_dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                capture_output=True, text=True).stdout)


def silences(f):
    r = subprocess.run(['ffmpeg', '-v', 'info', '-i', f, '-af', 'silencedetect=noise=-35dB:d=0.2', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    return list(zip(st, en + [None] * (len(st) - len(en))))


def timing(scenes, lang, voz):
    """Start time of every scene, and the time the voice ends."""
    est = [len(voice_text(s[lang], lang)) / CPS[lang] for s in scenes]
    cum = [sum(est[:i]) for i in range(len(est) + 1)]
    if not voz:
        return cum[:-1], cum[-1], 'estimated'
    total = probe_dur(voz)
    sil = silences(voz)
    speech_end = total
    if sil and (sil[-1][1] is None or sil[-1][1] > total - 0.15):  # trailing silence (ffmpeg may close it at EOF)
        speech_end = sil[-1][0]
    lead = sil[0][1] if sil and sil[0][0] < 0.05 and sil[0][1] else 0.0
    inner = [(a, b) for a, b in sil if b is not None and a > 0.05]
    k = (speech_end - lead) / cum[-1]
    starts, prev = [0.0], 0.0
    for i in range(1, len(scenes)):
        target = lead + cum[i] * k
        cands = [(abs(b - target), b) for a, b in inner if b - prev > 0.8 and abs(b - target) < 1.6]
        t = min(cands)[1] - 0.06 if cands else target
        starts.append(t)
        prev = t
    return starts, speech_end, 'voice'


# ---------- overlays (HTML -> PNG) ----------

HEAD = ('<!doctype html><meta charset=utf-8>'
        '<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,300;0,400;0,500;0,600;1,400&display=swap&subset=cyrillic" rel="stylesheet">'
        '<style>html,body{margin:0;background:transparent}'
        '.c{position:relative;width:1080px;height:1920px;font-family:Montserrat,Arial,sans-serif;color:#fff;overflow:hidden}'
        '.dark{background-color:#0d1511;background-image:linear-gradient(rgba(255,255,255,.04) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.04) 2px,transparent 2px);background-size:96px 96px}'
        '.sub{position:absolute;left:40px;right:40px;bottom:470px;text-align:center}'
        '.box{display:inline-block;background:rgba(10,18,13,.62);border-radius:24px;padding:16px 30px 19px;'
        'font-size:50px;font-weight:500;line-height:1.24;letter-spacing:-.005em;text-shadow:0 1px 2px rgba(0,0,0,.35);text-wrap:balance;'
        '-webkit-box-decoration-break:clone;box-decoration-break:clone}'
        '.hook .box{font-size:58px;padding:18px 34px 22px}'
        '.acc{color:#EDD39A;font-weight:600}'
        '.ph{position:absolute;left:50%;transform:translateX(-50%);object-fit:cover;border-radius:30px;box-shadow:0 30px 80px rgba(0,0,0,.55)}'
        '.tag{position:absolute;left:50%;transform:translateX(-50%);background:rgba(246,241,232,.92);color:#14241B;font-size:24px;'
        'font-weight:600;letter-spacing:.08em;text-transform:uppercase;padding:10px 22px;border-radius:999px;white-space:nowrap}'
        '.lab{display:inline-block;background:#C9A35A;color:#14241B;font-weight:600;font-size:60px;line-height:1.1;padding:12px 30px 14px;'
        'border-radius:10px;box-shadow:0 10px 30px rgba(0,0,0,.3);white-space:nowrap}'
        '.cap{position:absolute;left:60px;right:60px;text-align:center;font-size:30px;font-weight:300;letter-spacing:.04em;opacity:.92}'
        '</style><body>')


def ov_static():
    return HEAD + ('<div class="c"><div style="position:absolute;left:0;right:0;top:0;height:360px;'
                   'background:linear-gradient(rgba(0,0,0,.38),rgba(0,0,0,0))"></div>'
                   '<div style="position:absolute;left:0;right:0;bottom:0;height:900px;'
                   'background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.34))"></div>'
                   '<img src="file://%s" style="position:absolute;top:150px;left:50%%;transform:translateX(-50%%);height:64px;opacity:.75">'
                   '</div>') % LOGO


def ov_sub(h, hook=False):
    return HEAD + '<div class="c"><div class="sub%s"><span class="box">%s</span></div></div>' % (' hook' if hook else '', h)


def img_size(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f],
                       capture_output=True, text=True).stdout.strip().split(',')
    return int(r[0]), int(r[1])


def ov_card(files, opts, lang):
    """Photo(s) framed on the dark background. Everything stays above y=1180 (the subtitles sit below)."""
    body, top_area, bottom_area = '', 300, 1150
    sizes = [img_size(f) for f in files]
    gap = 40
    widths = []
    for w, h in sizes:
        wd = 900 if w > h * 1.3 else 820
        widths.append((wd, round(wd * h / w)))
    total = sum(h for _, h in widths) + gap * (len(files) - 1)
    if total > bottom_area - top_area:  # tall portrait: limit the height
        scale = (bottom_area - top_area) / total
        widths = [(round(w * scale), round(h * scale)) for w, h in widths]
        total = bottom_area - top_area
    y = top_area + (bottom_area - top_area - total) // 2
    if opts.get('cap'):
        y -= 30
    first_y = y
    for f, (wd, ht) in zip(files, widths):
        body += '<img class="ph" style="top:%dpx;width:%dpx;height:%dpx" src="file://%s">' % (y, wd, ht, f)
        y += ht + gap
    last_bottom = y - gap
    if opts.get('tag'):
        body += '<div class="tag" style="top:%dpx">%s</div>' % (first_y - 34, html.escape(tr(opts['tag'], lang)))
    if opts.get('label'):
        body += '<div style="position:absolute;left:0;right:0;top:%dpx;text-align:center"><span class="lab">%s</span></div>' % (
            last_bottom - 52, html.escape(tr(opts['label'], lang)))
    if opts.get('cap'):
        body += '<div class="cap" style="top:%dpx">%s</div>' % (last_bottom + 26, html.escape(tr(opts['cap'], lang)))
    return HEAD + '<div class="c dark">%s</div>' % body


def ov_end(v, lang):
    e = v['end']
    contact = ''.join('<div style="font-size:%dpx;font-weight:300;margin-top:%dpx">%s</div>' % (40 if i == 0 else 34, 54 if i == 0 else 16, html.escape(c))
                      for i, c in enumerate(CONTACT))
    return HEAD + ('<div class="c dark" style="text-align:center">'
                   '<img src="file://%s" style="position:absolute;left:50%%;top:300px;height:120px;transform:translateX(-50%%)">'
                   '<div style="position:absolute;left:70px;right:70px;top:600px">'
                   '<span class="lab" style="font-size:54px">%s</span><br>'
                   '<div style="margin:44px auto 0;display:inline-block;background:#F6F1E8;color:#14241B;font-weight:600;font-size:34px;'
                   'letter-spacing:.06em;text-transform:uppercase;padding:30px 46px;border-radius:999px;max-width:860px;line-height:1.3">%s</div>'
                   '%s'
                   '<div style="font-size:25px;font-weight:300;margin:64px auto 0;max-width:840px;line-height:1.5;opacity:.75">%s</div>'
                   '</div></div>') % (LOGO, html.escape(tr(e['label'], lang)), html.escape(tr(e['cta'], lang)), contact, html.escape(LEGAL[lang]))


def render_pngs(pages):
    todo = []
    for png, h in pages:
        hp = png[:-4] + '.html'
        open(hp, 'w', encoding='utf-8').write(h)
        todo.append(hp)
    lst = os.path.join(TMP, 'list.json')
    json.dump(todo, open(lst, 'w'))
    subprocess.run(['node', os.path.join(D, 'render.js'), lst], check=True)


# ---------- video ----------

def ff(args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + args, check=True)


ENC = ['-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']


def shot(kind, f, start, frames, out, card_png=None):
    dur = frames / FPS
    zoom = "scale=w='iw*(1+0.05*t/%.3f)':h=-2:eval=frame,crop=%d:%d" % (dur, W, H)
    cover = 'scale=%d:%d:force_original_aspect_ratio=increase:flags=lanczos,crop=%d:%d' % (W, H, W, H)
    if kind == 'v':
        inp = ['-ss', '%.2f' % start, '-i', f]
        fc = '[0:v]fps=%d,%s,unsharp=5:5:0.6,tpad=stop_mode=clone:stop_duration=6,%s,%s,setsar=1,format=yuv420p[o]' % (FPS, cover, GRADE, zoom)
    elif kind == 'i':
        inp = ['-loop', '1', '-t', '%.3f' % (dur + 0.5), '-i', f]
        fc = '[0:v]fps=%d,%s,%s,%s,setsar=1,format=yuv420p[o]' % (FPS, cover, GRADE, zoom)
    elif kind == 'lb':
        inp = (['-ss', '%.2f' % start, '-i', f] if not f.lower().endswith(('.jpg', '.webp', '.png')) else ['-loop', '1', '-t', '%.3f' % (dur + 0.5), '-i', f])
        fc = ('[0:v]fps=%d,tpad=stop_mode=clone:stop_duration=6,split[a][b];'
              '[a]%s,boxblur=26:2,eq=brightness=-0.10:saturation=1.1[bg];'
              "[b]scale=%d:-2:flags=lanczos,%s,scale=w='iw*(1+0.04*t/%.3f)':h=-2:eval=frame[fg];"
              '[bg][fg]overlay=(W-w)/2:780-h/2,setsar=1,format=yuv420p[o]') % (FPS, cover, W, GRADE, dur)
    else:  # card
        inp = ['-loop', '1', '-t', '%.3f' % (dur + 0.5), '-i', card_png]
        fc = "[0:v]fps=%d,format=rgb24,scale=w='iw*(1+0.03*t/%.3f)':h=-2:eval=frame,crop=%d:%d,setsar=1,format=yuv420p[o]" % (FPS, dur, W, H)
    ff(inp + ['-filter_complex', fc, '-map', '[o]', '-frames:v', str(frames)] + ENC + [out])


def srt_time(t):
    ms = int(round(t * 1000))
    return '%02d:%02d:%02d,%03d' % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)


def make(v, lang):
    vid = v['id']
    tmp = os.path.join(TMP, '%s-%s' % (vid, lang))
    os.makedirs(tmp, exist_ok=True)
    voz = os.path.join(VOZ, '%s-%s.mp3' % (vid, lang.upper()))
    voz = voz if os.path.exists(voz) else None
    scenes = v['scenes']
    starts, speech_end, mode = timing(scenes, lang, voz)
    bounds = starts + [speech_end + TAIL]
    fr = [round(t * FPS) for t in bounds]
    end_frames = round(END_DUR * FPS)

    # subtitles: chunks inside each scene, proportional to their length
    subs = []
    for i, sc in enumerate(scenes):
        cs = chunks(sc[lang], lang)
        a, b = fr[i] / FPS, (fr[i + 1] / FPS) - (TAIL if i == len(scenes) - 1 else 0)
        wts = [len(p) + 4 for p, _ in cs]
        t = a
        for j, (p, h) in enumerate(cs):
            d = (b - a) * wts[j] / sum(wts)
            subs.append((t, t + d if j < len(cs) - 1 else fr[i + 1] / FPS, p, h, i == 0 and j == 0))
            t += d

    # overlays
    pages = [(os.path.join(tmp, 'static.png'), ov_static()), (os.path.join(tmp, 'end.png'), ov_end(v, lang))]
    for k, s in enumerate(subs):
        pages.append((os.path.join(tmp, 'sub-%02d.png' % k), ov_sub(s[3], s[4])))
    plan = []
    for i, sc in enumerate(scenes):
        n = len(sc['shots'])
        f0, f1 = fr[i], fr[i + 1]
        cut = [f0 + round((f1 - f0) * j / n) for j in range(n + 1)]
        for j, s in enumerate(sc['shots']):
            seg = os.path.join(tmp, 'seg-%02d-%d.mp4' % (i, j))
            card = None
            if s[0] == 'card':
                card = os.path.join(tmp, 'card-%02d-%d.png' % (i, j))
                pages.append((card, ov_card([src(x) for x in s[1]], s[2] if len(s) > 2 else {}, lang)))
                plan.append(('card', None, 0, cut[j + 1] - cut[j], seg, card))
            else:
                plan.append((s[0], src(s[1]), s[2] if len(s) > 2 else 0, cut[j + 1] - cut[j], seg, None))
    render_pngs(pages)
    for p in plan:
        shot(*p)
    endseg = os.path.join(tmp, 'seg-end.mp4')
    shot('card', None, 0, end_frames, endseg, os.path.join(tmp, 'end.png'))
    lst = os.path.join(tmp, 'concat.txt')
    open(lst, 'w').write(''.join("file '%s'\n" % p[4] for p in plan) + "file '%s'\n" % endseg)
    base = os.path.join(tmp, 'base.mp4')
    ff(['-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base])

    # subtitles + logo, then the voice
    body_end = fr[-1] / FPS
    inputs = ['-i', base, '-i', os.path.join(tmp, 'static.png')]
    fc = "[0:v][1:v]overlay=0:0:enable='lt(t,%.3f)'[v0]" % body_end
    last = 'v0'
    for k, s in enumerate(subs):
        inputs += ['-i', os.path.join(tmp, 'sub-%02d.png' % k)]
        fc += ";[%s][%d:v]overlay=0:0:enable='between(t,%.3f,%.3f)'[v%d]" % (last, k + 2, s[0], s[1] - 0.001, k + 1)
        last = 'v%d' % (k + 1)
    fc += ';[%s]format=yuv420p[vo]' % last
    na = len(subs) + 2
    if voz:
        inputs += ['-i', voz]
        fc += ';[%d:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo,apad[ao]' % na
    else:
        inputs += ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo']
        fc += ';[%d:a]anull[ao]' % na
    name = 'THE-FACES-%s-%s-%s-9x16' % (vid, v['slug'], lang.upper())
    out = os.path.join(OUT, name + '.mp4')
    total = (fr[-1] + end_frames) / FPS
    ff(inputs + ['-filter_complex', fc, '-map', '[vo]', '-map', '[ao]', '-t', '%.3f' % total,
                 '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                 '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out])
    with open(os.path.join(OUT, name + '.srt'), 'w', encoding='utf-8') as fh:
        for k, s in enumerate(subs):
            fh.write('%d\n%s --> %s\n%s\n\n' % (k + 1, srt_time(s[0]), srt_time(s[1]), s[2]))
    print('%s  %.1f s  (%s timing, %d subtitles)' % (os.path.relpath(out, D), total, mode, len(subs)))


# ---------- ElevenLabs texts ----------

def textos():
    L = {'es': 'Español', 'en': 'English', 'ru': 'Русский'}
    md = ['# THE FACES · Vídeos de marca · textos para ElevenLabs', '',
          'Generado por `videos_marca.py` a partir de `guiones.py`. Si cambias un texto, cámbialo en `guiones.py`.', '',
          '## Cómo grabar', '',
          '1. Copia el bloque de texto tal cual, con las líneas en blanco: cada línea es una frase del vídeo y la pausa entre frases sirve para colocar los cortes.',
          '2. Genera **un archivo por vídeo e idioma**, no frase a frase.',
          '3. Descárgalo en MP3 con el nombre indicado (por ejemplo `V3-ES.mp3`) y guárdalo en `voz/`, o mándamelo por el chat.',
          '4. Ejecuta `python3 videos_marca.py`. Los cortes y los subtítulos se ajustan solos a la voz.', '',
          '## Voz y ajustes', '',
          '- **Voz:** la misma del vídeo de Ubud, «Martin Osborne – Intimate and Warm», en los tres idiomas, para que la marca suene igual. Si en español o en ruso suena con acento, elige una voz nativa cálida en Voice Library (filtra por idioma) y mantén el mismo género.',
          '- **Modelo:** el mismo que usaste para Ubud. Si dudas, Eleven Multilingual v2 es el más estable en español y en ruso.',
          '- **Ajustes:** Stability 50 · Similarity 75 · Style 15 · Speaker boost activado · Speed 1.0.',
          '- **Pronunciación:** si la voz rusa lee mal «THE FACES», escribe «Зе Фейсес» solo en el texto de ElevenLabs. Los subtítulos no cambian.',
          '- **Música:** ponla en Instagram o Meta, de su biblioteca con licencia, baja, debajo de la voz.', '',
          '## Si quieres crear una voz nueva (Voice Design)', '',
          'Pega esta descripción en ElevenLabs → Voices → Voice Design:', '',
          '```',
          'Warm, calm male narrator in his early forties. Close and friendly, as if talking to one person over coffee, with a soft smile in the voice. Unhurried pace, clear diction, natural pauses. Premium and trustworthy, never salesy or like a radio announcer.',
          '```', '',
          'Para una voz femenina, cambia «male narrator in his early forties» por «female narrator in her late thirties».', '']
    for v in VIDEOS:
        md += ['## %s · %s' % (v['id'], v['title']['es']), '']
        for lang in LANGS:
            t = '\n\n'.join(voice_text(s[lang], lang) for s in v['scenes'])
            est = sum(len(voice_text(s[lang], lang)) for s in v['scenes']) / CPS[lang]
            md += ['### %s · archivo `%s-%s.mp3` · unos %d s' % (L[lang], v['id'], lang.upper(), round(est)), '', '```', t, '```', '']
    md += ['## Lo que dicen y lo que no', '',
           '- No prometen beneficios ni rentabilidad: hablan de trabajo, de gestión y de «números reales».',
           '- El aviso legal («no es una oferta pública; el beneficio varía y el capital puede perderse») sale escrito al final de cada vídeo.',
           '- No usan la palabra «franquicia». En Indonesia, la franquicia (*waralaba*) exige registro y unos años de actividad demostrada, y en EE. UU. algunos estados piden registrar los anuncios de franquicias. El vídeo 4 dice «llevar THE FACES a tu ciudad o a tu hotel». Si el abogado lo confirma, se puede añadir la palabra.',
           '- El vídeo 3 nombra el 49% de THE FACES Ubud. Si se vende, cambia esa frase en `guiones.py`.', '']
    open(os.path.join(D, 'ELEVENLABS-textos.md'), 'w', encoding='utf-8').write('\n'.join(md))


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
    textos()
    want_v = [a for a in sys.argv[1:] if a.upper().startswith('V')]
    want_l = [a.lower() for a in sys.argv[1:] if a.lower() in LANGS]
    for v in VIDEOS:
        if want_v and v['id'] not in [x.upper() for x in want_v]:
            continue
        for lang in (want_l or LANGS):
            make(v, lang)
