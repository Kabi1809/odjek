# -*- coding: utf-8 -*-
"""Generise sve zvukove igre (ritam, ambijente, krajeve, klik) kao OGG.
Sve je sintetizovano u kodu, bez tudjih snimaka.
Pokretanje iz foldera odjek:
    python alati/generisi_zvuk.py
Treba numpy i ffmpeg (u PATH-u). Igra radi i bez ovoga jer su fajlovi vec generisani.

Ambijenti se prave "kruzno" (filtriranje i odjek preko FFT-a koji se obavija),
pa su petlje besavne bez pretapanja."""
import os, subprocess, tempfile, wave
import numpy as np

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUD = os.path.join(KOREN, "game", "audio")
os.makedirs(AUD, exist_ok=True)
SR = 44100
rng = np.random.default_rng(1991)


# ------------------------------------------------------------ alati
def n_(sec):
    return int(round(sec * SR))

def t(sec):
    return np.arange(n_(sec)) / SR

def norm(x, peak=0.8):
    m = np.max(np.abs(x)) or 1.0
    return x / m * peak

def filtar(x, gain_fn):
    """Kruzni FFT filter: gain_fn(frekvencije) -> pojacanje."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    return np.fft.irfft(X * gain_fn(f), len(x))

def bp(lo, hi, red=2):
    def g(f):
        a = 1.0 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * red)) if lo else 1.0
        b = 1.0 / np.sqrt(1 + (f / hi) ** (2 * red)) if hi else 1.0
        return a * b
    return g

def sum_(n, lo=0, hi=0, red=2):
    return norm(filtar(rng.standard_normal(n), bp(lo, hi, red)), 1.0)

def glatko(n, brzina):
    """Spora slucajna kriva 0..1 (kruzna)."""
    return 0.5 + 0.5 * norm(filtar(rng.standard_normal(n), bp(0, brzina, 3)), 1.0)

def stavi(dst, src, pos, kruzno=True):
    pos = int(pos)
    if kruzno:
        idx = (np.arange(len(src)) + pos) % len(dst)
        np.add.at(dst, idx, src)
    else:
        end = min(len(dst), pos + len(src))
        if end > pos:
            dst[pos:end] += src[:end - pos]

def pan(x, p):
    """p od -1 (levo) do 1 (desno), jednaka snaga."""
    a = (np.asarray(p) + 1) * np.pi / 4
    return np.stack([x * np.cos(a), x * np.sin(a)])

def ir_sobe(rt60, svetlost=4000, dur=None, rani=True):
    """Stereo impuls sobe: rani odrazi + rep koji tamni kako opada."""
    dur = dur or min(rt60 * 1.2, 6.0)
    n = n_(dur)
    tt = np.arange(n) / SR
    ir = np.zeros((2, n))
    for k in range(2):
        z = rng.standard_normal(n)
        vis = filtar(z, bp(2000, 0)) * np.exp(-6.9 * tt / (rt60 * 0.45))
        niz = filtar(z, bp(0, 2000)) * np.exp(-6.9 * tt / rt60)
        ir[k] = filtar(vis * (svetlost / 8000) + niz, bp(60, svetlost))
        if rani:
            for _ in range(10):
                d = n_(rng.uniform(0.004, 0.07))
                ir[k, d] += rng.uniform(-1, 1) * 3.0
    ir[:, :n_(0.003)] *= np.linspace(0, 1, n_(0.003))
    return ir / np.sqrt(np.sum(ir ** 2, axis=1, keepdims=True))

def odjek(st, ir, mokro=0.3, kruzno=True):
    """st: (2, N) ili (N,). Vraca stereo sa odjekom."""
    if st.ndim == 1:
        st = np.stack([st, st])
    out = np.empty_like(st)
    for k in range(2):
        x = st[k]
        if kruzno:
            L = len(x)
            h = np.zeros(L); m = min(L, ir.shape[1]); h[:m] = ir[k, :m]
            w = np.fft.irfft(np.fft.rfft(x) * np.fft.rfft(h), L)
        else:
            L = len(x) + ir.shape[1]
            w = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir[k], L), L)[:len(x)]
        out[k] = x * (1 - mokro) + norm(w, np.max(np.abs(x)) or 1) * mokro * 1.4
    return out

def snimi(ime, sig, peak=0.7):
    """Upisuje OGG (Vorbis). sig: (N,) ili (2, N)."""
    if sig.ndim == 1:
        sig = np.stack([sig, sig])
    sig = norm(sig, peak)
    data = np.empty(sig.shape[1] * 2, dtype=np.int16)
    data[0::2] = (np.clip(sig[0], -1, 1) * 32767).astype(np.int16)
    data[1::2] = (np.clip(sig[1], -1, 1) * 32767).astype(np.int16)
    fd, tmp = tempfile.mkstemp(suffix=".wav"); os.close(fd)
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())
    cilj = os.path.join(AUD, ime)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-c:a", "libvorbis",
                    "-q:a", "3", cilj], check=True)
    os.remove(tmp)
    print(ime, os.path.getsize(cilj) // 1024, "KB")


# ------------------------------------------------------------ izvori zvuka
def modalni(dur, f0, odnosi, raspad, jacine, sum_udar=0.3, svetlo=6000):
    """Udarac po metalu: neharmonicni modovi + kratak sum udarca."""
    tt = t(dur)
    x = np.zeros_like(tt)
    for r, d, a in zip(odnosi, raspad, jacine):
        f = f0 * r * (1 + rng.uniform(-0.004, 0.004))
        if f < SR / 2:
            x += a * np.sin(2 * np.pi * f * tt + rng.uniform(0, 6.28)) * np.exp(-tt / d)
    u = n_(0.012)
    udar = rng.standard_normal(u) * np.exp(-np.arange(u) / (u / 5))
    x[:u] += sum_udar * filtar(udar, bp(300, svetlo))
    return x

CEV = dict(odnosi=[1, 2.76, 5.40, 8.93, 13.3], jacine=[1, .55, .35, .2, .1])

def kuc(dug):
    """Jedan udarac u cev ispod poda. dug=True -> cev zvoni dugo."""
    if dug:
        x = modalni(1.6, 196, CEV["odnosi"], [0.3, 0.18, 0.1, 0.05, 0.03], CEV["jacine"], 0.5)
    else:
        x = modalni(0.9, 196, CEV["odnosi"], [0.16, 0.09, 0.05, 0.03, 0.02], CEV["jacine"], 0.6)
        x[n_(0.3):] *= np.exp(-np.arange(len(x) - n_(0.3)) / n_(0.03))  # prigusi se rukom
    tt = t(len(x) / SR)
    x += 0.9 * np.sin(2 * np.pi * 55 * tt) * np.exp(-tt / (0.18 if dug else 0.08))  # tup udar kroz beton
    return x

DUGO, KRATKO, PAUZA = 0.9, 0.3, 0.3

def takt(prekid_na=None, glasnoca=1.0):
    """dugo, kratko, kratko, dugo -- isti tajming kao u originalnom dizajnu."""
    nizovi = [(True, DUGO), (False, KRATKO), (False, KRATKO), (True, DUGO)]
    duz = sum(d for _, d in nizovi) + 3 * PAUZA
    x = np.zeros(n_(duz + 1.2))
    pos = 0.0
    for i, (dug, d) in enumerate(nizovi):
        if prekid_na is not None and pos / duz > prekid_na:
            break
        k = kuc(dug) * rng.uniform(0.9, 1.05)
        stavi(x, k, n_(pos), kruzno=False)
        pos += d + PAUZA
    return x * glasnoca, duz

def ispod_poda(x):
    """Zvuk koji dolazi kroz pod: bez visokih, malo vise niskih."""
    return filtar(x, lambda f: bp(35, 1800, 2)(f) * (1 + 0.8 * np.exp(-((f - 70) / 40) ** 2)))

def koraci(n, broj, brzina=1.9, glas=0.5, tvrdo=True, pan_od=-0.8, pan_do=0.8, start=None):
    """Niz koraka koji prolazi s jedne strane na drugu (stereo)."""
    out = np.zeros((2, n))
    start = rng.integers(0, n) if start is None else start
    for i in range(broj):
        s = n_(0.08)
        z = rng.standard_normal(s) * np.exp(-np.arange(s) / (s / 6))
        k = filtar(z, bp(500, 5000 if tvrdo else 1500)) * 0.7
        tt = np.arange(s) / SR
        k += 0.6 * np.sin(2 * np.pi * 90 * tt) * np.exp(-tt / 0.02)
        p = pan_od + (pan_do - pan_od) * i / max(1, broj - 1)
        bliz = np.sin(np.pi * (i + 0.5) / broj) * 0.7 + 0.3
        st = pan(k * glas * bliz * rng.uniform(0.8, 1.1), p)
        pos = start + i * n_(1 / brzina * rng.uniform(0.95, 1.05))
        for c in range(2):
            stavi(out[c], st[c], pos)
    return out

def glasovi(n, broj=6, lo=250, hi=2800, slogovi=4.5, sirina=1.0):
    """Mrmljanje: vise 'glasova' (sum kroz pomerljive formante, ritam slogova)."""
    out = np.zeros((2, n))
    for _ in range(broj):
        z = rng.standard_normal(n)
        f1 = rng.uniform(lo, 800); f2 = rng.uniform(1000, hi)
        g = filtar(z, lambda f: np.exp(-((f - f1) / 180) ** 2) + 0.6 * np.exp(-((f - f2) / 350) ** 2))
        sl = glatko(n, slogovi * rng.uniform(0.7, 1.3)) ** 3
        fraze = (glatko(n, 0.25) > rng.uniform(0.35, 0.55)).astype(float)
        fraze = filtar(fraze, bp(0, 8, 2))
        g = norm(g, 1) * sl * np.clip(fraze, 0, 1)
        st = pan(g, rng.uniform(-sirina, sirina))
        out += st * rng.uniform(0.4, 1.0)
    return out

def zujanje(n, f=100, glas=1.0, zujavo=0.6):
    tt = np.arange(n) / SR
    x = np.zeros(n)
    for h in range(1, 12):
        x += (1 / h ** (1.2 - 0.6 * zujavo)) * np.sin(2 * np.pi * f * h * tt + h)
    return norm(x, glas)

def kap(dub=1.0):
    """Kap vode: kratka rezonanca koja brzo klizi navise + mali pljesak."""
    d = 0.18
    tt = t(d)
    f = rng.uniform(700, 1300) * dub
    faza = 2 * np.pi * np.cumsum(f * (1 + 2.5 * tt)) / SR
    x = np.sin(faza) * np.exp(-tt / 0.025)
    p = n_(0.004)
    x[:p] += rng.standard_normal(p) * 0.3
    return x

def pucketanje(n, gustina, lo=1500, hi=9000, glas=1.0, raspad=0.0015):
    out = np.zeros(n)
    broj = int(gustina * n / SR)
    for _ in range(broj):
        s = n_(rng.uniform(0.002, 0.012))
        z = rng.standard_normal(s) * np.exp(-np.arange(s) / (raspad * SR))
        stavi(out, z * rng.pareto(2.5) * 0.3, rng.integers(0, n))
    return norm(filtar(out, bp(lo, hi)), glas)

def zvono_elektricno(dur, f0=880):
    """Skolsko elektricno zvono: cekic udara ~22 puta u sekundi."""
    x = np.zeros(n_(dur + 1.5))
    k = 0.0
    while k < dur:
        u = modalni(0.25, f0, [1, 2.32, 4.25, 6.63], [0.2, 0.12, 0.06, 0.04], [1, .6, .4, .2], 0.2)
        stavi(x, u * rng.uniform(0.85, 1.0), n_(k), kruzno=False)
        k += 1 / 22.0
    return x


# ------------------------------------------------------------ RITAM
def ritam_petlja(takti, tisine, kvar=()):
    return np.roll(_ritam_petlja(takti, tisine, kvar), n_(0.05))

def _ritam_petlja(takti, tisine, kvar=()):
    delovi = []
    for i, ti in enumerate(tisine):
        x, duz = takt(prekid_na=kvar[i] if i < len(kvar) else None)
        celo = np.zeros(n_(duz + ti))
        m = min(len(celo), len(x))
        celo[:m] = x[:m]
        if len(x) > len(celo):  # rep zvonjave se obavija u sledeci deo
            celo[:len(x) - len(celo)] += x[len(celo):]
        delovi.append(celo)
    return np.concatenate(delovi)

IR_POD = ir_sobe(1.6, 3000)
IR_SALA = ir_sobe(3.2, 5000)
# kratka, suva soba samo za ritam (posebno seme, da se ostali zvuci ne promene)
_stanje = rng.bit_generator.state
IR_RITAM = ir_sobe(0.7, 2500)
rng.bit_generator.state = _stanje

r = ispod_poda(ritam_petlja(1, [2.0]))
snimi("ritam.ogg", odjek(r, IR_RITAM, 0.15), 0.6)
r = ispod_poda(ritam_petlja(1, [3.0]))
snimi("ritam_meni.ogg", odjek(r, IR_RITAM, 0.2), 0.3)
x, duz = takt()
r = np.concatenate([np.zeros(n_(0.2)), x, np.zeros(n_(0.8))])
snimi("ritam_jednom.ogg", odjek(ispod_poda(r), IR_RITAM, 0.15, kruzno=False), 0.8)
# pokvaren ritam (razum < 4): ponekad se prekine na pola, tempo se lomi
r = ritam_petlja(4, [2.0, 2.9, 1.6, 3.3], kvar=[None, 0.45, None, 0.65])
r = ispod_poda(r)
tt = np.arange(len(r)) / SR
r = r * (1 + 0.004 * np.sin(2 * np.pi * 0.3 * tt))  # blago drhtanje
_ = ir_sobe(2.4, 2500)  # zadrzava isti niz slucajnih brojeva za ostale zvuke
snimi("ritam_kvar.ogg", odjek(r, IR_RITAM, 0.2), 0.6)

# ------------------------------------------------------------ KRAJEVI (jednokratni)
def dva_takta(razmak=0.6, kraj=2.5, prekid=None):
    a, d = takt()
    b, d2 = takt(prekid_na=prekid)
    x = np.zeros(n_(d + razmak + d2 + kraj + 1.5))
    stavi(x, a, 0, kruzno=False); stavi(x, b, n_(d + razmak), kruzno=False)
    return x

# ODJEK: dva puna takta, glasno, velika prazna sala
x = dva_takta()
snimi("kraj_odjek.ogg", odjek(ispod_poda(x) * 0.6 + x * 0.4, ir_sobe(3.8, 5000, 5.0), 0.5, kruzno=False), 0.98)

# KVORUM: mnogo ruku kuca isti ritam, malo razmaknuto, i sve se utisava
x = dva_takta(kraj=3.0)
mnogo = np.zeros((2, len(x) + n_(0.5)))
for i in range(9):
    pom = n_(rng.uniform(0, 0.12))
    st = pan(np.concatenate([np.zeros(pom), x, np.zeros(n_(0.5) - pom)]) * rng.uniform(0.3, 1), rng.uniform(-0.9, 0.9))
    mnogo += st
mnogo = np.stack([ispod_poda(filtar(c, bp(0, 600))) for c in mnogo])
mnogo *= np.linspace(1, 0, mnogo.shape[1]) ** 1.5
snimi("kraj_kvorum.ogg", odjek(mnogo, IR_SALA, 0.5, kruzno=False), 0.45)

# EHO: takt se prekida, posle tisine samo dah
a, d = takt(prekid_na=0.55)
dah_n = n_(2.5)
dah = filtar(rng.standard_normal(dah_n), lambda f: np.exp(-((f - 900) / 500) ** 2) + 0.5 * np.exp(-((f - 2500) / 700) ** 2))
dah = norm(dah, 0.08) * np.sin(np.linspace(0, np.pi, dah_n)) ** 2
x = np.zeros(n_(d + 2.5) + dah_n + n_(1.5))
stavi(x, ispod_poda(a), 0, kruzno=False)
stavi(x, dah, n_(d + 2.5), kruzno=False)
snimi("kraj_eho.ogg", odjek(x, IR_POD, 0.4, kruzno=False), 0.7)

# ISTINA: ritam se odbija levo-desno i ostavlja svetli ton
x = dva_takta(kraj=3.0)
dl = n_(0.23)
L = x + 0.45 * np.concatenate([np.zeros(dl * 2), x[:-dl * 2]])
R = np.concatenate([np.zeros(dl), x[:-dl]]) * 0.8
tt = np.arange(len(x)) / SR
sjaj = (np.sin(2 * np.pi * 880 * tt) + 0.5 * np.sin(2 * np.pi * 1320 * tt)) * np.clip((tt - 1.0) / 3, 0, 1) * np.exp(-np.clip(tt - 4, 0, None) / 1.5)
st = np.stack([L + 0.06 * sjaj, R + 0.06 * sjaj])
snimi("kraj_istina.ogg", odjek(st, IR_SALA, 0.4, kruzno=False), 0.95)

# TISINA: ritam daleko ispod ulice, preko njega kisa i saobracaj
x = dva_takta(razmak=1.0)
n = len(x)
x = filtar(x, bp(30, 250))
kisa = sum_(n, 1500, 9000) * 0.12 + pucketanje(n, 300, 2000, 10000, 0.15)
auto = sum_(n, 40, 400) * (glatko(n, 0.2) ** 2) * 0.3
st = pan(norm(x, 0.35), 0) + np.stack([kisa + auto, np.roll(kisa, 777) + auto])
snimi("kraj_tisina.ogg", st, 0.4)


# ------------------------------------------------------------ AMBIJENTI (besavne petlje)
D = 24.0
N = n_(D)

def soba(st, rt, svetlo=4000, mokro=0.3):
    return odjek(st, ir_sobe(rt, svetlo), mokro, kruzno=True)

def mono(x, p=0.0):
    return pan(x, p)

def ton_sobe(glas=0.05, lo=40, hi=400):
    return np.stack([sum_(N, lo, hi), sum_(N, lo, hi)]) * glas

def udarac_drveta(f=900, glas=1.0):
    return modalni(0.12, f, [1, 1.58, 2.4], [0.02, 0.012, 0.008], [1, .5, .3], 0.4, 5000) * glas

amb = {}

# HOL: zagor studenata, koraci po kamenu, vrata
st = glasovi(N, 10, sirina=0.9) * 0.6 + ton_sobe(0.08)
for _ in range(5):
    st += koraci(N, rng.integers(6, 14), rng.uniform(1.7, 2.2), 0.6, pan_od=rng.uniform(-1, 1), pan_do=rng.uniform(-1, 1))
for _ in range(2):
    v = modalni(0.5, 70, [1, 1.9, 3.1], [0.12, 0.06, 0.03], [1, .5, .3], 0.8, 2000)
    tmp = np.zeros(N); stavi(tmp, v * 0.8, rng.integers(0, N)); st += mono(tmp, rng.uniform(-0.8, 0.8))
amb["hol"] = soba(st, 1.8, 5000, 0.35)

# AMFITEATAR: tiho, poneki sapat, skripa klupe, papir, kasalj
st = glasovi(N, 3, lo=300, hi=3500, sirina=1.0) * 0.25 + ton_sobe(0.06)
for _ in range(6):
    tmp = np.zeros(N)
    s = n_(rng.uniform(0.3, 0.7))
    skr = np.sin(2 * np.pi * np.cumsum(rng.uniform(300, 500) + 80 * np.sin(np.linspace(0, 9, s))) / SR)
    skr *= pucketanje(s, 400, 300, 3000, 1.0) * np.hanning(s)
    stavi(tmp, skr * 0.25, rng.integers(0, N)); st += mono(tmp, rng.uniform(-1, 1))
for _ in range(5):
    tmp = np.zeros(N); s = n_(rng.uniform(0.2, 0.5))
    stavi(tmp, sum_(s, 2500, 9000) * np.hanning(s) * 0.15, rng.integers(0, N)); st += mono(tmp, rng.uniform(-1, 1))
tmp = np.zeros(N); s = n_(0.35)
kas = filtar(rng.standard_normal(s), lambda f: np.exp(-((f - 600) / 400) ** 2)) * np.exp(-np.arange(s) / (s / 4))
stavi(tmp, norm(kas, 0.4), n_(15.5)); stavi(tmp, norm(kas, 0.3), n_(15.85)); st += mono(tmp, 0.5)
amb["amfiteatar"] = soba(st, 2.4, 5000, 0.4)

# HODNIK: neonka zuji i treperi, daleki koraci
treptaj = np.ones(N)
for _ in range(7):
    p = rng.integers(0, N - n_(0.5)); d = n_(rng.uniform(0.04, 0.3))
    treptaj[p:p + d] = rng.uniform(0, 0.3)
treptaj = filtar(treptaj, bp(0, 60, 1))
neon = zujanje(N, 100, 1.0, 0.8) * treptaj
klik = pucketanje(N, 1.5, 1500, 7000, 1.0)
st = mono(neon * 0.12 + klik * 0.15 * (treptaj < 0.9), 0.3) + ton_sobe(0.08, 30, 300)
st += koraci(N, 10, 1.6, 0.25, pan_od=-1, pan_do=-0.2, start=n_(6))
amb["hodnik"] = soba(st, 1.5, 3500, 0.4)

# STUDENTSKA SLUZBA: pisaca masina sa zvoncetom, pecat, tih razgovor
st = glasovi(N, 3, sirina=0.6) * 0.25 + ton_sobe(0.06)
tip = np.zeros(N); pos = n_(0.5)
while pos < N - n_(2):
    for _ in range(rng.integers(8, 30)):
        u = modalni(0.06, rng.uniform(1800, 2600), [1, 1.7, 2.9], [0.01, 0.006, 0.004], [1, .6, .3], 1.2, 9000)
        u += 0.5 * np.sin(2 * np.pi * 120 * t(0.06)) * np.exp(-t(0.06) / 0.01)
        stavi(tip, u * rng.uniform(0.5, 1), pos); pos += n_(rng.uniform(0.08, 0.2))
    if rng.random() < 0.6:
        zv = modalni(1.2, 2100, [1, 2.71, 5.1], [0.4, 0.2, 0.1], [1, .3, .15], 0.1)
        stavi(tip, zv * 0.35, pos); pos += n_(0.3)
        s = n_(0.35); vr = sum_(s, 800, 5000) * np.hanning(s) * 0.4  # vracanje valjka
        stavi(tip, vr, pos)
    pos += n_(rng.uniform(1.0, 3.0))
st += mono(tip * 0.6, 0.35)
for p in (4.0, 17.0):
    tmp = np.zeros(N); stavi(tmp, udarac_drveta(300, 1.0), n_(p)); stavi(tmp, udarac_drveta(320, 0.8), n_(p + 0.45))
    st += mono(tmp, -0.3)
amb["sluzba"] = soba(st, 1.0, 5000, 0.25)

# ARHIVA: neon, papir, prasina, pod skripi
def arhiva(vece):
    st = mono(zujanje(N, 100, 1.0, 0.5) * (0.05 if vece else 0.08), -0.2) + ton_sobe(0.07, 30, 250)
    for _ in range(3 if vece else 6):
        tmp = np.zeros(N); s = n_(rng.uniform(0.4, 1.2))
        stavi(tmp, sum_(s, 2000, 10000) * glatko(s, 12) ** 2 * np.hanning(s) * 0.2, rng.integers(0, N))
        st += mono(tmp, rng.uniform(-0.8, 0.8))
    for _ in range(3):
        tmp = np.zeros(N); s = n_(0.5)
        skr = pucketanje(s, 300, 400, 2500, 1.0) * np.hanning(s)
        stavi(tmp, skr * 0.3, rng.integers(0, N)); st += mono(tmp, rng.uniform(-0.6, 0.6))
    if vece:  # nesto daleko udara, iza zidova
        tmp = np.zeros(N)
        for p in (3.0, 3.5, 11.0, 18.2, 18.6, 19.0):
            stavi(tmp, filtar(kuc(False), bp(30, 400)) * 0.7, n_(p))
        st += mono(tmp, 0.6)
    return soba(st, 1.2 if not vece else 1.6, 3000, 0.35)
amb["arhiva"] = arhiva(False)
amb["arhiva_vece"] = arhiva(True)

# KANCELARIJA: zidni sat (tik-tak), radijator, tisina
st = ton_sobe(0.05, 30, 200)
sat = np.zeros(N)
for i in range(int(D)):
    stavi(sat, udarac_drveta(1500 if i % 2 else 1250, 0.5), n_(i))
st += mono(sat, 0.4)
rad = np.zeros(N)
for p in (5.3, 5.9, 14.2):
    stavi(rad, modalni(0.3, 420, CEV["odnosi"], [0.05, 0.03, 0.02, 0.01, 0.01], CEV["jacine"], 0.5) * 0.3, n_(p))
st += mono(rad, -0.6)
amb["kancelarija"] = soba(st, 0.7, 4000, 0.3)

# RACUNARSKA SALA: ventilatori, diskovi, tih pisak monitora
tt = np.arange(N) / SR
vent = np.zeros((2, N))
for k in range(4):
    f = round(rng.uniform(140, 260) * D) / D  # cela perioda u petlji
    ton_ = np.sin(2 * np.pi * f * tt + 0.3 * np.sin(2 * np.pi * 0.25 * tt)) * 0.15
    vent += mono(sum_(N, 80, 1500) * 0.5 + ton_, rng.uniform(-0.9, 0.9))
disk = np.zeros(N); pos = 0
while pos < N:
    for _ in range(rng.integers(3, 15)):
        u = modalni(0.02, rng.uniform(2500, 4000), [1, 1.5], [0.003, 0.002], [1, .5], 0.8, 9000)
        stavi(disk, u, pos); pos += n_(rng.uniform(0.01, 0.05))
    pos += n_(rng.uniform(0.5, 2.5))
st = vent * 0.25 + mono(disk * 0.25, 0.4) + mono(np.sin(2 * np.pi * 15734 * tt) * 0.004, 0)
amb["racunari"] = soba(st, 0.8, 6000, 0.2)

# OTVOREN TERMINAL: brujanje ekrana, kuckanje tastature, kratak pisak
st = mono(zujanje(N, 50, 1.0, 0.3) * 0.06, 0) + mono(sum_(N, 100, 1200) * 0.12, 0.2) + ton_sobe(0.05)
kl = np.zeros(N); pos = n_(2)
while pos < N - n_(3):
    for _ in range(rng.integers(4, 18)):
        u = modalni(0.04, rng.uniform(1200, 1700), [1, 2.3], [0.006, 0.004], [1, .4], 1.0, 8000)
        stavi(kl, u * rng.uniform(0.5, 1), pos); pos += n_(rng.uniform(0.07, 0.22))
    pos += n_(rng.uniform(2, 5))
st += mono(kl * 0.4, -0.2)
bip = np.zeros(N); stavi(bip, np.sin(2 * np.pi * 1000 * t(0.12)) * 0.1, n_(10))
st += mono(bip, 0)
amb["terminal"] = soba(st, 0.8, 5000, 0.2)

# ALARM: elektricno zvono u praznoj zgradi, pa odjek i ventilacija
st = ton_sobe(0.08, 60, 900)
zv = np.zeros(N); a = zvono_elektricno(4.0); stavi(zv, a, 0)
st += mono(zv * 0.5, 0.2)
amb["alarm"] = soba(st, 2.8, 5000, 0.5)

# RADIO: sum etra, pucketanje, zvizduci pri trazenju stanice, morze daleko
tt = np.arange(N) / SR
etar = sum_(N, 300, 5000) * (0.6 + 0.4 * glatko(N, 2))
zvizd = np.zeros(N)
for _ in range(4):
    s = n_(rng.uniform(1.0, 2.5)); f0 = rng.uniform(400, 2500); f1 = rng.uniform(300, 3000)
    fr = np.linspace(f0, f1, s)
    stavi(zvizd, np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.hanning(s) * 0.25, rng.integers(0, N))
morze = np.zeros(N); pos = n_(12)
for znak in "-.-. --.-":
    if znak == " ":
        pos += n_(0.4); continue
    d = 0.09 if znak == "." else 0.27
    stavi(morze, np.sin(2 * np.pi * 700 * t(d)) * 0.08, pos); pos += n_(d + 0.09)
st = mono(etar * 0.3 + pucketanje(N, 30, 1000, 8000, 0.4) + zvizd + morze, 0)
st[1] = np.roll(st[1], 13)
amb["radio"] = soba(st, 0.5, 6000, 0.15)

# PODRUM: kapi, tutnjava, cevi
st = ton_sobe(0.12, 20, 120)
for _ in range(14):
    tmp = np.zeros(N); stavi(tmp, kap(rng.uniform(0.8, 1.2)) * rng.uniform(0.2, 0.6), rng.integers(0, N))
    st += mono(tmp, rng.uniform(-0.9, 0.9))
tmp = np.zeros(N)
for p in (7.0, 19.0):
    stavi(tmp, filtar(modalni(1.5, 110, CEV["odnosi"], [0.4, 0.3, 0.2, 0.1, 0.05], CEV["jacine"], 0.3), bp(40, 1500)) * 0.25, n_(p))
st += mono(tmp, 0.5)
amb["podrum"] = soba(st, 2.2, 3000, 0.5)

# TUNEL: duboka promaja, kapi daleko, iznad prolazi saobracaj bulevara
promaja = np.stack([sum_(N, 30, 300), sum_(N, 30, 300)]) * (0.3 + 0.7 * glatko(N, 0.15)) * 0.4
st = promaja
for _ in range(8):
    tmp = np.zeros(N); stavi(tmp, kap(0.7) * rng.uniform(0.1, 0.3), rng.integers(0, N))
    st += mono(tmp, rng.uniform(-1, 1))
for c in (4.0, 15.0):
    s = n_(6); a = sum_(s, 25, 160) * np.hanning(s) ** 2 * 0.6
    tmp = np.zeros(N); stavi(tmp, a, n_(c)); st += mono(tmp, 0)
amb["tunel"] = soba(st, 4.0, 2500, 0.55)

# CUVARI: sapati koji kruze oko tebe, nisko brujanje
sap = np.zeros((2, N))
for i in range(5):
    z = sum_(N, 1500, 7000)
    sl = glatko(N, 5) ** 4 * (glatko(N, 0.3) > 0.55)
    sl = filtar(sl.astype(float), bp(0, 15, 1))
    ugao = np.sin(2 * np.pi * (tt / D) * rng.choice([1, 2, -1]) + rng.uniform(0, 6.28))
    sap += pan(z * sl * 0.35, ugao)
st = sap + np.stack([sum_(N, 30, 120), sum_(N, 30, 120)]) * 0.15
amb["cuvari"] = soba(st, 2.5, 4000, 0.45)

# SUMA: vetar u naletima, lisce, grane skripe, sova
nalet = glatko(N, 0.12) ** 2
vetar = np.zeros(N)
for lo, hi in ((150, 500), (400, 1200)):
    vetar += sum_(N, lo, hi) * nalet
lisce = sum_(N, 2500, 10000) * (nalet ** 1.5) * 0.4 + pucketanje(N, 80, 3000, 10000, 0.15) * nalet
st = np.stack([vetar * 0.5 + lisce, np.roll(vetar, n_(0.3)) * 0.5 + np.roll(lisce, n_(0.7))])
for _ in range(3):
    tmp = np.zeros(N); s = n_(rng.uniform(0.6, 1.4))
    fr = rng.uniform(250, 400) + 60 * np.sin(np.linspace(0, 4, s))
    skr = np.sin(2 * np.pi * np.cumsum(fr) / SR) * pucketanje(s, 500, 200, 2000, 1.0) * np.hanning(s)
    stavi(tmp, skr * 0.2, rng.integers(0, N)); st += mono(tmp, rng.uniform(-0.8, 0.8))
sova = np.zeros(N)
for p, d in ((9.0, 0.35), (9.8, 0.2), (10.1, 0.5)):
    s = n_(d); fr = 420 * (1 - 0.08 * np.linspace(0, 1, s))
    stavi(sova, np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.hanning(s) * 0.08, n_(p))
st += mono(sova, -0.6)
amb["suma"] = soba(st, 0.6, 7000, 0.15)

# VATRA: pucketanje, sistanje, tiho huktanje plamena
plamen = sum_(N, 60, 400) * (0.5 + 0.5 * glatko(N, 1.5)) * 0.5
sist = sum_(N, 3000, 10000) * glatko(N, 0.5) * 0.08
pucke = pucketanje(N, 25, 800, 9000, 0.8) + pucketanje(N, 4, 200, 3000, 0.6, 0.004)
st = np.stack([plamen + sist + pucke, plamen + np.roll(sist, 999) + np.roll(pucke, n_(0.01))])
st += pan(pucketanje(N, 6, 1500, 8000, 0.4), 0.6) + pan(pucketanje(N, 6, 1500, 8000, 0.4), -0.6)
amb["vatra"] = soba(st, 0.4, 8000, 0.1)

# ULICA: kisa, automobili kroz baru, tramvaj
kisa = np.stack([sum_(N, 1200, 9000), sum_(N, 1200, 9000)]) * 0.15
kisa += np.stack([pucketanje(N, 400, 2000, 10000, 0.2), pucketanje(N, 400, 2000, 10000, 0.2)])
st = kisa
for c, smer in ((3.0, 1), (10.0, -1), (17.5, 1)):
    s = n_(5); x = sum_(s, 60, 4000) * np.hanning(s) ** 3
    x += sum_(s, 2000, 8000) * np.hanning(s) ** 4 * 0.6  # sistanje guma po vodi
    p = np.linspace(-smer, smer, s)
    tmp = np.zeros((2, N)); a = pan(x * 0.5, p)
    for k in range(2):
        stavi(tmp[k], a[k], n_(c))
    st += tmp
tram = np.zeros(N)
z = modalni(1.5, 1400, [1, 2.4, 3.9], [0.5, 0.3, 0.2], [1, .4, .2], 0.2)
stavi(tram, z * 0.2, n_(13.0)); stavi(tram, z * 0.2, n_(13.4))
s = n_(8); stavi(tram, sum_(s, 30, 300) * np.hanning(s) ** 2 * 0.5, n_(12))
st += mono(tram, -0.4)
amb["ulica"] = soba(st, 0.9, 6000, 0.2)

def najtisi_rez(st):
    """Petlju pocni na najtisem mestu (kruzno pomeranje ne kvari besavnost)."""
    e = filtar(np.abs(st).sum(axis=0), bp(0, 20, 1))
    return np.roll(st, -int(np.argmin(e)), axis=1)

for ime, st in amb.items():
    st = najtisi_rez(st - st.mean(axis=1, keepdims=True))
    snimi("amb_%s.ogg" % ime, st, 0.5)

# KLIK u meniju: kratak mehanicki klik prekidaca
x = np.zeros(n_(0.08))
stavi(x, modalni(0.03, 2400, [1, 1.8], [0.004, 0.003], [1, .5], 1.0, 9000), 0, False)
stavi(x, modalni(0.03, 1900, [1, 1.8], [0.003, 0.002], [1, .5], 0.8, 9000) * 0.6, n_(0.025), False)
snimi("klik.ogg", x, 0.3)
