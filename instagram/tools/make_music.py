"""Compose original, royalty-free instrumental loops for INALE reels.

Every track is synthesised from scratch (no samples), so there are no
licensing or copyright-muting issues on Instagram.

Usage: python3 make_music.py <out_dir>
Writes one .m4a per track (about 30 s each) into out_dir.
"""
import os
import subprocess
import sys
import wave

import numpy as np

SR = 44100
rng = np.random.default_rng(7)

NOTE = {n: i for i, n in enumerate(
    ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def hz(name):
    """'A4' -> 440.0"""
    pitch, octave = name[:-1], int(name[-1])
    return 440.0 * 2 ** ((NOTE[pitch] + 12 * (octave + 1) - 69) / 12)


def env(n, attack=0.005, decay=1.0):
    t = np.arange(n) / SR
    a = np.clip(t / attack, 0, 1)
    return a * np.exp(-t / decay)


def marimba(f, dur, vel=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    tone = (np.sin(2 * np.pi * f * t) * env(n, 0.002, 0.45)
            + 0.35 * np.sin(2 * np.pi * f * 4 * t) * env(n, 0.001, 0.08)
            + 0.15 * np.sin(2 * np.pi * f * 10 * t) * env(n, 0.001, 0.02))
    return vel * tone


def pluck(f, dur, vel=1.0):  # kalimba-like
    n = int(dur * SR)
    t = np.arange(n) / SR
    tone = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 5.4 * t) * env(n, 0.001, 0.05))
    return vel * tone * env(n, 0.002, 0.9)


def keys(f, dur, vel=1.0):  # soft electric-piano
    n = int(dur * SR)
    t = np.arange(n) / SR
    mod = np.sin(2 * np.pi * f * 2 * t) * 1.2 * env(n, 0.001, 0.5)
    tone = np.sin(2 * np.pi * f * t + mod)
    return vel * tone * env(n, 0.01, 1.6)


def pad(f, dur, vel=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    tone = sum(np.sin(2 * np.pi * f * d * t + rng.uniform(0, 6)) for d in (0.997, 1.0, 1.003, 2.0 * 0.999))
    a = np.clip(t / 0.8, 0, 1) * np.clip((dur - t) / 0.8, 0, 1)
    return vel * 0.25 * tone * a


def bass(f, dur, vel=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2 * t)
    return vel * tone * env(n, 0.005, 0.5)


def kick(vel=1.0):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 50 + 90 * np.exp(-t / 0.04)
    return vel * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.12)


def shaker(vel=1.0):
    n = int(0.09 * SR)
    noise = rng.standard_normal(n)
    noise = np.diff(np.concatenate([[0], noise]))  # crude high-pass
    return vel * 0.25 * noise * env(n, 0.01, 0.025)


def clap(vel=1.0):
    n = int(0.2 * SR)
    noise = rng.standard_normal(n)
    noise = np.diff(np.concatenate([[0], noise]))
    return vel * 0.4 * noise * env(n, 0.002, 0.05)


def add(buf, sig, at):
    i = int(at * SR)
    j = min(len(buf), i + len(sig))
    if i < len(buf):
        buf[i:j] += sig[: j - i]


def chord_notes(root, kind):
    base = NOTE[root[:-1]] + 12 * (int(root[-1]) + 1)
    steps = {"maj": (0, 4, 7), "min": (0, 3, 7), "sus": (0, 5, 7), "maj7": (0, 4, 7, 11), "min7": (0, 3, 7, 10)}[kind]
    return [440.0 * 2 ** ((base + s - 69) / 12) for s in steps]


def song(bpm, progression, lead, inst, groove, seconds=30, swing=0.0):
    beat = 60 / bpm
    bar = 4 * beat
    total = int(seconds * SR)
    mix = {k: np.zeros(total) for k in ("pad", "bass", "lead", "drums")}
    t = 0.0
    bar_i = 0
    while t < seconds:
        root, kind = progression[bar_i % len(progression)]
        notes = chord_notes(root, kind)
        for f in notes:
            add(mix["pad"], pad(f, bar + 0.6, 0.5), t)
        add(mix["bass"], bass(notes[0] / 2, beat * 1.5, 0.7), t)
        add(mix["bass"], bass(notes[0] / 2, beat, 0.5), t + 2.5 * beat)
        # lead arpeggio from the bar's pattern
        pattern = lead[bar_i % len(lead)]
        for k, step in enumerate(pattern):
            if step is None:
                continue
            at = t + k * beat / 2 + (swing * beat / 2 if k % 2 else 0)
            f = notes[step % len(notes)] * (2 ** (step // len(notes))) * 2
            add(mix["lead"], inst(f, beat * 1.5, 0.55 + 0.1 * (k % 2 == 0)), at)
        if groove:
            for k in range(8):
                at = t + k * beat / 2 + (swing * beat / 2 if k % 2 else 0)
                add(mix["drums"], shaker(0.6 if k % 2 else 0.9), at)
            for k in (0, 2.5) if groove == "afro" else (0, 2):
                add(mix["drums"], kick(0.9), t + k * beat)
            for k in (1, 3):
                add(mix["drums"], clap(0.5), t + k * beat)
        t += bar
        bar_i += 1
    out = 0.6 * mix["pad"] + 0.7 * mix["bass"] + 0.8 * mix["lead"] + 0.7 * mix["drums"]
    # fades + normalise
    fade = int(1.5 * SR)
    out[:fade] *= np.linspace(0, 1, fade)
    out[-fade:] *= np.linspace(1, 0, fade)
    out = np.tanh(1.2 * out / (np.max(np.abs(out)) + 1e-9))
    return (out / np.max(np.abs(out)) * 0.85).astype(np.float32)


TRACKS = {
    "sunrise-marimba": dict(bpm=104, inst=marimba, groove="afro", swing=0.15,
                            progression=[("C4", "maj"), ("A3", "min"), ("F3", "maj"), ("G3", "maj")],
                            lead=[[0, 1, 2, 3, 2, 1, None, 2], [0, None, 2, 1, 3, 2, 1, None]]),
    "dream-keys": dict(bpm=78, inst=keys, groove=None,
                       progression=[("F3", "maj7"), ("A3", "min7"), ("D3", "min7"), ("C3", "maj")],
                       lead=[[0, None, 2, None, 3, None, 2, None], [1, None, 3, None, 4, None, None, None]]),
    "village-kalimba": dict(bpm=96, inst=pluck, groove="afro", swing=0.1,
                            progression=[("D4", "min"), ("A#3", "maj"), ("F3", "maj"), ("C4", "maj")],
                            lead=[[0, 2, 1, 3, 2, 4, 3, 1], [2, 1, 0, None, 2, 3, 4, None]]),
    "bright-steps": dict(bpm=118, inst=marimba, groove="pop",
                         progression=[("G3", "maj"), ("D3", "maj"), ("E3", "min"), ("C3", "maj")],
                         lead=[[0, 1, 2, 1, 3, 2, 1, 0], [2, None, 3, 2, 4, None, 3, None]]),
    "quiet-courage": dict(bpm=70, inst=keys, groove=None,
                          progression=[("A3", "min"), ("F3", "maj"), ("C3", "maj"), ("G3", "sus")],
                          lead=[[0, None, None, 2, None, None, 1, None], [2, None, None, 3, None, None, None, None]]),
    "seed-question": dict(bpm=100, inst=pluck, groove="pop", swing=0.08,
                          progression=[("E3", "min"), ("C3", "maj"), ("G3", "maj"), ("D3", "maj")],
                          lead=[[0, 2, 4, 2, 1, 3, 2, None], [4, 3, 2, 1, 0, None, 2, None]]),
}


def main(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for name, spec in TRACKS.items():
        audio = song(seconds=32, **spec)
        wav_path = os.path.join(out_dir, name + ".wav")
        with wave.open(wav_path, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((audio * 32767).astype(np.int16).tobytes())
        m4a = os.path.join(out_dir, name + ".m4a")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav_path,
                        "-ac", "2", "-c:a", "aac", "-b:a", "160k", m4a], check=True)
        os.remove(wav_path)
        print(m4a)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "music")
