"""Beat original estilo G-funk (sintetizado, libre de derechos) para el Reel."""
import numpy as np, soundfile as sf
SR = 44100
BPM = 94
B = 60 / BPM  # segundos por negra
DUR = 20.0
N = int(SR * DUR)
t_all = np.arange(N) / SR
rng = np.random.default_rng(1)

def env(n, a=0.005, d=0.2, s=0.0, r=0.0, total=None):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a) * np.exp(-np.maximum(0, t - a) / d)
    return e

def add(buf, sig, start):
    i = int(start * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i]

def kick():
    n = int(.45 * SR); t = np.arange(n) / SR
    f = 45 + 95 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 7) * 1.0 + .25 * np.sin(ph * 2) * np.exp(-t * 30)

def snare():
    n = int(.35 * SR); t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    noise = np.convolve(noise, [1, -0.9], 'same')
    return .28 * lowpass(noise,.35) * np.exp(-t * 16) + .45 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 22)

def clap():
    n = int(.3 * SR); t = np.arange(n) / SR
    noise = np.convolve(rng.standard_normal(n), [1, -1], 'same')
    e = sum(np.exp(-np.maximum(0, t - k * .011) * 60) * (t >= k * .011) for k in range(3)) + .5 * np.exp(-t * 9)
    return .16 * lowpass(noise,.4) * e

def hat(open_=False):
    n = int((.18 if open_ else .05) * SR); t = np.arange(n) / SR
    noise = np.diff(rng.standard_normal(n + 1))
    return .07 * noise * np.exp(-t * (14 if open_ else 70))

from scipy.signal import lfilter
def lowpass(x, a): return lfilter([a],[1,-(1-a)],x)
def midi(m): return 440 * 2 ** ((m - 69) / 12)

def saw(f, n, phase=0):
    t = np.arange(n) / SR
    return 2 * ((f * t + phase) % 1) - 1

def lowpass_slow(x, a):
    y = np.zeros_like(x); acc = 0.
    for i in range(len(x)):
        acc += a * (x[i] - acc); y[i] = acc
    return y

def bass_note(m, dur):
    n = int(dur * SR); f = midi(m); t = np.arange(n) / SR
    s = .6 * np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 2 * f * t) + .12 * saw(f, n)
    e = np.minimum(1, t / .01) * np.exp(-t * 2.2)
    return s * e

def keys(chord, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * midi(m) * t) * (1 + .3 * np.sin(2 * np.pi * 5 * t)) + .3 * np.sin(4 * np.pi * midi(m) * t) for m in chord)
    return .12 * s * np.exp(-t * 1.6) * np.minimum(1, t / .01)

def whine(notes, start, buf):
    """Lead agudo con portamento (sello del G-funk)."""
    total = sum(d for _, d in notes)
    n = int(total * SR)
    f = np.zeros(n); i = 0; prev = midi(notes[0][0])
    for m, d in notes:
        k = int(d * SR); target = midi(m)
        glide = np.linspace(prev, target, min(k, int(.06 * SR)))
        seg = np.full(k, target); seg[:len(glide)] = glide
        f[i:i + k] = seg; i += k; prev = target
    vib = 1 + .006 * np.sin(2 * np.pi * 5.5 * np.arange(n) / SR)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    s = np.sin(ph) + .25 * np.sin(2 * ph)
    e = np.minimum(1, np.arange(n) / (.03 * SR)) * np.minimum(1, (n - np.arange(n)) / (.08 * SR))
    add(buf, .11 * s * e, start)

drums = np.zeros(N); music = np.zeros(N)
K, S, Hh = kick(), snare(), hat()
bar = 4 * B
start_drop = 2.2
nbars = int((DUR - start_drop) / bar) + 1
# progresión Gm7 - Cm7 (2 compases cada uno)
chords = [[55, 58, 62, 65], [55, 58, 62, 65], [60, 63, 67, 70], [60, 63, 67, 70]]
bassline = [  # (nota, tiempo en negras, duración)
    [(31, 0, .75), (31, 1.5, .5), (34, 2, .75), (36, 3, .5), (38, 3.5, .5)],
    [(31, 0, .75), (43, 1.5, .25), (41, 2, .5), (38, 2.75, .5), (34, 3.5, .5)],
    [(36, 0, .75), (36, 1.5, .5), (39, 2, .75), (41, 3, .5), (43, 3.5, .5)],
    [(36, 0, .75), (48, 1.5, .25), (46, 2, .5), (43, 2.75, .5), (38, 3.5, .5)],
]
for b in range(nbars):
    t0 = start_drop + b * bar
    for beat in [0, 2.5]:
        add(drums, K, t0 + beat * B)
    if b % 2 == 1: add(drums, K * .7, t0 + 3.75 * B)
    for beat in [1, 3]:
        add(drums, S, t0 + beat * B); add(drums, clap(), t0 + beat * B)
    for e8 in range(8):
        swing = .06 * B if e8 % 2 else 0
        add(drums, hat(e8 == 7) * (1 if e8 % 2 == 0 else .6), t0 + e8 * B / 2 + swing)
    for m, pos, d in bassline[b % 4]:
        add(music, bass_note(m, d * B), t0 + pos * B)
    add(music, keys(chords[b % 4], bar * .95), t0)
    if b % 4 == 0:
        whine([(74, B * 1.5), (77, B * .5), (79, B), (77, B * .5), (74, B * .5), (72, B * 2)], t0 + 2 * B, music)
    if b % 4 == 2:
        whine([(79, B), (82, B * .5), (79, B * .5), (77, B * 1.5), (74, B * 2.5)], t0 + 2 * B, music)

# intro "cargando": pad filtrado + riser
intro = np.zeros(N)
n_in = int(start_drop * SR); ti = np.arange(n_in) / SR
pad = sum(np.sin(2 * np.pi * midi(m) * ti) for m in [43, 50, 55, 58]) * .07
riser = rng.standard_normal(n_in) * (ti / start_drop) ** 2 * .12
intro[:n_in] = lowpass(pad + riser, .08) * np.minimum(1, ti / .3)
# impacto en la llegada del auto
n_imp = int(1.2 * SR); timp = np.arange(n_imp) / SR
impact = (np.sin(2 * np.pi * 50 * timp) * np.exp(-timp * 4) + rng.standard_normal(n_imp) * np.exp(-timp * 9) * .3) * .6
add(intro, impact, start_drop)
# "misión cumplida": acorde brillante
mc = 13.6
n_mc = int(2.2 * SR); tm = np.arange(n_mc) / SR
chime = sum(np.sin(2 * np.pi * midi(m) * tm) * np.exp(-tm * 1.8) for m in [67, 71, 74, 79, 83]) * .09
add(intro, chime, mc)

mix = .9 * drums + music + intro
# sidechain suave con el bombo
mix = np.tanh(mix * 1.3)
fade = np.minimum(1, (DUR - t_all) / 1.2)
mix *= fade
mix /= np.max(np.abs(mix)) + 1e-9
mix *= .89
stereo = np.stack([mix, np.roll(mix, 220) * .97 + mix * .03], axis=1)
sf.write("beat.wav", stereo, SR)
print("beat.wav", DUR)
