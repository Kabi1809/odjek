# -*- coding: utf-8 -*-
"""Generise PS2 slojeve (zrno, vinjeta, scanlines, okvir teksta).
Zvukove pravi alati/generisi_zvuk.py. Pokretanje iz foldera odjek:
    python alati/generisi_efekte.py
Treba numpy i Pillow. Igra radi i bez ovoga jer su fajlovi vec generisani."""
import os, wave, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUD = os.path.join(KOREN, "game", "audio")
GUI = os.path.join(KOREN, "game", "gui", "odjek")
os.makedirs(AUD, exist_ok=True); os.makedirs(GUI, exist_ok=True)
SR = 22050
rng = np.random.default_rng(1991)

def snimi(ime, sig, stereo=None):
    if stereo is None:
        sig = np.clip(sig, -1, 1)
        data = (sig * 32767).astype(np.int16)
        ch = 1
    else:
        l, r = np.clip(stereo[0], -1, 1), np.clip(stereo[1], -1, 1)
        data = np.empty(len(l) * 2, dtype=np.int16)
        data[0::2] = (l * 32767).astype(np.int16); data[1::2] = (r * 32767).astype(np.int16)
        ch = 2
    with wave.open(os.path.join(AUD, ime), "wb") as w:
        w.setnchannels(ch); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())

def t(sec):
    return np.arange(int(sec * SR)) / SR

def lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc; y[i] = acc
    return y

def lp_fast(x, cutoff, passes=2):
    # brzi niskopropusni filter (pokretni prosek), dovoljno dobar za ambijent
    n = max(1, int(SR / cutoff / 2))
    k = np.ones(n) / n
    for _ in range(passes):
        x = np.convolve(x, k, mode="same")
    return x

def hp_fast(x, cutoff):
    return x - lp_fast(x, cutoff)

def norm(x, peak=0.8):
    m = np.max(np.abs(x)) or 1
    return x / m * peak

def petlja(x, fade=0.5):
    # bešavna petlja: kraj se pretapa u početak
    n = int(fade * SR)
    out = x[:-n].copy()
    ramp = np.linspace(0, 1, n)
    out[:n] = x[:n] * ramp + x[-n:] * (1 - ramp)
    return out

# ---------------- PS2 slojevi ----------------
W, H = 1920, 1080
for i in range(4):
    a = rng.integers(0, 255, (H//2, W//2), dtype=np.uint8)
    alpha = np.full((H//2, W//2), 22, dtype=np.uint8)
    im = Image.merge("RGBA", [Image.fromarray(a)]*3 + [Image.fromarray(alpha)])
    im.save(os.path.join(GUI, "zrno%d.png" % (i+1)))
yy, xx = np.mgrid[0:H, 0:W]
d = np.sqrt(((xx - W/2)/(W/2))**2 + ((yy - H/2)/(H/2))**2) / np.sqrt(2)
alpha = (np.clip((d - 0.35) / 0.65, 0, 1) ** 1.6 * 210).astype(np.uint8)
z = np.zeros((H, W), dtype=np.uint8)
Image.merge("RGBA", [Image.fromarray(z)]*3 + [Image.fromarray(alpha)]).save(os.path.join(GUI, "vinjeta.png"))
lin = np.zeros((H, W), dtype=np.uint8); lin[::3, :] = 28
Image.merge("RGBA", [Image.fromarray(z)]*3 + [Image.fromarray(lin)]).save(os.path.join(GUI, "linije.png"))

def okvir(w, h, ime, alpha=190):
    im = Image.new("RGBA", (w, h), (0, 0, 0, alpha))
    dr = ImageDraw.Draw(im)
    dr.rectangle([4, 4, w-5, h-5], outline=(190, 190, 185, 230), width=2)
    im.save(os.path.join(GUI, ime))
okvir(96, 96, "okvir.png")
okvir(96, 96, "okvir_ime.png", alpha=210)
okvir(96, 96, "okvir_hover.png", alpha=120)
print("Gotovo:", sorted(os.listdir(AUD)))
