# -*- coding: utf-8 -*-
"""Generise sve zvukove (ritam, ambijent, krajeve) i PS2 slojeve (zrno, vinjeta,
scanlines, okvir teksta). Pokretanje iz foldera odjek:
    python alati/generisi_zvuk_i_efekte.py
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

# ---------------- RITAM: dugo, kratko, kratko, dugo ----------------
def ton(dur, f=55.0, sum_=0.12):
    tt = t(dur)
    s = np.sin(2*np.pi*f*tt) + 0.45*np.sin(2*np.pi*2*f*tt) + 0.2*np.sin(2*np.pi*3*f*tt + 0.3)
    s += sum_ * lp_fast(rng.standard_normal(len(tt)), 400)
    env = np.ones_like(tt)
    a, r = int(0.05*SR), int(0.15*SR)
    env[:a] = np.linspace(0, 1, a); env[-r:] = np.linspace(1, 0, r)
    return s * env

def tisina(dur):
    return np.zeros(int(dur * SR))

DUGO, KRATKO, PAUZA = 0.9, 0.3, 0.3
def takt(prekid_na=None):
    delovi = [ton(DUGO), tisina(PAUZA), ton(KRATKO), tisina(PAUZA), ton(KRATKO), tisina(PAUZA), ton(DUGO)]
    x = np.concatenate(delovi)
    if prekid_na is not None:
        n = int(prekid_na * len(x)); x = x.copy(); x[n:] = 0
        x[max(0, n-200):n] *= np.linspace(1, 0, min(200, n))
    return x

jedan = takt()
ritam = norm(np.concatenate([jedan, tisina(2.0)]), 0.7)
snimi("ritam.wav", ritam)
snimi("ritam_meni.wav", norm(np.concatenate([jedan, tisina(3.0)]), 0.25))
snimi("ritam_jednom.wav", norm(np.concatenate([tisina(0.2), jedan, tisina(0.8)]), 0.9))
# pokvaren ritam (razum < 4): ponekad se prekine na pola, pa nastavi kasnije
kv = []
for i in range(4):
    if i in (1, 3):
        kv += [takt(prekid_na=0.45 + 0.1*i), tisina(2.9)]
    else:
        kv += [takt(), tisina(2.0)]
snimi("ritam_kvar.wav", norm(np.concatenate(kv), 0.7))

# krajevi
odj = np.concatenate([takt(), tisina(0.6), takt(), tisina(1.5)])
snimi("kraj_odjek.wav", norm(odj, 0.98))
kvo = lp_fast(np.concatenate([takt(), tisina(0.6), takt(), tisina(1.5)]), 150, 3)
kvo *= np.linspace(1, 0, len(kvo)) ** 1.5
snimi("kraj_kvorum.wav", norm(kvo, 0.35))
dah = lp_fast(rng.standard_normal(int(2.5*SR)), 600) * np.sin(np.linspace(0, np.pi, int(2.5*SR))) ** 2
eho = np.concatenate([takt(prekid_na=0.55), tisina(2.5), norm(dah, 0.08), tisina(1.0)])
snimi("kraj_eho.wav", norm(eho, 0.7))
ist = np.concatenate([takt(), tisina(0.6), takt(), tisina(1.5)])
dl = int(0.023 * SR)
L = ist + 0.5*np.concatenate([np.zeros(dl), ist[:-dl]])
R = np.concatenate([np.zeros(dl), ist[:-dl]]) + 0.5*ist
br = 0.25 * hp_fast(ist * np.sin(2*np.pi*880*np.arange(len(ist))/SR), 300)
snimi("kraj_istina.wav", None, stereo=(norm(L+br, 0.95), norm(R+br, 0.95)))
tis_r = lp_fast(np.concatenate([takt(), tisina(1.0), takt(), tisina(1.5)]), 120, 3)
saobracaj = lp_fast(rng.standard_normal(len(tis_r)), 200, 2)
snimi("kraj_tisina.wav", norm(norm(tis_r, 0.25) + norm(saobracaj, 0.12), 0.3))

# ---------------- AMBIJENT (bešavne petlje) ----------------
D = 12.0
N = int(D * SR)
def sum_(c=800, p=2):
    return norm(lp_fast(rng.standard_normal(N), c, p), 1.0)

def udarci(broj, f=80, dur=0.12, vol=0.6, sirina=None):
    x = np.zeros(N)
    for _ in range(broj):
        p = rng.integers(0, N - int(dur*SR) - 1)
        tt = t(dur)
        if sirina:
            s = lp_fast(rng.standard_normal(len(tt)), sirina, 1)
        else:
            s = np.sin(2*np.pi*f*tt)
        x[p:p+len(tt)] += s * np.exp(-tt * 30) * vol * rng.uniform(0.5, 1)
    return x

def zujanje(f=100, vol=0.2):
    tt = t(D)
    return vol * (np.sin(2*np.pi*f*tt) + 0.5*np.sin(2*np.pi*2*f*tt) + 0.25*np.sin(2*np.pi*3*f*tt))

def mrmljanje():
    s = hp_fast(sum_(1500, 2), 250)
    mod = lp_fast(rng.standard_normal(N), 3, 2); mod = 0.5 + 0.5*norm(mod, 1)
    return s * mod

amb = {}
amb["hol"] = 0.5*mrmljanje() + udarci(14, 70, 0.15, 0.8) + 0.3*udarci(4, 0, 0.05, 0.4, sirina=4000)
amb["amfiteatar"] = 0.25*mrmljanje() + 0.35*hp_fast(udarci(30, 0, 0.25, 0.5, sirina=6000), 2000) + udarci(2, 0, 0.3, 0.5, sirina=700)
amb["hodnik"] = 0.2*sum_(300) + 0.08*zujanje(100) * (np.sin(2*np.pi*0.7*t(D)) > 0)
amb["sluzba"] = 0.5*hp_fast(sum_(2500), 500) * (0.6 + 0.4*np.sin(2*np.pi*0.3*t(D))) + udarci(26, 0, 0.04, 0.9, sirina=5000)
amb["arhiva"] = zujanje(100, 0.35) + 0.08*sum_(500)
amb["arhiva_vece"] = zujanje(100, 0.3) + 0.08*sum_(500) + udarci(6, 60, 0.18, 0.6)
sat = np.zeros(N)
for i in range(int(D)):
    p = int(i * SR); tt = t(0.03)
    sat[p:p+len(tt)] += np.sin(2*np.pi*(1800 if i % 2 else 1400)*tt) * np.exp(-tt*120)
amb["kancelarija"] = 0.6*sat + 0.3*sum_(120)
amb["racunari"] = 0.6*sum_(900) + 0.4*udarci(40, 0, 0.03, 0.6, sirina=5000)
amb["terminal"] = 0.4*sum_(900) + 0.15*zujanje(60, 1.0)
amb["alarm"] = 0.6*sum_(900) + 0.25*np.sin(2*np.pi*660*t(D)) * np.clip(1 - t(D)/2.5, 0, 1)
amb["radio"] = 0.6*hp_fast(sum_(5000, 1), 800) + udarci(40, 0, 0.02, 1.0, sirina=8000)
kap = np.zeros(N)
for _ in range(9):
    p = rng.integers(0, N - 4000); tt = t(0.15); f = rng.uniform(900, 1500)
    kap[p:p+len(tt)] += np.sin(2*np.pi*f*tt*(1+tt*3)) * np.exp(-tt*40)
amb["podrum"] = 0.35*kap + 0.3*sum_(90) + 0.15*udarci(3, 0, 0.08, 0.6, sirina=3000)
amb["tunel"] = 0.3*kap + 0.5*sum_(70, 3)
amb["cuvari"] = 0.3*hp_fast(sum_(3000), 1500) * (0.5 + 0.5*np.sin(2*np.pi*0.25*t(D))) + 0.2*sum_(80)
amb["suma"] = sum_(250, 3) * (0.4 + 0.6*(0.5 + 0.5*np.sin(2*np.pi*0.08*t(D)))) + 0.15*hp_fast(sum_(4000, 1), 2000)
amb["vatra"] = 0.5*sum_(200, 3) + udarci(60, 0, 0.02, 0.8, sirina=6000)
amb["ulica"] = 0.6*sum_(180, 3) * (0.5 + 0.5*np.sin(2*np.pi*0.1*t(D))) + 0.25*hp_fast(sum_(5000, 1), 3000)
for ime, sig in amb.items():
    snimi("amb_%s.wav" % ime, norm(petlja(sig - np.mean(sig)), 0.5))

# klik u meniju
tt = t(0.05)
snimi("klik.wav", norm(np.sin(2*np.pi*1200*tt) * np.exp(-tt*150), 0.25))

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
