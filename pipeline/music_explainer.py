"""Original explainer music beds (pure synthesis, no samples: free for commercial use, no Content ID).
--style playful : bright marimba melody, plucked bass, shaker 8ths, soft claps on 2 and 4 (112 bpm, major key)
--style groove  : warm electric-piano chords, round bass, laid-back kick/snare with swing (90 bpm)
Sections change every 8 bars (intro / full / lighter break) so a 10-minute bed doesn't feel like one loop.
usage: python pipeline/music_explainer.py out.wav --seconds 615 --style playful [--seed 3]"""
import argparse, wave
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--seconds", type=float, default=600)
ap.add_argument("--style", choices=["playful", "groove"], default="playful"); ap.add_argument("--seed", type=int, default=3)
ap.add_argument("--bpm", type=float); a = ap.parse_args()
rng = np.random.default_rng(a.seed); SR = 44100
bpm = a.bpm or (112 if a.style == "playful" else 90); beat = 60 / bpm; bar = 4 * beat
N = int(SR * (a.seconds + 3)); L = np.zeros(N); R = np.zeros(N)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(sig, at, pan=0.0):
    i = int(at * SR)
    if i >= N or i < 0: return
    sig = sig[:N - i]; L[i:i + len(sig)] += sig * (1 - pan) * 0.7; R[i:i + len(sig)] += sig * (1 + pan) * 0.7
def tt(d): return np.arange(int(SR * d)) / SR
def marimba(f, amp):
    t = tt(0.6); e = np.exp(-t * 9) * np.minimum(1, t * 800)
    return amp * e * (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30))
def glock(f, amp):
    t = tt(1.2); return amp * np.exp(-t * 3.5) * (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2.76 * f * t))
def pluckbass(f, amp, d=0.35):
    t = tt(d); e = np.exp(-t * 7) * np.minimum(1, t * 300)
    return amp * e * np.tanh(1.6 * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)))
def rhodes(freqs, d, amp):
    t = tt(d); e = np.exp(-t * 1.4) * np.minimum(1, t * 120) * np.minimum(1, (d - t) * 8)
    y = sum(np.sin(2 * np.pi * f * t + 0.8 * np.sin(2 * np.pi * f * t) * np.exp(-t * 5)) for f in freqs)
    return amp * e * y / len(freqs)
def kick(amp):
    t = tt(0.3); f = 50 + 70 * np.exp(-t * 30); return amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
def snare(amp):
    t = tt(0.22); return amp * (rng.uniform(-1, 1, len(t)) * np.exp(-t * 22) * 0.8 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.4)
def clap(amp):
    t = tt(0.16); n = rng.uniform(-1, 1, len(t)); e = np.exp(-t * 35) + 0.5 * np.exp(-np.maximum(0, t - 0.012) * 35) * (t > 0.012)
    return amp * n * e * 0.6
def shaker(amp):
    t = tt(0.06); n = rng.uniform(-1, 1, len(t)); n = np.diff(n, prepend=0)   # bright hiss
    return amp * n * np.exp(-t * 60)
# chords (root midi, triad offsets): I - V - vi - IV in C  /  ii - V - I - IV in groove
PROG = [(60, (0, 4, 7)), (55, (0, 4, 7)), (57, (0, 3, 7)), (53, (0, 4, 7))] if a.style == "playful" else \
       [(62, (0, 3, 7, 10)), (55, (0, 4, 7, 10)), (60, (0, 4, 7, 11)), (53, (0, 4, 7, 11))]
SCALE = [0, 2, 4, 7, 9, 12, 14, 16]
nbars = int(a.seconds / bar) + 2
motif = [rng.choice(SCALE) for _ in range(8)]
for b in range(nbars):
    t0 = b * bar; sec = (b // 8) % 4                      # 0 intro-light, 1 full, 2 full+sparkle, 3 lighter break
    root, tri = PROG[b % 4]
    if b % 8 == 0: motif = [rng.choice(SCALE) for _ in range(8)] if sec != 2 else motif
    swing = 0.0 if a.style == "playful" else beat * 0.08
    for k in range(8):                                    # 8th-note grid
        at = t0 + k * beat / 2 + (swing if k % 2 else 0)
        if a.style == "playful":
            put(shaker(0.05 if sec != 3 else 0.03), at, 0.4)
            if sec in (1, 2) and k in (0, 3, 4, 6) or sec == 0 and k in (0, 4):
                put(marimba(hz(root + 12 + motif[k]), 0.16), at, -0.2)
            if k in (0, 3, 4, 6) and sec != 3: put(pluckbass(hz(root - 12 + (7 if k == 6 else 0)), 0.32), at)
            if k in (2, 6) and sec in (1, 2): put(clap(0.12), at, 0.1)
            if sec == 2 and k == 7 and b % 2: put(glock(hz(root + 24 + motif[(b + k) % 8]), 0.06), at, 0.5)
        else:
            if k in (0, 5) and sec != 3: put(kick(0.5), at)
            if k in (2, 6) and sec != 0: put(snare(0.22), at, 0.05)
            put(shaker(0.025), at, 0.35)
            if k in (0, 3, 6) and sec != 0: put(pluckbass(hz(root - 12 + (0 if k != 6 else 7)), 0.3, 0.5), at)
    if a.style == "playful":
        if sec == 3: put(rhodes([hz(root + o) for o in tri], bar, 0.10), t0)
    else:
        put(rhodes([hz(root + o) for o in tri], bar * 0.95, 0.20), t0)
        if sec == 2: put(glock(hz(root + 24 + motif[b % 8]), 0.05), t0 + beat * 2.5, 0.4)
y = np.stack([L, R], 1)[:int(SR * a.seconds)]
y /= np.abs(y).max() + 1e-9; y *= 0.89
fi, fo = int(SR * 1.5), int(SR * 3); y[:fi] *= np.linspace(0, 1, fi)[:, None]; y[-fo:] *= np.linspace(1, 0, fo)[:, None]
with wave.open(a.out, "wb") as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((y * 32767).astype(np.int16).tobytes())
print("wrote", a.out, a.seconds, "s", a.style)
