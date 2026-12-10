## ODJEK - osnova igre: stanje, likovi, zvuk, prelazi, ekrani (HUD, odluke,
## izbor lika, efekti). Priča je u script.rpy, logika u data/game-graph.json.

init -10 python:
    import json
    import odjek_motor as motor

    with renpy.open_file("data/game-graph.json") as _f:
        GRAF = json.loads(_f.read().decode("utf-8-sig"))

    renpy.music.register_channel("ritam", mixer="music", loop=True, tight=True)
    renpy.music.register_channel("ambijent", mixer="sfx", loop=True, tight=True)

    ## Igrivi likovi: ključ foldera, ime, rod (za imena slika), opis.
    LIKOVI = [
        ("marija", "Marija", "z", u"Četvrta godina. Sedi uz prozor, pa uvek prva zna kad se napolju nešto promeni."),
        ("andjelija", "Anđelija", "z", u"Četvrta godina. Ume da ćuti dok drugi ne kažu više nego što su hteli."),
        ("pavle", "Pavle", "m", u"Četvrta godina. Sve zapisuje, i ono što ne razume. Naročito to."),
        ("andrija", "Andrija", "m", u"Četvrta godina. Kad svi krenu levo, proveri šta je desno."),
        ("aleksa", "Aleksa", "m", u"Četvrta godina. Pita ono što drugi ne smeju, i ne odustaje od odgovora."),
    ]
    _IZRAZI = {
        "z": {"neutral": "neutralna", "strah": "uplasena", "srecan": "srecna", "ljut": "ljuta"},
        "m": {"neutral": "neutralan", "strah": "uplasen", "srecan": "srecan", "ljut": "ljut"},
    }

    def portret(kljuc, izraz="neutral"):
        rod = "m"
        for k, _ime, r, _o in LIKOVI:
            if k == kljuc:
                rod = r
        ime = "%s %s krupno spreda" % (kljuc, _IZRAZI[rod][izraz])
        if renpy.has_image(ime, exact=True):
            return ime
        return "%s %s krupno spreda" % (kljuc, _IZRAZI[rod]["neutral"])

    ## Portreti sporednih likova (images/sporedni/<kljuc> portret.png).
    SPOREDNI = {
        u"Profesor": "profesor",
        u"Službenica": "sluzbenica",
        u"Kolega": "kolega",
        u"Domar": "domar",
        u"Asistent": "asistent",
    }

    def portret_govornika(who):
        """Portret za say ekran: igrač ili sporedni lik, inače None.
        Kad je razum izgubljen, igrač je uplašen, a sporedni likovi plavi."""
        if who is None:
            return None
        if who == IME:
            return portret(igrac, "strah" if razum_izgubljen() else izraz)
        k = SPOREDNI.get(who)
        if k is None or not renpy.has_image(k + " portret", exact=True):
            return None
        if razum_izgubljen():
            return Transform(k + " portret", matrixcolor=SaturationMatrix(0.35) * TintMatrix("#a8c0ff"))
        return k + " portret"

    ## Scene: pozadina, sat, ambijent, jačina ritma (raste kroz igru).
    SCENE = {
        "0":  dict(bg="bg hol", sat="13:40", amb="hol", ritam=0.0),
        "D1": dict(bg="cg amfiteatar", sat="14:05", amb="amfiteatar", ritam=0.20),
        "D2": dict(bg="bg hodnik", sat="14:12", amb="hodnik", ritam=0.35),
        "P1": dict(bg="cg studentska_sluzba", sat="14:20", amb="sluzba", ritam=0.40),
        "P2": dict(bg="bg arhiva_soba_21", sat="14:50", amb="arhiva", ritam=0.50),
        "P3": dict(bg="bg arhiva_nocu", sat="17:40", amb="arhiva_vece", ritam=0.65),
        "P4": dict(bg="cg kancelarija_profesora", sat="15:30", amb="kancelarija", ritam=0.0),
        "P5": dict(bg="bg brvnara", sat="23:50", amb="vatra", ritam=0.90),
        "K1": dict(bg="bg racunarska_sala", sat="14:20", amb="racunari", ritam=0.40),
        "K2": dict(bg="bg otvoren_terminal", sat="14:40", amb="terminal", ritam=0.60),
        "K3": dict(bg="cg ulaz_u_salu", sat="14:45", amb="alarm", ritam=0.55),
        "K4": dict(bg="cg radio_i_mapa", sat="15:00", amb="radio", ritam=0.55),
        "K5": dict(bg="bg radio_soba", sat="23:30", amb="radio", ritam=0.90),
        "T1": dict(bg="cg vrata_podruma", sat="14:20", amb="podrum", ritam=0.60),
        "T2": dict(bg="cg raskrsnica_ispod_bulevara", sat="14:50", amb="tunel", ritam=0.65),
        "T3": dict(bg="bg hodnik_cuvara", sat="15:10", amb="cuvari", ritam=0.70),
        "T4": dict(bg="bg rub_sume", sat="22:30", amb="suma", ritam=0.75),
        "T5": dict(bg="bg brvnara", sat="23:45", amb="vatra", ritam=0.95),
    }

    ## Zamenske slike, za slučaj da neka slika nedostaje. Brvnara i radio
    ## soba sada imaju svoje slike, pa je lista prazna.
    ZAMENE = {}

    def slika(ime):
        if not renpy.has_image(ime, exact=True) and ime in ZAMENE:
            return ZAMENE[ime]
        return ime

    ## Pitanje iznad opcija u svakoj odluci.
    PITANJA = {
        "D1": u"Šta radiš?", "D2": u"Kuda?", "P1": u"Šta joj kažeš?",
        "P2": u"Koju fioku otvaraš?", "P3": u"Šta radiš?", "P4": u"Šta kažeš?",
        "P5": u"Šta radiš?", "K1": u"Terminal traži signal.", "K2": u"Šta radiš sa zapisom?",
        "K3": u"Šta mu kažeš?", "K4": u"Šta radiš?", "K5": u"Šta radiš?",
        "T1": u"Ulaziš li u podrum?", "T2": u"Kuda?", "T3": u"Koja vrata?",
        "T4": u"Šta radiš?", "T5": u"Šta radiš?",
    }

    ## Mesto finala/odluke iz koje se ulazi u kraj (za uvode krajeva).
    MESTO_BG = {
        "P3": "arhiva_nocu", "P4": "kancelarija_profesora", "P5": "brvnara",
        "K2": "racunarska_sala", "K3": "ulaz_u_salu", "K4": "radio_i_mapa", "K5": "radio_soba",
        "T3": "hodnik_cuvara",
        "T4": "rub_sume", "T5": "brvnara",
    }

    def pozadina(ime):
        """Kad je razum izgubljen, scena se tiho menja u plavu varijantu."""
        ime = slika(ime)
        if razum_izgubljen() and renpy.has_image(ime + " plavo", exact=True):
            return ime + " plavo"
        return ime

    def mesto(sa_likovima=False):
        cvor = ulaz[:2] if ulaz else "P5"
        osnova = MESTO_BG.get(cvor, "brvnara")
        if sa_likovima and renpy.has_image(slika("cg " + osnova), exact=True):
            return slika("cg " + osnova)
        return slika("bg " + osnova)

    def razum_izgubljen():
        return st.get("razum", 2) < GRAF["initialState"]["razum"]

    def predmeti_hud():
        out = []
        for k, ime in (("zapisnik", u"ZAPISNIK"), ("spisak", u"SPISAK"), ("traka", u"TRAKA"), ("kljuc", u"KLJUČ")):
            if st.get(k):
                out.append(ime)
        return out

    def saveznici_hud():
        out = []
        for k, ime in (("kolega", u"Kolega"), ("sluzbenica", u"Službenica"), ("asistent", u"Asistent"), ("domar", u"Domar")):
            if st.get(k):
                out.append(ime)
        return out

    def opcije_za(cvor_id):
        out = []
        for o in GRAF["nodes"][cvor_id]["options"]:
            ok = motor.opcija_dostupna(o, st)
            out.append(dict(key=o["key"], label=o["label"], ok=ok,
                            razlog=None if ok else motor.razlog(cvor_id, o, st)))
        return out

    def postavi_sat(cvor_id):
        global sat
        novi = SCENE[cvor_id]["sat"]
        # Kad je razum izgubljen, sat ponekad stane: ostaje staro vreme.
        if razum_izgubljen() and sat and renpy.random.random() < 0.5:
            return
        sat = novi

