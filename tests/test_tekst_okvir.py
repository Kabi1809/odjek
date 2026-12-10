# -*- coding: utf-8 -*-
"""Proverava da nijedna replika/naracija iz script.rpy, nijedno pitanje i
nijedna opcija iz game-graph.json ne izlaze iz svog okvira.

Okvir dijaloga (gui.rpy/screens.rpy): širina teksta 1510 px (test meri sa 1480 radi rezerve), font DejaVu Sans
34 px, visina okvira 230 px, tekst počinje 34 px od vrha -> najviše 4 reda.
Prelom se računa po stvarnoj širini slova (Pillow + DejaVuSans), a ako font
ili Pillow nisu dostupni, po proseku od 0.60 * veličine fonta po znaku.
Pokretanje: python tests/test_tekst_okvir.py
"""
import json, os, re, sys

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKRIPTA = os.path.join(KOREN, "game", "script.rpy")
GRAF = os.path.join(KOREN, "game", "data", "game-graph.json")

DIJALOG = dict(sirina=1480, font=34, redova=4)
PITANJE = dict(sirina=1500, font=36, redova=1)   # okvir odluke 1600, tekst od 40 px
OPCIJA = dict(sirina=1100, font=34, redova=2)    # opcije ne smeju do portreta desno

def _merilo():
    try:
        from PIL import ImageFont
    except Exception:
        return None
    for p in [os.path.join(KOREN, "game", "fonts", "DejaVuSans.ttf"),
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "C:\\Windows\\Fonts\\DejaVuSans.ttf", "DejaVuSans.ttf"]:
        try:
            ImageFont.truetype(p, 10)
        except Exception:
            continue
        return lambda vel, _p=p: ImageFont.truetype(_p, vel)
    return None

_MERILO = _merilo()
_FONTOVI = {}

def sirina(tekst, vel):
    if _MERILO:
        try:
            f = _FONTOVI.setdefault(vel, _MERILO(vel))
            return f.getlength(tekst)
        except Exception:
            pass
    return len(tekst) * vel * 0.60

def redova(tekst, sir, vel):
    tekst = re.sub(r"\{[^}]*\}", "", tekst).replace("\\n", "\n")
    ukupno = 0
    for pasus in tekst.split("\n"):
        red, n = "", 1
        for rec in pasus.split(" "):
            probni = (red + " " + rec) if red else rec
            if red and sirina(probni, vel) > sir:
                n += 1
                red = rec
            else:
                red = probni
        ukupno += n
    return ukupno

def replike():
    lin = re.compile(r'^\s*(?:[a-z_]+\s+)?"((?:[^"\\]|\\.)*)"\s*(?:with\s+\w+)?\s*$')
    for i, l in enumerate(open(SKRIPTA, encoding="utf-8"), 1):
        s = l.strip()
        if s.startswith(("#", "$", "scene", "show", "play", "call", "jump", "label",
                         "if ", "elif", "else", "menu", "return", "define", "default")):
            continue
        m = lin.match(l)
        if m:
            yield i, m.group(1)

def main():
    greske = []
    najduze = []
    for i, t in replike():
        n = redova(t, DIJALOG["sirina"], DIJALOG["font"])
        najduze.append((n, i))
        if n > DIJALOG["redova"]:
            greske.append("script.rpy:%d ima %d redova (dozvoljeno %d): %s..." % (i, n, DIJALOG["redova"], t[:60]))
    g = json.load(open(GRAF, encoding="utf-8"))
    cvorovi = g.get("nodes", g)
    for cid, c in (cvorovi.items() if isinstance(cvorovi, dict) else []):
        if not isinstance(c, dict):
            continue
        for o in c.get("options", []):
            n = redova(o.get("label", ""), OPCIJA["sirina"], OPCIJA["font"])
            if n > OPCIJA["redova"]:
                greske.append("opcija %s%s ima %d redova: %s" % (cid, o.get("key"), n, o.get("label")))
    # Pitanja iznad opcija (odjek_osnova.rpy, PITANJA)
    osn = open(os.path.join(KOREN, "game", "odjek_osnova.rpy"), encoding="utf-8").read()
    blok = osn[osn.index("PITANJA = {"):]
    blok = blok[:blok.index("}")]
    for k, t in re.findall(r'"(\w+)"\s*:\s*"((?:[^"\\]|\\.)*)"', blok):
        n = redova(t, PITANJE["sirina"], PITANJE["font"])
        if n > PITANJE["redova"]:
            greske.append("pitanje %s ima %d redova: %s" % (k, n, t))
    najduze.sort(reverse=True)
    print("Merenje:", "DejaVuSans (Pillow)" if _MERILO else "procena po broju znakova")
    print("Najduži blokovi:", ", ".join("red %d (%d)" % (i, n) for n, i in najduze[:5]))
    if greske:
        print("\n".join(greske))
        print("PADA: %d tekstova izlazi iz okvira." % len(greske))
        sys.exit(1)
    print("Sav tekst staje u okvire.")

if __name__ == "__main__":
    main()
