# -*- coding: utf-8 -*-
"""ODJEK - motor igre (bez Ren'Py-ja).

Ovde je sva logika iz game-graph.json: uslovi (requires), posledice (set,
razum), zakljucavanje grane i razlozi za zatamnjene opcije. Ren'Py skripta i
test (tests/test_putanje.py) koriste isti kod, pa test proverava pravu igru.
Nema eval-a: uslovi se citaju malim parserom.
"""

import re

KRAJEVI = ("END_ODJEK", "END_KVORUM", "END_EHO", "END_ISTINA", "END_TISINA")
GRANE = {"P": "papir", "K": "kod", "T": "tunel"}

# Razlozi ispod zatamnjene opcije kad fali predmet ili saveznik.
# (cvor, opcija) -> lista (promenljiva, poruka); prva koja fali daje poruku.
RAZLOZI = {
    ("P5", "A"): [("zapisnik", u"Nemaš šta da pročitaš.")],
    ("P5", "B"): [("spisak", u"Nemaš šta da pročitaš."), ("kolega", u"Nema ko da te čuje.")],
    ("K5", "A"): [("traka", u"Nemaš šta da pustiš.")],
    ("K5", "B"): [("asistent", u"Ne znaš kako.")],
    ("T5", "A"): [("zapisnik", u"Nemaš šta da izneseš.")],
    ("T5", "B"): [("kljuc", u"Nemaš čime.")],
    ("T4", "B"): [("kolega", u"Nema ko da te čuje.")],
}
UZBUNA_RAZLOG = u"Znaju da si ovde."
RAZUM_RAZLOG = u"Ne čuješ ga dovoljno."

_TOK = re.compile(r"\s*(\(|\)|&&|\|\||!=|==|<=|>=|<|>|!|[A-Za-z_][A-Za-z_0-9]*|-?\d+)")


def _tokeni(izraz):
    izraz = izraz.strip()
    pos, out = 0, []
    while pos < len(izraz):
        m = _TOK.match(izraz, pos)
        if not m:
            raise ValueError("Ne razumem uslov: %r" % izraz)
        out.append(m.group(1))
        pos = m.end()
        while pos < len(izraz) and izraz[pos].isspace():
            pos += 1
    return out


class _Parser(object):
    def __init__(self, tokeni, stanje):
        self.t = tokeni
        self.i = 0
        self.s = stanje

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self):
        tok = self.peek()
        self.i += 1
        return tok

    def ili(self):
        v = self.i_()
        while self.peek() == "||":
            self.take()
            d = self.i_()
            v = v or d
        return v

    def i_(self):
        v = self.ne()
        while self.peek() == "&&":
            self.take()
            d = self.ne()
            v = v and d
        return v

    def ne(self):
        if self.peek() == "!":
            self.take()
            return not self.ne()
        return self.poredi()

    def poredi(self):
        a = self.atom()
        if self.peek() in ("<", ">", "<=", ">=", "==", "!="):
            op = self.take()
            b = self.atom()
            return {"<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b,
                    "==": a == b, "!=": a != b}[op]
        return a

    def atom(self):
        tok = self.take()
        if tok is None:
            raise ValueError("Uslov se naglo završava")
        if tok == "(":
            v = self.ili()
            if self.take() != ")":
                raise ValueError("Fali zatvorena zagrada")
            return v
        if re.match(r"-?\d+$", tok):
            return int(tok)
        if tok in ("true", "false"):
            return tok == "true"
        if tok not in self.s:
            raise ValueError("Nepoznata promenljiva u uslovu: %s" % tok)
        return self.s[tok]


def proceni(izraz, stanje):
    """Vrati True/False za izraz poput 'zapisnik && !uzbuna' ili 'razum < 4'."""
    if not izraz:
        return True
    p = _Parser(_tokeni(izraz), stanje)
    v = p.ili()
    if p.peek() is not None:
        raise ValueError("Višak u uslovu: %r" % izraz)
    return bool(v)


def novo_stanje(graf):
    return dict(graf["initialState"])


def cvor_dozvoljen(cvor_id, stanje):
    """Posle D2 ne može se ući u čvor druge grane."""
    g = GRANE.get(cvor_id[:1])
    if g is None:
        return True
    return stanje.get("grana") == g


def opcija_dostupna(opcija, stanje):
    return proceni(opcija.get("requires"), stanje)


def razlog(cvor_id, opcija, stanje):
    """Kratak razlog ispod zatamnjene opcije (ili None ako je dostupna)."""
    req = opcija.get("requires")
    if not req or proceni(req, stanje):
        return None
    if "uzbuna" in req and stanje.get("uzbuna"):
        return UZBUNA_RAZLOG
    if "razum" in req:
        return RAZUM_RAZLOG
    for var, poruka in RAZLOZI.get((cvor_id, opcija["key"]), []):
        if not stanje.get(var):
            return poruka
    lista = RAZLOZI.get((cvor_id, opcija["key"]))
    return lista[0][1] if lista else u"Nije moguće."


def nadji_opciju(graf, cvor_id, kljuc):
    for o in graf["nodes"][cvor_id]["options"]:
        if o["key"] == kljuc:
            return o
    raise KeyError("%s nema opciju %s" % (cvor_id, kljuc))


def primeni(opcija, stanje):
    """Pravilo motora: set, pa razum, pa next. Razum <= 0 vodi u END_ODJEK."""
    for k, v in (opcija.get("set") or {}).items():
        if k == "uzbuna" and stanje.get("uzbuna"):
            continue  # uzbuna jednom postavljena ostaje do kraja
        if k == "grana" and stanje.get("grana"):
            continue  # grana se ne menja posle D2
        stanje[k] = v
    if opcija.get("razum"):
        stanje["razum"] = stanje["razum"] + opcija["razum"]
    if stanje["razum"] <= 0:
        return "END_ODJEK"
    return opcija["next"]


def odigraj(graf, putanja, stanje=None):
    """putanja: 'D1A-D2A-P1A-P2A-P5A'. Vraća (kraj, stanje).

    Diže grešku ako je opcija zatamnjena, ako redosled ne prati graf ili ako
    se uđe u zaključanu granu."""
    if stanje is None:
        stanje = novo_stanje(graf)
    trenutni = graf["start"]
    for korak in putanja.split("-"):
        cvor_id, kljuc = korak[:-1], korak[-1]
        if cvor_id != trenutni:
            raise AssertionError("Očekivan čvor %s, a putanja kaže %s" % (trenutni, cvor_id))
        if not cvor_dozvoljen(cvor_id, stanje):
            raise AssertionError("Čvor %s je zaključan (grana %s)" % (cvor_id, stanje.get("grana")))
        o = nadji_opciju(graf, cvor_id, kljuc)
        if not opcija_dostupna(o, stanje):
            raise AssertionError("Opcija %s je zatamnjena: %s" % (korak, razlog(cvor_id, o, stanje)))
        trenutni = primeni(o, stanje)
        if trenutni in KRAJEVI:
            return trenutni, stanje
    raise AssertionError("Putanja %s ne stiže do kraja (stoji na %s)" % (putanja, trenutni))