## Stanje igre (kopija initialState iz game-graph.json).
default st = {}
default BIO = "bio"
default IME = ""
default igrac = "marija"
default izraz = "neutral"
default sat = ""
default ulaz = ""
default cvor = ""
default persistent.krajevi = set()
default persistent.efekat_zrno = True
default persistent.efekat_vinjeta = True

## Likovi. Igrač nema rod; sporedni likovi imaju samo uloge.
define kolega = Character("Kolega", who_color="#d9b45f")
define profesor = Character("Profesor", who_color="#c9a0a0")
define sluzbenica = Character("Službenica", who_color="#d9b45f")
define asistent = Character("Asistent", who_color="#8fc7b0")
define domar = Character("Domar", who_color="#c2b28f")
define glas = Character("Glas", who_color="#9a9a9a")
define cuvar1 = Character("Čuvar 1", who_color="#a7a7a0")
define cuvar2 = Character("Čuvar 2", who_color="#a7a7a0")
define cuvar3 = Character("Čuvar 3", who_color="#a7a7a0")
define ti = Character("[IME]", who_color="#e6e6e0")

## Prelazi: fade u crno oko 800 ms.
define fade_crno = Fade(0.4, 0.0, 0.4)
define fade_spor = Fade(1.0, 0.5, 1.0)

