"""Synthesizes the soundtrack for story.html: pad, cut whooshes, reveal chimes, boss drums, impact.
usage: python3 audio.py out.wav"""
import sys, wave
import numpy as np

SR = 44100
DUR = [3.2, 3.2, 3.4, 2.8, 3.4, 3.6, 3.6, 3.4, 3.0, 3.8, 3.0, 4.4]
T0 = np.concatenate([[0], np.cumsum(DUR)[:-1]])
TOTAL = sum(DUR) + 0.5
N = int(TOTAL * SR)
out = np.zeros((N, 2))
rng = np.random.default_rng(7)

def hz(n): return 440 * 2 ** ((n - 69) / 12)
def env(n, a=.005, r=.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / r)
def put(sig, at, gain=1, pan=0):
    i = int(at * SR); j = min(N, i + len(sig))
    if i >= N: return
    out[i:j, 0] += sig[:j - i] * gain * (1 - pan) ** .5
    out[i:j, 1] += sig[:j - i] * gain * (1 + pan) ** .5
def tone(f, d, shape='sine', r=.4, a=.005):
    t = np.arange(int(d * SR)) / SR
    w = np.sin(2 * np.pi * f * t) if shape == 'sine' else \
        (2 * ((f * t) % 1) - 1) if shape == 'saw' else np.sign(np.sin(2 * np.pi * f * t))
    return w * env(len(t), a, r)
def lowpass(x, k):
    y = np.copy(x)
    for _ in range(k): y = np.convolve(y, [.25, .5, .25], 'same')
    return y

def pad(at, d, notes, gain=.05, bright=6):
    t = np.arange(int(d * SR)) / SR
    s = sum((2 * ((hz(n) * (1 + dt) * t) % 1) - 1) for n in notes for dt in (-.003, .003))
    s = lowpass(s, bright) / (len(notes) * 2)
    e = np.minimum(1, t / .6) * np.minimum(1, (d - t) / .6)
    put(s * e, at, gain)
def whoosh(at, d=.5, gain=.18):
    n = int(d * SR); x = rng.standard_normal(n)
    x = lowpass(x, 3) * np.sin(np.linspace(0, np.pi, n)) ** 2
    put(x, at - d * .7, gain)
def thump(at, gain=.6, f=55):
    t = np.arange(int(.5 * SR)) / SR
    put(np.sin(2 * np.pi * f * t * (1 + 2 * np.exp(-t * 30))) * np.exp(-t * 7), at, gain)
def chime(at, notes, gain=.12, gap=.07, r=.9):
    for i, n in enumerate(notes):
        put(tone(hz(n), 2, 'sine', r) + .3 * tone(hz(n + 12), 2, 'sine', r * .6), at + i * gap, gain, pan=(i % 2 - .5) * .6)
def noise_burst(at, d=.6, gain=.3, k=0):
    n = int(d * SR); x = rng.standard_normal(n) * env(n, .002, d / 4)
    put(lowpass(x, k) if k else x, at, gain)

# pads following the mood
pad(T0[0], T0[3] + DUR[3] - T0[0], [45, 52, 57, 60], .05)          # A minor, town
pad(T0[4], DUR[4] + DUR[5] + DUR[6], [41, 48, 53, 57], .055, 4)     # F, the forge years
pad(T0[7], DUR[7] + DUR[8] + DUR[9] + DUR[10], [40, 47, 52, 55], .06, 5)  # E minor, the king
pad(T0[11], DUR[11] + .4, [45, 52, 57, 61, 64], .06, 3)             # A major, dawn

for i, t in enumerate(T0):
    if i: whoosh(t); thump(t, .35)

# scene beats
chime(T0[1] + .2, [69, 72, 76, 79, 84], .07, .05)                   # a thousand summons: glitter
chime(T0[2] + .1, [64, 60, 57], .14, .18, 1.2)                      # grey: sad fall
for k in range(5): put(tone(hz(57 + k), .12, 'square', .05), T0[3] + .4 + k * .22, .04)  # laughter blips
for k in range(6): put(tone(hz(45), .3, 'saw', .1), T0[4] + .5 + k * .5, .05)          # hammering
for k in range(6): noise_burst(T0[4] + .5 + k * .5, .12, .12, 2)
noise_burst(T0[5] + DUR[5] * .5, 1.2, .25, 1); chime(T0[5] + DUR[5] * .5, [69, 73, 76, 81], .13)
for q, notes in enumerate([None, [71, 75, 78, 83], None, [74, 78, 81, 86, 90]]):
    at = T0[6] + DUR[6] * q / 4
    if notes: chime(at, notes, .12, .05); thump(at, .4)
    else: noise_burst(at, .3, .1, 2)
bpm = .6
for k in range(int((DUR[7] + DUR[8] + DUR[9]) / bpm)):                # boss drums
    at = T0[7] + k * bpm; thump(at, .55, 48)
    if k % 2: noise_burst(at + bpm / 2, .08, .06)
put(tone(hz(28), 2.5, 'saw', 1.5, .3), T0[7], .12)                    # king's arrival rumble
noise_burst(T0[8] + DUR[8] * .35, 1.0, .35)                         # purple sword shatters
chime(T0[8] + DUR[8] * .35 + .05, [86, 83, 79, 74], .06, .04, .4)
# gold: riser then big chord
t = np.arange(int(1.2 * SR)) / SR
put(lowpass(rng.standard_normal(len(t)), 2) * (t / 1.2) ** 2, T0[9] - 1.2, .2)
chime(T0[9] + .05, [69, 73, 76, 81, 85, 88, 93], .14, .06, 1.6); thump(T0[9], .8, 40)
# the swing
hit = T0[10] + DUR[10] * .45
whoosh(hit, .35, .3); thump(hit, 1.0, 38); noise_burst(hit, 1.6, .45, 1)
chime(hit + .1, [81, 88, 93], .1, .08, 1.5)
# ending sting
chime(T0[11] + DUR[11] * .7, [57, 64, 69, 73, 76], .12, .12, 2.2)

out = np.tanh(out * 1.6) * .8
fade = int(.8 * SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
pcm = (out * 32767).astype('<i2')
with wave.open(sys.argv[1] if len(sys.argv) > 1 else 'audio.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok', TOTAL)
