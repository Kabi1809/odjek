# -*- coding: utf-8 -*-
"""Provera 15 putanja iz brief-a (odeljak 10) i dodatnih pravila.

EHO u grani Papir ide preko P4 B: fioka 1981 (P2 B) više ne daje Spisak.

Pokretanje (iz foldera odjek):  python tests/test_putanje.py
"""
import itertools, json, os, sys

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOREN, "game", "python-packages"))
import odjek_motor as m

with open(os.path.join(KOREN, "game", "data", "game-graph.json"), encoding="utf-8-sig") as f:
    GRAF = json.load(f)

PUTANJE = {
    "END_ISTINA": ["D1A-D2A-P1A-P2A-P5A", "D1A-D2B-K1A-K2A-K5A", "D1A-D2C-T1A-T2A-T5A"],
    "END_EHO": ["D1B-D2A-P1C-P4B-P5B", "D1A-D2B-K1C-K4A-K5B", "D1A-D2C-T1A-T2A-T5B"],
    "END_KVORUM": ["D1A-D2A-P1A-P2A-P5C", "D1A-D2B-K1A-K2A-K5C", "D1A-D2C-T1A-T2A-T5C"],
    "END_ODJEK": ["D1A-D2A-P1A-P2B-P4B-P5E", "D1A-D2B-K1A-K2B", "D1A-D2C-T1A-T2B-T3B-T4A-T5E"],
    "END_TISINA": ["D1A-D2A-P1A-P2A-P5D", "D1A-D2B-K1A-K2A-K5D", "D1A-D2C-T1A-T2A-T5D"],
}

# Najkraći putevi iz kontrolne liste novog scenarija (tekst/scenario_novi.txt).
# D1 A se podrazumeva kad scenario ne navodi D1.
NAJKRACI = {
    "END_ISTINA": ["D1A-D2A-P1A-P2A-P5A", "D1A-D2B-K1A-K2A-K5A", "D1A-D2C-T1A-T2A-T5A"],
    "END_EHO": ["D1B-D2A-P1C-P4B-P5B", "D1A-D2B-K1C-K4A-K5B", "D1A-D2C-T1A-T2C-T4A-T5B",
                "D1A-D2C-T1B-T3A-T5B"],
    "END_KVORUM": ["D1A-D2A-P1B-P3B-P5C", "D1A-D2A-P1C-P4A", "D1A-D2A-P1C-P4B-P5C",
                   "D1A-D2B-K1A-K2A-K5C", "D1A-D2C-T1A-T2A-T5C"],
    "END_ODJEK": ["D1A-D2A-P1A-P2B-P4B-P5E", "D1A-D2B-K1A-K2B", "D1A-D2C-T1A-T2B-T3B-T4A-T5E",
                  "D1A-D2A-P1A-P2B-P4C", "D1A-D2B-K1B-K3A-K4B", "D1A-D2C-T1B-T3B"],
    "END_TISINA": ["D1A-D2A-P1B-P3C", "D1A-D2B-K1B-K3C", "D1A-D2C-T1C-T4C",
                   "D1A-D2A-P1C-P4B-P5D", "D1A-D2B-K1A-K2A-K5D", "D1A-D2C-T1A-T2A-T5D"],
}

greske = []
def proveri(uslov, poruka):
    if not uslov:
        greske.append(poruka)

# 1) 15 putanja
for kraj, lista in PUTANJE.items():
    for p in lista:
        try:
            dobijen, _ = m.odigraj(GRAF, p)
            proveri(dobijen == kraj, "%s daje %s, očekivano %s" % (p, dobijen, kraj))
            print("OK  %-32s -> %s" % (p, dobijen))
        except AssertionError as e:
            greske.append("%s: %s" % (p, e))

# 1b) najkraći putevi iz novog scenarija
for kraj, lista in NAJKRACI.items():
    for p in lista:
        try:
            dobijen, _ = m.odigraj(GRAF, p)
            proveri(dobijen == kraj, "%s daje %s, očekivano %s" % (p, dobijen, kraj))
            print("OK  %-32s -> %s" % (p, dobijen))
        except AssertionError as e:
            greske.append("%s: %s" % (p, e))

