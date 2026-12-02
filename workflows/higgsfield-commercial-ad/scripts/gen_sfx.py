#!/usr/bin/env python3
"""Synthesize clean broadcast-grade 48kHz stereo commercial SFX WAVs (zero external license risk)."""
import math
import random
import struct
import sys
import wave
from pathlib import Path

SR = 48000
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('./audio/sfx')
OUT.mkdir(parents=True, exist_ok=True)


def write_wav(name: str, left: list[float], right: list[float] | None = None):
    if right is None:
        right = left
    n = min(len(left), len(right))
    peak = max((max(abs(left[i]), abs(right[i])) for i in range(n)), default=1.0)
    scale = 0.85 / peak if peak > 0 else 1.0
    p = OUT / name
    with wave.open(str(p), 'wb') as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        frames = bytearray()
        for i in range(n):
            l = max(-1.0, min(1.0, left[i] * scale))
            r = max(-1.0, min(1.0, right[i] * scale))
            frames += struct.pack('<hh', int(l * 32767), int(r * 32767))
        wf.writeframes(bytes(frames))
    print(f'Wrote {p.name}: {n/SR:.3f}s')


def one_pole_lp(samples: list[float], cutoff_hz_fn) -> list[float]:
    out = [0.0] * len(samples)
    y = 0.0
    for i, x in enumerate(samples):
        fc = max(40.0, min(SR * 0.45, cutoff_hz_fn(i / SR)))
        a = 1.0 - math.exp(-2.0 * math.pi * fc / SR)
        y += a * (x - y)
        out[i] = y
    return out


def gen_whoosh(dur=0.42, peak_t=0.22, name='whoosh_fast.wav'):
    rng = random.Random(42)
    n = int(SR * dur)
    raw_l = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    raw_r = [rng.uniform(-1.0, 1.0) for _ in range(n)]

    def fc(t):
        u = max(0.0, 1.0 - abs(t - peak_t) / max(peak_t, dur - peak_t))
        return 220.0 + 3800.0 * (u ** 2.2)

    fl = one_pole_lp(raw_l, fc)
    fr = one_pole_lp(raw_r, fc)
    left, right = [], []
    for i in range(n):
        t = i / SR
        env = math.sin(math.pi * (t / dur)) ** 1.6
        f_tone = 140.0 + 320.0 * (t / dur)
        tone = 0.12 * math.sin(2.0 * math.pi * f_tone * t) * env
        pan = t / dur
        left.append((fl[i] * 0.85 + tone) * env * (1.1 - 0.35 * pan))
        right.append((fr[i] * 0.85 + tone) * env * (0.75 + 0.35 * pan))
    write_wav(name, left, right)


def gen_ui_click(name='ui_click.wav'):
    dur = 0.14
    n = int(SR * dur)
    out = []
    for i in range(n):
        t = i / SR
        env1 = math.exp(-t * 95.0)
        env2 = math.exp(-t * 42.0)
        s = (
            0.55 * math.sin(2 * math.pi * (1650.0 - 700.0 * min(1.0, t * 25.0)) * t) * env1
            + 0.45 * math.sin(2 * math.pi * 880.0 * t) * env2
            + 0.20 * math.sin(2 * math.pi * 2640.0 * t) * math.exp(-t * 140.0)
        )
        out.append(s)
    write_wav(name, out)


def gen_scan_sweep(name='scan_sweep.wav'):
    dur = 0.95
    n = int(SR * dur)
    left, right = [], []
    phase = 0.0
    phase2 = 0.0
    for i in range(n):
        t = i / SR
        u = t / dur
        freq = 320.0 * (2.6 ** u)
        phase += 2 * math.pi * freq / SR
        phase2 += 2 * math.pi * (freq * 1.5) / SR
        env = math.sin(math.pi * u) ** 0.7 * (0.55 + 0.45 * u)
        s = (0.65 * math.sin(phase) + 0.35 * math.sin(phase2)) * env
        left.append(s * (1.0 - 0.25 * u))
        right.append(s * (0.75 + 0.25 * u))
    write_wav(name, left, right)