transform mutno:
    blur 14
    matrixcolor SaturationMatrix(0.6) * BrightnessMatrix(-0.05)

transform tamno:
    matrixcolor SaturationMatrix(0.5) * BrightnessMatrix(-0.32)

transform jako_svetlo:
    matrixcolor BrightnessMatrix(0.16) * ContrastMatrix(1.15)

transform toplo:
    matrixcolor TintMatrix("#ffe2b8")

transform pojava(y=0.5, trajanje=2.0):
    xalign 0.5 yalign y alpha 0.0
    linear trajanje alpha 1.0

## Natpis u meniju posle prvog kraja: jedva se vidi, ponekad trepne.
transform meni_pamti:
    alpha 0.0
    pause 4.0
    linear 3.0 alpha 0.28
    block:
        pause 6.0
        linear 0.05 alpha 0.05
        linear 0.10 alpha 0.30
        pause 9.0
        repeat

transform portret_mali:
    fit "contain" xysize (440, 440)

## Razum: pun segment blago diše; izgubljen segment se strese, bljesne crveno i potamni.
transform razum_pun:
    alpha 1.0
    linear 1.6 alpha 0.8
    linear 1.6 alpha 1.0
    repeat

transform razum_trese:
    xoffset 0
    linear 0.08 xoffset 5
    linear 0.08 xoffset -5
    linear 0.08 xoffset 3
    linear 0.08 xoffset -3
    linear 0.08 xoffset 0

transform razum_bljesak:
    alpha 1.0
    linear 1.4 alpha 0.0

## Zrno: četiri sličice šuma koje se smenjuju.
image zrno:
    "gui/odjek/zrno1.png"
    zoom 2.0
    pause 0.08
    "gui/odjek/zrno2.png"
    zoom 2.0
    pause 0.08
    "gui/odjek/zrno3.png"
    zoom 2.0
    pause 0.08
    "gui/odjek/zrno4.png"
    zoom 2.0
    pause 0.08
    repeat

################################################################################
## Pomoćne labele
################################################################################

## Ulazak u scenu: pozadina, sat, ambijent i ritam.
label udji(cvor_id):
    $ cvor = cvor_id
    $ _s = SCENE[cvor_id]
    if not motor.cvor_dozvoljen(cvor_id, st):
        ## Zaključana grana: ovo se ne dešava u normalnoj igri.
        $ renpy.full_restart()
    scene expression pozadina(_s["bg"]) with fade_crno
    $ postavi_sat(cvor_id)
    if _s["amb"]:
        $ renpy.music.play("audio/amb_%s.ogg" % _s["amb"], channel="ambijent", fadein=1.0, if_changed=True)
    else:
        $ renpy.music.stop(channel="ambijent", fadeout=2.0)
    call ritam(_s["ritam"])
    return

