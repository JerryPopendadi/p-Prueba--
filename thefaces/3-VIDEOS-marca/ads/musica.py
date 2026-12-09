# -*- coding: utf-8 -*-
"""THE FACES · original background music for the partner ads (royalty-free: generated here, no samples).

  python3 musica.py OUT.wav TOTAL_SECONDS END_CARD_START [SEED]

Warm, calm, premium: soft pads, a piano arpeggio, a low heartbeat pulse that builds,
a swell into the end card and a final chord that rings out.
"""
import sys
import wave

import numpy as np

SR = 44100
BPM = 76
BEAT = 60 / BPM
BAR = 4 * BEAT
# Am9 – Fmaj7(9) – Cmaj7 – G6/B   (MIDI notes)
CHORDS = [
    [45, 52, 59, 60, 64, 71],
    [41, 48, 55, 57, 64, 67],
    [48, 55, 59, 62, 64, 71],
    [47, 55, 59, 62, 64, 67],
]
FINAL = [45, 52, 57, 60, 64, 69, 71]  # A minor add9, open


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lowpass(x, cutoff):
    X = np.fft.rfft(x, axis=0)
    f = np.fft.rfftfreq(x.shape[0], 1 / SR)
    g = 1 / np.sqrt(1 + (f / cutoff) ** 4)
    return np.fft.irfft(X * (g[:, None] if x.ndim == 2 else g), n=x.shape[0], axis=0)


def highpass(x, cutoff):
    return x - lowpass(x, cutoff)


def env_adsr(n, a, r, sustain_until):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-3))
    rel = np.clip(1 - (t - sustain_until) / r, 0, 1)
    return e * np.where(t > sustain_until, rel, 1) ** 2


def pad_note(m, dur, rng):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    for det, pan in ((-5, 0.25), (5, 0.75), (0, 0.5)):
        f0 = hz(m) * 2 ** (det / 1200)
        ph = rng.uniform(0, 2 * np.pi)
        s = np.zeros(n)
        for k in range(1, 9):
            if f0 * k > 9000:
                break
            s += np.sin(2 * np.pi * f0 * k * t + ph * k) * (1 / k) * np.exp(-0.35 * k)
        vib = 1 + 0.003 * np.sin(2 * np.pi * 0.2 * t + ph)
        s *= vib
        out[:, 0] += s * np.cos(pan * np.pi / 2)
        out[:, 1] += s * np.sin(pan * np.pi / 2)
    return out


def pluck(m, dur, vel, rng):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f0 = hz(m)
    s = np.zeros(n)
    for k in range(1, 8):
        fk = f0 * k * (1 + 0.0004 * k * k)
        if fk > 12000:
            break
        s += np.sin(2 * np.pi * fk * t) * (1 / k ** 1.4) * np.exp(-t * (1.1 + 0.9 * k))
    s *= np.minimum(1, t / 0.004) * vel
    pan = 0.5 + rng.uniform(-0.25, 0.25)
    return np.stack([s * np.cos(pan * np.pi / 2), s * np.sin(pan * np.pi / 2)], 1)


def kick(vel):
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    f = 46 + 50 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 7) * vel
    return np.stack([s, s], 1)


def add(buf, sig, start):
    i = int(start * SR)
    if i >= buf.shape[0]:
        return
    j = min(buf.shape[0], i + sig.shape[0])
    buf[i:j] += sig[: j - i]


def reverb(x, seconds=2.6, seed=3):
    rng = np.random.default_rng(seed)
    n = int(seconds * SR)
    t = np.arange(n) / SR
    ir = rng.standard_normal((n, 2)) * np.exp(-t / (seconds / 6.5))[:, None]
    ir[: int(0.012 * SR)] = 0
    ir = lowpass(ir, 5200)
    ir /= np.sqrt((ir ** 2).sum(0))
    L = x.shape[0] + n
    N = 1 << int(np.ceil(np.log2(L)))
    y = np.fft.irfft(np.fft.rfft(x, N, axis=0) * np.fft.rfft(ir, N, axis=0), N, axis=0)[: x.shape[0]]
    return y


def build(total, end_start, seed=7):
    rng = np.random.default_rng(seed)
    n = int((total + 0.2) * SR)
    pad, keys, low, drums, fx = (np.zeros((n, 2)) for _ in range(5))
    # chords until the end card, then the final chord
    t, i = 0.0, 0
    while t < end_start - 0.05:
        ch = CHORDS[i % 4]
        d = min(BAR, end_start - t)
        for m in ch:
            p = pad_note(m + 12 if m < 52 else m, d + 2.0, rng) * env_adsr(int((d + 2.0) * SR), 1.4, 1.8, d)[:, None]
            add(pad, p * 0.05, t)
        root = ch[0] - 12
        add(low, pad_note(root, d + 1.0, rng) * env_adsr(int((d + 1.0) * SR), 0.6, 1.0, d)[:, None] * 0.09, t)
        # piano arpeggio (8ths) from the second bar
        if t >= BAR * 0.5:
            tones = sorted(set([x + 12 for x in ch[2:]] + [ch[3] + 24]))
            pattern = [0, 2, 1, 3, 2, 1, 3, 2]
            for k in range(8):
                tk = t + k * BEAT / 2 + rng.uniform(-0.008, 0.008)
                if tk >= end_start - 0.1:
                    break
                vel = (0.9 if k % 4 == 0 else 0.55) * rng.uniform(0.85, 1.0)
                add(keys, pluck(tones[pattern[k] % len(tones)], 2.2, vel, rng) * 0.07, tk)
        # heartbeat pulse from bar 3, stronger towards the end
        if t >= BAR * 2 - 0.01:
            prog = min(1, t / max(end_start, 1))
            for b in (0, 2):
                tb = t + b * BEAT
                if tb < end_start - 0.2:
                    add(drums, kick(0.28 + 0.22 * prog), tb)
        t += BAR
        i += 1
    # swell into the end card
    sw = min(2.4, end_start)
    ns = int(sw * SR)
    noise = rng.standard_normal((ns, 2))
    noise = highpass(lowpass(noise, 3500), 300) * (np.linspace(0, 1, ns) ** 3)[:, None] * 0.05
    add(fx, noise, end_start - sw)
    # final chord + soft boom on the end card
    rest = total - end_start + 0.2
    for m in FINAL:
        p = pad_note(m, rest, rng) * env_adsr(int(rest * SR), 0.05, rest * 0.7, rest * 0.3)[:, None]
        add(pad, p * 0.055, end_start)
        add(keys, pluck(m + 12, min(rest, 3.5), 0.8, rng) * 0.06, end_start + 0.02 * FINAL.index(m))
    add(drums, kick(0.55), end_start)
    wet = reverb(pad * 0.7 + keys + fx)
    mix = pad + keys * 0.9 + low + drums + fx + wet * 0.55
    mix = lowpass(highpass(mix, 32), 14000)
    # fade in/out
    fi = int(0.6 * SR)
    mix[:fi] *= np.linspace(0, 1, fi)[:, None]
    fo = int(min(1.2, rest) * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.5
    mix = np.tanh(mix / (np.abs(mix).max() + 1e-9) * 1.2) * 0.85
    return mix[: int(total * SR)]


def write(path, x):
    y = (np.clip(x, -1, 1) * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(y.tobytes())


if __name__ == '__main__':
    out, total, end_start = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 7
    write(out, build(total, end_start, seed))
