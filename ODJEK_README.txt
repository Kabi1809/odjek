ODJEK - Ren'Py verzija
======================

Pokretanje
- Otvori Ren'Py launcher, izaberi projekat "odjek" i klikni "Launch Project".
- Prvo ide naslovni ekran (klik ga ubrzava), pa meni: Nova igra, Nastavi, Podešavanja, Izlaz.
- Esc u igri otvara meni (Sačuvaj, Učitaj, Podešavanja, Istorija...).
- Igra se sama čuva posle svake odluke; "Nastavi" učitava poslednje čuvanje.

Gde je šta
- game/script.rpy            ceo tekst igre (scene, reakcije, krajevi, epilozi)
- game/data/game-graph.json  logika: opcije, uslovi, posledice (izvor istine)
- game/python-packages/odjek_motor.py   evaluator uslova, uzbuna, razum, zaključavanje grana
- game/odjek_osnova.rpy      scene->slike/sat/zvuk, HUD, ekran odluke, izbor lika, PS2 efekti, kartica kraja
- game/screens.rpy, gui.rpy, options.rpy   meni i izgled (prevedeno na srpski)
- game/audio/                generisani ritam, ambijent i završni zvukovi (.ogg, vidi CREDITS.txt)
- game/gui/odjek/            zrno, vinjeta, scanlines, okviri teksta
- tests/test_putanje.py      provera 15 putanja i pravila: python tests/test_putanje.py
- alati/generisi_zvuk.py   ponovo pravi sve zvukove kao OGG (treba numpy i ffmpeg)
- alati/generisi_efekte.py   ponovo pravi PS2 efekte (treba numpy i Pillow)

Promena teksta: menjaš rečenicu u script.rpy. Promena logike (uslovi, gde opcija vodi):
menjaš game/data/game-graph.json, pa pokreneš test.

Pravila iz brief-a koja su ugrađena
- Zatamnjene opcije se vide, sive su, a ispod piše razlog ("Znaju da si ovde.",
  "Nemaš šta da pročitaš.", "Ne čuješ ga dovoljno." ...).
- Uzbuna ostaje do kraja i zatamnjuje A i B u finalu. Opcija E samo kad je razum < 4.
- Razum 0 vodi pravo u ODJEK. Posle D2 ne može se ući u drugu granu.
- Kad je razum izgubljen: scene prelaze u plave varijante, ritam se ponekad prekine
  na pola, sat ponekad stane, a poneka rečenica se ponovi.
- Gore levo predmeti i saveznici, gore desno sat. Prelazi su fade u crno (~800 ms).
- Kraj: uvod zavisi od puta, zajednička scena, epilog, crni ekran "5. novembar 1991."
  i ime kraja, poslednji zvuk je ritam, drugačiji za svaki kraj. Zatim meni.
- PS2 efekti (zrno, vinjeta, linije) se pale i gase u Podešavanjima.

Mapiranje scena na slike
  Scena 0 hol ........ bg hol (Figma materijali, sloj Gemini_..._vconom)
  D1 ................. cg amfiteatar
  D2 ................. bg hodnik
  P1 / P2 / P3 ....... cg studentska_sluzba / bg arhiva_soba_21 / bg arhiva_nocu -> cg arhiva_nocu
  P4 / P5 ............ cg kancelarija_profesora / bg brvnara -> cg brvnara
  K1 / K2 / K3 ....... bg racunarska_sala / bg otvoren_terminal / cg ulaz_u_salu
  K4 / K5 ............ cg radio_i_mapa / bg radio_soba (cg radio_soba ako je tu Asistent ili Profesor)
  T1 / T2 / T3 ....... cg vrata_podruma / cg raskrsnica_ispod_bulevara / bg hodnik_cuvara
  T4 / T5 ............ bg rub_sume (cg rub_sume uz Kolegu) / bg brvnara -> cg brvnara
  Brvnara i radio soba imaju svoje slike (bg/cg brvnara, bg/cg radio_soba, i plave verzije).
  Tekst je iz tekst/scenario_novi.txt (sva finala su u brvnari Radio-kluba).
  ODJEK .............. mutna slika mesta finala (iz K2 B prazna računarska sala), epilog bg kraj_odjek
  KVORUM ............. brvnara (toplo), cg kraj_kvorum, epilog cg amfiteatar
  EHO ................ mesto finala (tamno), bg kraj_eho, epilog bg hodnik plavo
  ISTINA ............. mesto finala (jako svetlo), bg kraj_istina, epilog cg kraj_istina
  TIŠINA ............. bg fon_noc, epilog bg kraj_tisina
  Meni ............... bg meni (snimak fasade FON-a noću)

Šta još fali
- Lutke u hodniku čuvara (T3), krug od 12 silueta za finale.
- Sporedni likovi nemaju posebne sprajtove; vide se samo u scenama sa likovima (cg).
- Lična scena za svakog od petoro likova u epilogu (mesto: label licna_scena u script.rpy).
- Pravi zvučni fajlovi: sada je sve generisano iz koda (alati/...).
- Font: DejaVu Sans / DejaVu Sans Mono (ima č ć š ž đ). Pikselski font (VT323) nije ubačen.
- Tekst nije lektorisan (npr. "Čekajš", "kažm", "džpu", "zaplake", "Udite", "Hodi").