# 2) svaki next postoji, nema mrtvih čvorova
dostizni = set()
for cid, c in GRAF["nodes"].items():
    for o in c["options"]:
        proveri(o["next"] in GRAF["nodes"] or o["next"] in m.KRAJEVI, "%s%s vodi u nepostojeći %s" % (cid, o["key"], o["next"]))
        dostizni.add(o["next"])
for cid in GRAF["nodes"]:
    proveri(cid == GRAF["start"] or cid in dostizni, "Čvor %s je mrtav" % cid)

# 3) iscrpna pretraga svih prolaza: zaključavanje grana, finala, krajevi po granama
def svi_prolazi(cvor, stanje, put):
    if cvor in m.KRAJEVI:
        yield put, cvor, stanje
        return
    proveri(m.cvor_dozvoljen(cvor, stanje), "Ulazak u zaključan čvor %s (%s)" % (cvor, put))
    for o in GRAF["nodes"][cvor]["options"]:
        if not m.opcija_dostupna(o, stanje):
            continue
        s2 = dict(stanje)
        nxt = m.primeni(o, s2)
        for r in svi_prolazi(nxt, s2, put + [cvor + o["key"]]):
            yield r

krajevi_po_grani = {"papir": set(), "kod": set(), "tunel": set()}
broj = 0
for put, kraj, st in svi_prolazi(GRAF["start"], m.novo_stanje(GRAF), []):
    broj += 1
    krajevi_po_grani[st["grana"]].add(kraj)
    poseceni = [k[:-1] for k in put]
    for c in poseceni:
        g = m.GRANE.get(c[:1])
        proveri(g is None or g == st["grana"], "Prolaz %s meša grane" % "-".join(put))
for g, k in krajevi_po_grani.items():
    proveri(k == set(m.KRAJEVI), "Grana %s ne stiže do svih krajeva: %s" % (g, sorted(k)))
print("Ukupno različitih prolaza: %d" % broj)

# 3b) razum: u svakoj grani postoji prolaz gde razum padne na 0
pali = {"papir": False, "kod": False, "tunel": False}
for put, kraj, st in svi_prolazi(GRAF["start"], m.novo_stanje(GRAF), []):
    if st["razum"] <= 0:
        pali[st["grana"]] = True
for g, v in pali.items():
    proveri(v, "U grani %s razum nikad ne pada na 0" % g)

# 4) uzbuna zatamnjuje A i B u finalima; E samo kad je razum izgubljen (< početnog)
for fin in ("P5", "K5", "T5"):
    for kombinacija in itertools.product([True, False], repeat=8):
        st = m.novo_stanje(GRAF)
        for k, v in zip(["zapisnik", "spisak", "traka", "kljuc", "sluzbenica", "asistent", "domar", "kolega"], kombinacija):
            st[k] = v
        st["uzbuna"] = True
        for key in "AB":
            o = m.nadji_opciju(GRAF, fin, key)
            proveri(not m.opcija_dostupna(o, st), "%s%s dostupna uz uzbunu" % (fin, key))
            proveri(m.razlog(fin, o, st) == m.UZBUNA_RAZLOG, "%s%s pogrešan razlog" % (fin, key))
    o = m.nadji_opciju(GRAF, fin, "E")
    for razum in range(1, 4):
        st = m.novo_stanje(GRAF); st["razum"] = razum
        proveri(m.opcija_dostupna(o, st) == (razum < GRAF["initialState"]["razum"]), "%sE i razum=%d" % (fin, razum))

# 5) razum 0 vodi u ODJEK
st = m.novo_stanje(GRAF); st["razum"] = 1
proveri(m.primeni({"key": "X", "next": "P5", "razum": -1}, st) == "END_ODJEK", "razum 0 ne vodi u ODJEK")

# 6) zaključana grana ne može da se otvori
st = m.novo_stanje(GRAF); st["grana"] = "papir"
proveri(not m.cvor_dozvoljen("K1", st) and not m.cvor_dozvoljen("T3", st) and m.cvor_dozvoljen("P4", st), "zaključavanje grane")

if greske:
    print("\nGREŠKE:")
    for g in greske:
        print(" -", g)
    sys.exit(1)
print("\nSve provere prošle.")