## Ritam u pozadini: tiho na početku, sve glasnije. Kad je razum izgubljen,
## pušta se verzija koja se ponekad prekine na pola.
label ritam(jacina):
    if jacina <= 0 and not razum_izgubljen():
        $ renpy.music.set_volume(0.0, delay=2.0, channel="ritam")
        return
    $ _fajl = "audio/ritam_kvar.ogg" if razum_izgubljen() else "audio/ritam.ogg"
    $ renpy.music.play(_fajl, channel="ritam", fadein=1.0, if_changed=True)
    $ renpy.music.set_volume(max(jacina, 0.35), delay=1.5, channel="ritam")
    return

## Odluka: prikazuje opcije iz grafa, primenjuje posledice, čuva igru.
## Vraća slovo opcije u _return, a sledeći čvor u promenljivoj sledeci.
label odluka(cvor_id):
    window hide
    $ _izbor = renpy.call_screen("odluka", cvor_id=cvor_id, pitanje=PITANJA.get(cvor_id, ""), opcije=opcije_za(cvor_id))
    $ _opcija = motor.nadji_opciju(GRAF, cvor_id, _izbor)
    $ sledeci = motor.primeni(_opcija, st)
    $ ulaz = cvor_id + _izbor
    $ renpy.force_autosave(take_screenshot=False, block=True)
    return _izbor

################################################################################
## Ekrani
################################################################################

style odjek_naracija is default:
    color "#e3e1d8"
    size 34
    outlines [(2, "#000000a0", 0, 0)]

style odjek_mono is default:
    font "fonts/DejaVuSansMono.ttf"
    color "#d8d6cc"
    outlines [(2, "#000000c0", 0, 0)]

## HUD: predmeti i saveznici gore levo, sat gore desno.
screen hud():
    zorder 50
    vbox:
        xpos 34 ypos 26
        spacing 4
        for p in predmeti_hud():
            text p style "odjek_mono" size 26 color "#e0c77a"
        for s in saveznici_hud():
            text "+ " + s style "odjek_mono" size 22 color "#a9b8a8"
    if sat:
        text sat style "odjek_mono" size 40 xalign 1.0 xoffset -40 ypos 22

    ## Razum kao "health bar": jedan segment po poenu razuma.
    $ _rmax = GRAF["initialState"]["razum"]
    $ _r = max(0, min(_rmax, st.get("razum", _rmax)))
    hbox:
        xalign 1.0 xoffset -40 ypos 80
        spacing 8
        text "RAZUM" style "odjek_mono" size 22 yalign 0.5 color ("#e0c77a" if _r == _rmax else "#7fa0d0")
        for _i in range(_rmax):
            if _i < _r:
                add Solid("#e0c77a" if _r == _rmax else "#7fa0d0") xysize (54, 16) yalign 0.5 at razum_pun
            else:
                fixed:
                    yalign 0.5
                    xysize (54, 16)
                    at razum_trese
                    add Solid("#3a3d48")
                    add Solid("#d04040") at razum_bljesak

## Odluka u PS2 stilu: lista iznad okvira, trouglasti kursor.
## Zaključane opcije se ne prikazuju.
screen odluka(cvor_id, pitanje, opcije):
    modal True
    zorder 60

    $ _prvi = [o["key"] for o in opcije if o["ok"]]

    frame:
        style "odjek_okvir"
        xalign 0.5 yalign 0.97
        xsize 1600 ysize 230
        text pitanje style "odjek_naracija" xpos 40 ypos 30 size 36 xmaximum 1520

    vbox:
        xpos 200 yalign 1.0 yoffset -300
        spacing 10
        for o in opcije:
            if o["ok"]:
                button:
                    style "odjek_opcija"
                    action [Play("sound", "audio/klik.ogg"), Return(o["key"])]
                    default_focus (o["key"] == _prvi[0])
                    hbox:
                        spacing 14
                        text "▶" style "odjek_kursor"
                        text o["label"] style "odjek_opcija_tekst" xmaximum 1100

    ## Portret izabranog lika uz odluku.
    add portret(igrac, "strah" if razum_izgubljen() else izraz) at portret_mali xalign 1.0 xoffset -120 yalign 1.0 yoffset -245

