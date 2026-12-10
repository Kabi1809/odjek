# -*- coding: utf-8 -*-
"""Pravi audio/pisaca.ogg: kratku besavnu petlju pisaće mašine za odjavu
(Zapisnik se ispisuje slovo po slovo). Sintetizovano u kodu, bez snimaka.
Pokretanje iz foldera odjek:  python alati/generisi_pisacu.py
Treba numpy i ffmpeg (u PATH-u)."""
import os, subprocess, tempfile, wave
import numpy as np

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CILJ = os.path.join(KOREN, "game", "audio", "pisaca.ogg")
SR = 44100
rng = np.random.default_rng(1991)

def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))

def udar(jacina):
    """Jedan otkucaj: tvrd klik slova + kratka metalna rezonanca."""
    n = int(0.06 * SR); t = np.arange(n) / SR
    klik = rng.standard_normal(n) * np.exp(-t * 900)
    telo = np.sin(2 * np.pi * rng.uniform(1900, 2400) * t) * np.exp(-t * 160) * 0.35
    tup = np.sin(2 * np.pi * rng.uniform(140, 190) * t) * np.exp(-t * 60) * 0.5
    return (bp(klik, 1200, 9000) + telo + tup) * jacina

dur = 4.0
N = int(dur * SR)
sig = np.zeros(N)
pos = 0.05
while pos < dur - 0.08:
    u = udar(rng.uniform(0.6, 1.0))
    i = int(pos * SR); k = min(len(u), N - i); sig[i:i + k] += u[:k]
    pos += rng.uniform(0.075, 0.14) + (0.25 if rng.random() < 0.06 else 0)
# blag šum sobe da petlja ne zvuči sterilno
sig += bp(rng.standard_normal(N), 80, 1200) * 0.004
sig = sig / np.max(np.abs(sig)) * 0.6
data = np.empty(N * 2, dtype=np.int16)
data[0::2] = data[1::2] = (np.clip(sig, -1, 1) * 32767).astype(np.int16)
fd, tmp = tempfile.mkstemp(suffix=".wav"); os.close(fd)
with wave.open(tmp, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-c:a", "libvorbis", "-q:a", "3", CILJ], check=True)
os.remove(tmp)
print("pisaca.ogg", os.path.getsize(CILJ) // 1024, "KB")