def gen_magic_pop(name='magic_pop.wav'):
    dur = 0.72
    n = int(SR * dur)
    notes = [(523.25, 0.0), (659.25, 0.045), (783.99, 0.09), (1046.5, 0.14), (1318.5, 0.19)]
    left, right = [0.0] * n, [0.0] * n
    for i in range(n):
        t = i / SR
        if t < 0.09:
            f_pop = 240.0 + 920.0 * (t / 0.09)
            pop = 0.65 * math.sin(2 * math.pi * f_pop * t) * math.exp(-t * 36.0)
            left[i] += pop
            right[i] += pop
        for idx, (freq, t0) in enumerate(notes):
            if t >= t0:
                dt = t - t0
                env = (1.0 - math.exp(-dt * 260.0)) * math.exp(-dt * 6.5)
                val = 0.26 * (math.sin(2 * math.pi * freq * dt) + 0.3 * math.sin(4 * math.pi * freq * dt)) * env
                pan = idx / (len(notes) - 1)
                left[i] += val * (1.0 - 0.35 * pan)
                right[i] += val * (0.65 + 0.35 * pan)
    write_wav(name, left, right)


def gen_sub_impact(name='sub_impact.wav'):
    dur = 0.55
    n = int(SR * dur)
    rng = random.Random(7)
    noise = one_pole_lp([rng.uniform(-1.0, 1.0) for _ in range(n)], lambda t: 1800.0 * math.exp(-t * 14.0) + 120.0)
    out = []
    phase = 0.0
    for i in range(n):
        t = i / SR
        f = 135.0 * math.exp(-t * 9.5) + 46.0
        phase += 2 * math.pi * f / SR
        sub = math.sin(phase) * (1.0 - math.exp(-t * 320.0)) * math.exp(-t * 6.8)
        punch = noise[i] * math.exp(-t * 28.0) * 0.45
        out.append(sub * 0.85 + punch)
    write_wav(name, out)


def gen_publish_chime(name='publish_chime.wav'):
    dur = 1.15
    n = int(SR * dur)
    chord = [(587.33, 0.0), (739.99, 0.06), (880.0, 0.12), (1174.66, 0.18)]
    left, right = [0.0] * n, [0.0] * n
    for i in range(n):
        t = i / SR
        for idx, (freq, t0) in enumerate(chord):
            if t >= t0:
                dt = t - t0
                env = (1.0 - math.exp(-dt * 240.0)) * math.exp(-dt * 4.2)
                tone = (0.7 * math.sin(2 * math.pi * freq * dt) + 0.22 * math.sin(4 * math.pi * freq * dt) + 0.08 * math.sin(6 * math.pi * freq * dt)) * env
                pan = idx / (len(chord) - 1)
                left[i] += tone * 0.35 * (1.0 - 0.3 * pan)
                right[i] += tone * 0.35 * (0.7 + 0.3 * pan)
    write_wav(name, left, right)


def gen_sparkle_rise(name='sparkle_rise.wav'):
    dur = 0.85
    n = int(SR * dur)
    freqs = [784.0, 987.77, 1174.66, 1567.98, 1975.53, 2349.32]
    left, right = [0.0] * n, [0.0] * n
    for i in range(n):
        t = i / SR
        for idx, f in enumerate(freqs):
            t0 = idx * 0.075
            if t >= t0:
                dt = t - t0
                env = (1.0 - math.exp(-dt * 300.0)) * math.exp(-dt * 8.5)
                val = 0.22 * math.sin(2 * math.pi * f * dt) * env
                pan = idx / (len(freqs) - 1)
                left[i] += val * (1.0 - 0.4 * pan)
                right[i] += val * (0.6 + 0.4 * pan)
    write_wav(name, left, right)


if __name__ == '__main__':
    gen_whoosh(0.42, 0.22, 'whoosh_fast.wav')
    gen_ui_click('ui_click.wav')
    gen_scan_sweep('scan_sweep.wav')
    gen_magic_pop('magic_pop.wav')
    gen_sub_impact('sub_impact.wav')
    gen_publish_chime('publish_chime.wav')
    gen_sparkle_rise('sparkle_rise.wav')