style odjek_okvir is default:
    background Frame("gui/odjek/okvir.png", 8, 8)

style odjek_opcija is default:
    background Frame("gui/odjek/okvir_hover.png", 8, 8)
    hover_background Frame("gui/odjek/okvir.png", 8, 8)
    padding (22, 10, 30, 10)
    xminimum 900

style odjek_kursor is odjek_mono:
    size 30
    color "#00000000"
    hover_color "#e0c77a"
    yalign 0.5

style odjek_opcija_tekst is default:
    size 34
    color "#c9c7bd"
    hover_color "#ffffff"

style odjek_razlog is default:
    size 22
    italic True
    color "#8e8a7c"

## Izbor lika: pet portreta, opis pri prelasku mišem.
screen izbor_lika():
    modal True
    default opis = ""
    add Solid("#000")
    text "Ko si ti?" style "odjek_mono" size 46 xalign 0.5 ypos 120
    hbox:
        xalign 0.5 yalign 0.48
        spacing 40
        for k, ime, rod, o in LIKOVI:
            button:
                action [Play("sound", "audio/klik.ogg"), Return(k)]
                hovered SetScreenVariable("opis", o)
                unhovered SetScreenVariable("opis", "")
                background Frame("gui/odjek/okvir_hover.png", 8, 8)
                hover_background Frame("gui/odjek/okvir.png", 8, 8)
                padding (12, 12)
                vbox:
                    spacing 12
                    add portret(k) fit "contain" xysize (300, 300)
                    text ime style "odjek_mono" size 32 xalign 0.5
    text opis style "odjek_naracija" xalign 0.5 ypos 860 xmaximum 1500 text_align 0.5

## PS2 sloj preko celog ekrana (može da se isključi u podešavanjima).
screen ps2_efekti():
    zorder 200
    if persistent.efekat_zrno:
        add "zrno"
    if persistent.efekat_vinjeta:
        add "gui/odjek/vinjeta.png"

init python:
    config.always_shown_screens.append("ps2_efekti")

## Kartica sa datumom na kraju: 5. novembar 1991. i ime kraja.
label kartica_datuma(ime_kraja, zvuk):
    $ persistent.krajevi.add(ime_kraja)
    hide screen hud
    $ renpy.music.stop(channel="ambijent", fadeout=2.0)
    $ renpy.music.stop(channel="ritam", fadeout=2.0)
    scene black with fade_spor
    $ renpy.pause(1.5, hard=True)
    show expression Text("5. novembar 1991.", style="odjek_mono", size=44) as datum at pojava(0.45, 3.0)
    $ renpy.pause(3.0, hard=True)
    show expression Text(ime_kraja, style="odjek_mono", size=72, color="#e6e2d2") as naslov_kraja at pojava(0.56, 3.0)
    play sound zvuk
    $ renpy.pause(9.0)
    hide datum
    hide naslov_kraja
    with Dissolve(2.0)
    $ renpy.pause(1.0, hard=True)
    call odjava(ime_kraja)
    return


################################################################################
## Odjava: Zapisnik kao krediti, pa jedna rečenica po kraju, pa glavni meni.
## Prvi put ide celom brzinom; posle toga može da se preskače klikom.
################################################################################

default persistent.odjava_vidjena = False

init python:
    ## Zasluge. Upiši imena kad budu poznata; ništa se ne izmišlja.
    ZAPISNIK_PRISUTNI = [
        u"Scenario i ideja: Kabi",
        u"Zvuk: napravljen u kodu, bez tuđih snimaka",
        u"Font: DejaVu Sans Mono",
    ]

    ## Poslednji red Zapisnika i rečenica posle crnog, po kraju.
    ODJAVA_REC = {
        u"ISTINA": u"Zvuk ne pita dvaput istu osobu. Ali zna gde spavaš.",
        u"KVORUM": u"Pet godina prolazi brže nego što misliš.",
        u"TIŠINA": u"Onaj student iz šume te je pogledao kad ste se mimoišli. Sutra on sedi u zadnjem redu.",
        u"ODJEK": u"Sada ti kucaš. Neko, negde, upravo je podigao glavu.",
    }

    def odjava_recenica(kraj):
        if kraj == u"EHO":
            if ulaz == "P5B":
                return u"Kolega i dalje ništa ne čuje. Zato ga svake noći budi."
            return u"Kabl je presečen. A ti i dalje, svake noći u ponoć, čuješ kako neko diše."
        return ODJAVA_REC.get(kraj, u"")

    def _bez_tagova(t):
        import re
        return re.sub(r"\{[^}]*\}", "", t)

## Zapisnik: redovi su (tekst, veličina, boja); poslednji se kuca slovo po slovo.
screen zapisnik(redovi, cps=None):
    zorder 100
    vbox:
        xalign 0.5 yalign 0.45
        xmaximum 1500
        spacing 16
        for _i, _r in enumerate(redovi):
            text _r[0] style "odjek_mono" size _r[1] color _r[2] xalign 0.5 text_align 0.5 xmaximum 1500 slow_cps (cps if (_i == len(redovi) - 1) else None)

label red_zapisnika(tekst, vel=36, boja="#d8d6cc"):
    $ _zap.append((tekst, vel, boja))
    show screen zapisnik(list(_zap), 26)
    play sound "audio/pisaca.ogg" loop
    $ renpy.pause(len(_bez_tagova(renpy.substitute(tekst))) / 26.0 + 0.15, hard=_odj_hard)
    stop sound
    $ renpy.pause(0.7, hard=_odj_hard)
    return

label odjava(kraj):
    $ _odj_hard = not persistent.odjava_vidjena
    $ _zap = []
    scene black
    $ renpy.pause(2.5, hard=True)
    $ renpy.music.play("audio/ritam.ogg", channel="ritam", fadein=3.0)
    $ renpy.music.set_volume(0.15, delay=0.0, channel="ritam")

    call red_zapisnika("RADIO-KLUB", 48, "#e0c77a")
    call red_zapisnika("Zapisnik sa sednice, 5. novembar 1991, 00:00, Dom kluba.", 32)
    call red_zapisnika("Prisutni:", 32)
    $ _k = 0
    while _k < len(ZAPISNIK_PRISUTNI):
        call red_zapisnika(ZAPISNIK_PRISUTNI[_k], 30, "#a9b8a8")
        $ _k += 1

    if kraj == "ISTINA":
        call red_zapisnika("Glas: niko.", 36)
        call red_zapisnika("Sednica ne važi.", 36)
        $ renpy.pause(1.0, hard=_odj_hard)
        $ _zap[-1] = ("{s}Sednica ne važi.{/s}", 36, "#8e8a7c")
        show screen zapisnik(list(_zap), None)
        $ renpy.pause(1.2, hard=_odj_hard)
        call red_zapisnika("Sledeća sednica: 5. novembar 1996, 00:00.", 26, "#8e8a7c")
    elif kraj == "KVORUM":
        call red_zapisnika("Glas: [IME].", 36)
        call red_zapisnika("Sledeća sednica: 5. novembar 1996, 00:00.", 30)
    elif kraj == "EHO":
        $ renpy.music.play("audio/ritam_kvar.ogg", channel="ritam", if_changed=True)
        call red_zapisnika("Glas: —", 36)
        $ renpy.music.stop(channel="ritam")
        $ renpy.pause(1.5, hard=_odj_hard)
    elif kraj == "TIŠINA":
        call red_zapisnika("Glas: student prve godine.", 36)
    else:
        call red_zapisnika("Glas: (nepoznat)", 36)

    $ renpy.pause(2.5, hard=_odj_hard)
    hide screen zapisnik with Dissolve(2.0)
    $ renpy.music.stop(channel="ritam", fadeout=3.0)
    $ renpy.pause(2.0, hard=True)

    show expression Text(odjava_recenica(kraj), style="odjek_naracija", size=40, xmaximum=1400, text_align=0.5) as jeziva at pojava(0.5, 2.5)
    $ renpy.pause(4.5, hard=_odj_hard)
    play sound "audio/ritam_jednom.ogg"
    $ renpy.pause(3.5, hard=_odj_hard)
    hide jeziva with Dissolve(2.5)
    $ renpy.pause(1.0, hard=True)
    $ persistent.odjava_vidjena = True
    return
