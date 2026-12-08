## ODJEK - tekst igre. Izvor teksta: SCENARIO (scenario+tekst), izvor logike:
## data/game-graph.json. Odluke se prikazuju preko "call odluka", koja čita
## opcije i uslove iz grafa; ovde je samo tekst i reakcije posle klika.

################################################################################
## Naslovni ekran
################################################################################

label splashscreen:
    scene black
    $ renpy.pause(3.0)
    $ renpy.music.play("audio/ritam.ogg", channel="ritam")
    $ renpy.music.set_volume(0.25, channel="ritam")
    show expression Text("4. novembar 1991.", style="odjek_mono", size=40) as red1 at pojava(0.40, 2.0)
    pause 2.0
    show expression Text("Beograd. Fakultet organizacionih nauka.", style="odjek_mono", size=40) as red2 at pojava(0.48, 2.0)
    pause 2.0
    show expression Text("Dvadeset godina od osnivanja.", style="odjek_mono", size=40) as red3 at pojava(0.56, 2.0)
    pause 4.0
    hide red1
    hide red2
    hide red3
    with Dissolve(2.0)
    show expression Text("ODJEK", style="odjek_mono", size=140, color="#e6e2d2") as naslov at pojava(0.5, 3.0)
    pause 3.0
    $ renpy.music.set_volume(0.6, delay=1.0, channel="ritam")
    pause 5.5
    $ renpy.music.stop(channel="ritam", fadeout=2.5)
    hide naslov with Dissolve(2.0)
    return

################################################################################
## Početak: izbor lika
################################################################################

label start:
    stop music fadeout 1.0
    $ st = dict(GRAF["initialState"])
    $ izraz = "neutral"
    $ sat = ""
    $ ulaz = ""
    scene black with Dissolve(0.5)
    $ igrac = renpy.call_screen("izbor_lika")
    $ IME = [ime for k, ime, r, o in LIKOVI if k == igrac][0]
    $ BIO = "bila" if [r for k, ime, r, o in LIKOVI if k == igrac][0] == "z" else "bio"
    show expression Text(IME + ". Četvrta godina. Ponedeljak ujutru.", style="odjek_naracija", size=40) as potvrda at pojava(0.5, 1.5)
    pause 3.0
    hide potvrda with Dissolve(1.0)
    show screen hud
    jump scena_0

################################################################################
## SCENA 0 - Ulaz u zgradu (09:40)
################################################################################

label scena_0:
    call udji("0")
    "Ponedeljak je, devet i četrdeset. U holu fakulteta miriše na mokre kapute i na kafu iz automata koji radi samo kad hoće."
    "Ti si [IME], student četvrte godine. Znaš ovu zgradu napamet: koja vrata škripe, koji sprat nema grejanje, u kom uglu se ne čuje zvono."
    "Danas je dvadeset godina od osnivanja fakulteta. Na oglasnoj tabli visi plakat sa fotografijom prve generacije. Niko ga ne gleda."
    kolega "Ej, pa ti si. Mislio sam da ćeš i ovo da propustiš."
    kolega "Čuješ li ti da automat opet ne radi? Treba ga udariti sa leve strane. Tako je Domar rekao."
    "Kolega udara automat dlanom. Čaša pada, i kafa je prelila do pola."
    kolega "Vidi, čak i radi kad ga se ne bojiš. Ma, Domar inače kaže da zgrada ume da šumi kad zahladi. Cevi, kaže. Ja mu ne verujem, ali ga ni ne pitam dalje."
    kolega "Hajdemo, Profesor ne voli kad neko uđe posle njega. A danas nešto nije kao obično. Gleda kroz nas kad nas pozdravlja."
    "Prolazite pored plakata. Na slici prve generacije dvanaest lica gleda u isti crni objektiv. Jedno lice je okrenuto malo u stranu, kao da ga je nešto pozvalo."
    "Ulazite zajedno u amfiteatar."
    jump D1

################################################################################
## Prolog - D1 Amfiteatar (10:05)
################################################################################

label D1:
    call udji("D1")
    profesor "Dakle, kolege, organizacija nije hijerarhija. Organizacija je dogovor o tome ko koga sluša. Zapišite. Ko koga sluša."
    "Pišeš. Ili bar počinješ da pišeš."
    "Ispod poda nešto se pomera. Ne glasno. Kao kad se u zidu probudi cev. Dugo, kratko, kratko, dugo."
    "Čekaš da neko podigne glavu. Niko ne podiže. Olovke idu dalje."
    kolega "Šta ti je? Piši, za pet minuta diktira formulu."
    "Zvuk se vraća. Dugo, kratko, kratko, dugo. Drvo klupe ispod tvojih stopala jedva primetno vibrira, kao da neko dole broji."
    $ izraz = "strah"
    "Profesor prestaje da govori. Gleda pravo u tebe, samo na trenutak, a onda nastavlja kao da je pogled bio deo rečenice."
    call odluka("D1")
    if _return == "A":
        "Spuštaš olovku. Podižeš torbu tiho, kao da ti je neko rekao da te niko ne sme primetiti. Profesor ne zaustavlja predavanje."
        "Dok prolaziš pored katedre, čuješ ga kako kaže, tako tiho da samo ti možeš da ga čuješ:"
        profesor "Pa evo ga."
    else:
        "Cela sala se okreće. Profesor ostaje miran."
        profesor "Šta to, kolega?"
        ti "Zvuk. Ispod poda."
        kolega "Ja ne čujem ništa."
        profesor "Ako vam je potreban vazduh, izađite. Niko neće zameriti."
        "Kolega ustaje sa tobom."
        kolega "Ne verujem ti. Ali ne bih voleo da ceo amfiteatar gleda u mene kao što gleda u tebe."
    $ izraz = "neutral"
    jump expression sledeci

################################################################################
## D2 Hodnik prvog sprata (10:12)
################################################################################

label D2:
    call udji("D2")
    "Hodnik je prazan. Pod ti odjekuje pod nogama čak i kad stojiš."
    "Zvuk više nije samo ispod. Dolazi iz zidova, iz poda, iz tavanice. A ipak, kad se okreneš, znaš odakle je najjači."
    if st["kolega"]:
        kolega "Idemo. Ali biraj ti. Ja ne znam šta tražimo."
        kolega "Čuo sam sebe kako kažem ‚idemo‘. To nije bio moj plan."
    else:
        "Sam si. Hodnik ti to ne zamera."
    "Sa leve strane čuješ pisaću mašinu i tiho radio. Sa desne bruji ventilator i miriše na toplu plastiku. Odozdo duva hladan vazduh koji miriše na vlažan beton."
    "Ovo je trenutak u kome bi razuman čovek otišao kući. Ti znaš da nećeš. Znaš i da će se, kad izabereš, ostala vrata iza tebe zatvoriti."
    call odluka("D2")
    if _return == "A":
        "Pisaća mašina prestaje čim kreneš prema vratima. Kao da te je čula."
    elif _return == "B":
        "Metalna vrata su hladna na dodir i pomalo vlažna. Iza njih neko pretura po disketama."
    else:
        "Ništa ne kažeš. Hladan vazduh ti ide uz noge dok silaziš, i svaka stepenica je malo niža nego što bi trebalo."
    jump expression sledeci

################################################################################
## GRANA PAPIR
################################################################################

label P1:
    call udji("P1")
    "U službi su već spustili roletnu za prijem, ali Službenica još sedi i slaga kartone. Pored nje radio govori nešto o ratu, tihim, ravnim glasom."
    sluzbenica "Zatvoreno je, dete. Prijem je bio do dva. Ako ti treba overa, dođi sutra."
    "Okreće dugme na radiju i glas nestaje."
    sluzbenica "Dosta je vesti za jedan dan."
    sluzbenica "Ti si četvrta godina, je l’ da? Poznajem te po koracima. Svi vi koji ste ovde duže hodate isto."
    "Dok govori, prstima lupka po stolu. Dugo, kratko, kratko, dugo. Ne primećuje."
    call odluka("P1")
    if _return == "A":
        "Službenica prestaje da lupka. Gleda u prste, pa u tebe."
        sluzbenica "Iskreno. Otkad radim ovde, niko mi nije rekao ‚iskreno‘, a da je mislio na istinu."
        "Tišina."
        sluzbenica "Pre dvadeset godina, kad sam došla, jedna devojka je imala oči kao tvoje. Posle toga više nije dolazila na predavanja. Ne pitam te ništa."
        sluzbenica "Evo ti ključ od arhive, soba dvadeset jedan. I nemoj da kažeš Profesoru ništa o ovom razgovoru."
    elif _return == "B":
        "Čekaš da se okrene prema radiju. Fioka ne škripi. Ključ je hladan i težak."
        $ izraz = "strah"
        "Kad podigneš pogled, ona te gleda kroz staklo. Ne kaže ništa. Podiže slušalicu telefona."
    else:
        sluzbenica "Za Profesora? Gore je, soba trista dvanaest. Ljubazan je. To ti je ono što treba da te brine."
        "Ne smeje se."
    jump expression sledeci

label P2:
    call udji("P2")
    sluzbenica "Svaki zapis je razmaknut pet godina. Poslednja pre ove godine je ona koja ti treba. Ja ne znam šta je u njima. Nisam nikad pitala."
    "Kvaka na ormaru je hladna. Fioka sa godinom 1986 je poslednja pre 1991."
    call odluka("P2")
    if _return == "A":
        "Fioka se otvara bez otpora. Unutra je sveska u platnenim koricama. Na prvoj strani, rukom:"
        "„Zapisnik sa sednice, 4. novembar 1986. Petnaest godina. Prisutni: dvanaest. Odsutni: nijedan. Predmet: izbor glasa. Izabrana: studentkinja treće godine. Glas dat u ponoć. Zvuk je utihnuo na pet godina. Sledeća sednica: 4. novembar 1991.“"
        "Čitaš dva puta. Datum ispod je tvoj datum."
    elif _return == "B":
        "Fioka se zaglavljuje. Udaraš šakom. Iz zida se vraća isti udarac, malo kasnije, kao eho koji se nešto premislio."
        "Fioka popušta. Unutra je list sa dvanaest redova. Svaki ima ulogu i godinu prijema: „Profesor, 1971.“ „Asistent, 1974.“ i tako redom."
        "Dvanaesti red je prazan. Pored njega olovkom: „čeka se glas.“"
        if razum_izgubljen():
            "Neonka je prestala da zuji. Samo za trenutak. Dovoljno da čuješ sebe kako dišeš u istom ritmu."
    else:
        sluzbenica "Kad već pitaš, neću te zaustavljati. Gore je. Trista dvanaest."
    jump expression sledeci

label P3:
    $ _odakle = ulaz
    call udji("P3")
    $ izraz = "strah"
    if _odakle == "P1B":
        "Ispred sobe dvadeset jedan zaključavaš vrata za sobom. U fioci sa godinom 1986 leži sveska. Tek što je otvaraš, čuješ ključ u bravi."
    else:
        "Profesor te vodi do arhive tihim korakom, kao da te prati kući. Otključava vrata ključem iz svoje fioke."
        scene expression pozadina("cg arhiva_nocu") with dissolve
        profesor "Evo. Ono što ste tražili je ovde. Samo me sačekajte, hoću da vam pokažem."
    scene expression pozadina("cg arhiva_nocu") with dissolve
    profesor "Ne trudite se da se sakrijete, kolega. Zgrada je stara. Svaki korak se čuje. Službenica mi je javila, a i bez nje bih znao."
    profesor "Niste prvi i nećete biti poslednji. Samo želim da razgovaramo."
    call odluka("P3")
    if _return == "A":
        scene expression pozadina("bg arhiva_nocu") with dissolve
        "Povlačiš se iza police. Profesor te ne traži. Otvara fioku 1986 kao da je njegova, čita naglas:"
        profesor "Dvanaest. Ove godine opet dvanaest, ali jedna stolica prazna."
        "Vraća svesku, tapka je dva puta, kao da je smiruje."
        profesor "Večeras ćemo je popuniti."
        "Odlazi. Kad se zatvore vrata, uzimaš svesku. Papir je još topao."
    elif _return == "B":
        "Izlaziš iza police. Profesor se ne iznenađuje."
        profesor "Rado vidim da ste hrabri. To će nam trebati."
        "Ništa više ne treba da se kaže. Sve što sledi već je prihvaćeno."
    else:
        "Ne trčiš, nego hodaš brzo, kao čovek koji neće da bude primećen. Iza tebe Profesor ne zove. Čuješ samo kako zatvara fioku i kako sveska pada nazad na svoje mesto."
    jump expression sledeci

label P4:
    call udji("P4")
    if razum_izgubljen():
        call ritam(0.5)
    profesor "Uđite, kolega. Vrata ne škripe, ja sam ih podmazao. Ljudi ne vole da uđu negde gde vrata škripe."
    profesor "Sedite. Kafu? Mogu da donesem. Ovde, na ovom fakultetu, svako ko čuje nešto baš na dan osnivanja dođe kod mene. Nije vas mnogo. U proseku jedan na pet godina."
    profesor "Mi to zovemo probni sluh. Niste bolesni. Ne umišljate. Samo ste jedan od retkih koji čuju ono što zgrada već dvadeset godina govori."
    profesor "Kvorum je skup ljudi koji pazi da zgrada ostane tiha. Ne traži se mnogo. Jedan glas. Jedno veče."
    "Govori mirno i tiho, kao čovek koji čita dobru knjigu naglas. Na stolu ispred njega leži otvoren imenik, a pored njega dvanaest sivih olovaka u čaši, jedna manje nego što bi trebalo."
    call odluka("P4")
    if _return == "A":
        profesor "Dobro. To je mudro. Službenica će vam dati ključ. Stići ćete na vreme."
        "Ne postavlja pitanje „na šta zapravo pristajem“, a ni ti."
    elif _return == "B":
        "Profesor ne insistira. Pruža ti list papira."
        profesor "Ako se predomislite, ponoć. Amfiteatar. Bez kaputa, toplo je kad se okupimo."
        "Na listu dvanaest redova: uloga i godina prijema. Dvanaesti red je prazan."
    else:
        "Profesor izlazi. U gornjoj fioci pronalaziš ključ od arhive i fotografiju prve generacije. Dvanaest lica, u prvom redu jedno prazno mesto."
        $ izraz = "strah"
        "Čuješ korake. Kafa nije trajala dugo. Profesor ulazi, ne pita ništa."
        profesor "Vidim da ste već našli ono što ste tražili. Hajdemo, pokazaću vam ostalo."
    jump expression sledeci

label P5:
    call udji("P5")
    $ izraz = "strah"
    "Amfiteatar ne liči na sebe. Klupe su iste, ali se čini da ih ima više nego jutros."
    if razum_izgubljen() and renpy.random.random() < 0.6:
        "Amfiteatar ne liči na sebe. Klupe su iste, ali se čini da ih ima više nego jutros."
    if st["zapisnik"]:
        "Zapisnik ti peče džep."
    if st["spisak"]:
        "Spisak imena je presavijen u tvojoj ruci. Dvanaesti red ostaje prazan."
    scene expression pozadina("cg amfiteatar_ponoc") with dissolve
    profesor "Rado vidim da ste došli."
    profesor "Ne brinite. Niko neće ništa da vam učini. Samo ćete da sedite i da odgovorite kad vas pitaju."
    if st["uzbuna"]:
        "Svi se okreću istovremeno. Znaju da si ovde. Znaju od podneva."
    call odluka("P5")
    jump expression sledeci

################################################################################
## GRANA KOD
################################################################################

label K1:
    call udji("K1")
    asistent "Ne diraj četvrti. Taj ne voli kad ga neko budi."
    asistent "Čekaj, ti si četvrta godina. Nije ti ovo prvi put ovde. Ali ovaj terminal, kolega, nije za nastavu."
    "Na ekranu piše: NEPOZNAT KORISNIK. UNESI SIGNAL. Pored tastature stoji drvena kutija sa dva dugmeta, jednim dužim i jednim kraćim."
    "Signal već znaš. Dugo, kratko, kratko, dugo. Isti je kao onaj iz amfiteatra i iz hodnika."
    call odluka("K1")
    if _return == "A":
        "Prsti idu sami. Duže dugme, dva puta kraće, pa opet duže. Terminal škljocne kao da se nešto pomerilo iza zida."
        "Na ekranu zeleno: DOBRODOŠLI. ZAPIS 04.11.1971–04.11.1991. UČITAVANJE."
    elif _return == "B":
        $ izraz = "strah"
        "Kucaš brzo, bez misli. Svaki pogrešan pokušaj vraća se kao zvuk iz zida, malo kasnije i malo glasnije."
        "Na trećem pokušaju zid ti odgovara u istom ritmu. Vrata sale se otvaraju."
    else:
        "Asistent odlaže skriptu. Dugo ne govori."
        asistent "Ako me pitaš kako da otvoriš četvrti, ne otvaraš ga. On otvori tebe."
        "Pa onda tiho:"
        asistent "Čujem ga i ja. Od treće godine doktorata. Ne govorim nikome, jer bi me poslali lekaru. Dođi, pokazaću ti nešto."
    jump expression sledeci

label K2:
    call udji("K2")
    "Na ekranu je zapis dug dvadeset godina. Talas je isti od početka do kraja, osim na svaka četiri takta, gde se pojavljuje mala neravnina. Disanje."
    "U susednom fajlu stoji lista: CLANOVI.TXT. Dvanaest redova."
    call odluka("K2")
    if _return == "A":
        "Kaseta se okreće u magnetofonu. Ekran ti pokazuje procenat. Kad stigne do sto, slušalice kratko škljocnu. Kaseta je tvoja."
    elif _return == "B":
        $ izraz = "strah"
        "Stavljaš slušalice na uši. Prva dva minuta je samo ritam. Pa onda disanje. Pa reči, tiho, kao da ih nešto čita iz tebe."
        "Poslednja reč je tvoje ime. Ne skačeš. Samo sediš."
        "Kad skineš slušalice, u sali je tiho, a na ekranu stoji: SLUŠALAC PRIHVAĆEN."
    else:
        "Disketa škripi. Fajl je kratak: dvanaest redova, svaki ima ulogu i godinu prijema. Dvanaesti red je prazan. Pored njega: „čeka se glas.“"
    jump expression sledeci

label K3:
    call udji("K3")
    asistent "To nije igra. Svaki pogrešan pokušaj čuje četvrti. Ko si ti i šta radiš na četvrtom?"
    "Gleda te dugo. Ne izgleda ljutito. Izgleda kao čovek koji je već jednom video ovaj trenutak."
    if razum_izgubljen() and renpy.random.random() < 0.5:
        "Gleda te dugo. Ne izgleda ljutito. Izgleda kao čovek koji je već jednom video ovaj trenutak."
    call odluka("K3")
    if _return == "A":
        "Pričaš mu o amfiteatru, o ritmu, o hodniku. Asistent ne prekida."
        asistent "Da. Čuješ ga. Sedi."
        "Naliva čaj iz termosa u čašu i pruža ti je."
        asistent "Nije otrovan. Znam da tako izgleda."
    elif _return == "B":
        asistent "Projekat. U ponedeljak popodne. Dobro."
        "Ne veruje ti. Ali ne zove nikoga. Samo prošapuće dok izlaziš:"
        asistent "Pazi gde staješ."
    else:
        "Izlaziš pre nego što završi rečenicu. Hodnik je prazan, ali ritam je i dalje iza tebe, kao korak koji te prati i ne žuri."
    jump expression sledeci

label K4:
    call udji("K4")
    asistent "Zvuk ne dolazi iz zgrade, kolega. Zgrada je samo ozvučna kutija. Pravi izvor je u šumi, preko bulevara. Mali betonski objekat, stari predajnik iz vremena kad se gradio fakultet."
    asistent "Šaljem im ‚dobro veče‘ svakog petka u pola jedanaest. Ne odgovaraju. Samo ritam."
    asistent "Imam disketu sa planom prilaza. I jednu traku sa prvim snimkom. Ne mogu oba da ti dam, a da sebi ne ostavim ništa."
    call odluka("K4")
    if _return == "A":
        "Asistent uzima kaput i bateriju za lampu."
        asistent "Ako nešto pođe naopako, ja sam bar svedok."
        "Traku ostavlja u fioci."
    else:
        "Asistent ostaje u sali."
        asistent "Neko mora da javi ako se ne vratiš."
        "Pruža ti traku kao da pruža nekome poslednju cigaretu."
    jump expression sledeci

label K5:
    call udji("K5")
    $ izraz = "strah"
    "Beton je hladan i mokar. Magla se uvlači kroz vrata kao da je pozivaš unutra."
    if razum_izgubljen() and renpy.random.random() < 0.6:
        "Beton je hladan i mokar. Magla se uvlači kroz vrata kao da je pozivaš unutra."
    if st["asistent"] or st["uzbuna"]:
        scene expression pozadina("cg predajnik") with dissolve
    if st["asistent"]:
        "Asistent drži lampu. Ruke mu se tresu."
        asistent "Rekao sam sebi da nikad neću doći ovde."
    if st["traka"]:
        "Kaseta u džepu teži kao da je od olova."
    if st["uzbuna"]:
        "Vrata su već otvorena. Na stolici pored pulta sedi Profesor, opušten, ruke na kolenima."
        profesor "Znao sam da ćete doći baš ovde."
    call odluka("K5")
    jump expression sledeci

################################################################################
## GRANA TUNEL
################################################################################

label T1:
    call udji("T1")
    domar "Student u podrumu. Dobro. Nisu ovo vrata za studente."
    domar "Ja ih otvaram dvaput godišnje. Jednom za popis, jednom za ono drugo. A ono drugo je danas."
    "Ne pita šta hoćeš. Gleda te kao čovek koji je već odgovorio u sebi."
    call odluka("T1")
    if _return == "A":
        "Domar dugo ne govori. Zatim se nasmeje, suvo, kao čovek koji se nasmejao pre nego što je smeo da zaplače."
        domar "Dvadeset godina ja to čujem i ne smem nikome da kažem. Nosim ključeve i ćutim. Idi dole. Ne diraj ono što svetli."
        "Otključava vrata."
        domar "Idem s tobom do raskrsnice. Dalje ne."
    elif _return == "B":
        $ izraz = "strah"
        "Prozor je mali i prlja ti rukave. Ispod njega je tama koja miriše na vlažan kamen. Skakućeš."
        "Iza tebe Domar viče nešto, ali glas se gubi u hodniku, kao da mu je neko stavio dlan preko usta."
    else:
        "Penješ se nazad. U holu je već mrak. Napolju je veče, hladno i vlažno. Bulevar bruji. Preko puta, iza reda lampi, šuma stoji ravno kao zid."
    jump expression sledeci

label T2:
    call udji("T2")
    "Odozgo se čuje promet. Automobile voze ljudi koji se vraćaju kući s posla. Ti stojiš ispod njih, ispod asfalta, ispod pogleda."
    domar "Levo je arhivski hodnik. Stari papiri, kopije onoga što je gore. Pravo su čuvari. Ne volim ih, ali neće te dirati. Desno je kanal. Kanal vodi do šume, suvlji je kad ga znaš."
    domar "Ja ostajem ovde. Ako nešto pođe naopako, vikni."
    call odluka("T2")
    if _return == "A":
        "Police se pružaju u mrak. Na jednoj leži kopija zapisnika sa sednice iz 1986. Sveska je ista kao ona iz arhive, samo vlažna."
        "„Izabrana: studentkinja treće godine. Zvuk je utihnuo na pet godina.“ Sledeća sednica: 4. novembar 1991."
        "Zatim hodnik vodi do gvozdenih vrata sa nekoliko brava, i ona ti se otvaraju sama."
    elif _return == "B":
        "Domar klima glavom."
        domar "Ako te zovu po imenu, ne odgovaraj."
    else:
        "Voda je ledena, ali Domar zna gde je plitko. Krećete se u koloni od betona do zemlje, pa do korenja."
        "Posle petnaest minuta Domar staje."
        domar "Evo. Šuma. Dalje ideš sam."
    jump expression sledeci

label T3:
    call udji("T3")
    if st["domar"]:
        "Domar je ostao na raskrsnici, ali i dalje osećaš kako te prati pogledom."
    if st["uzbuna"]:
        $ izraz = "strah"
        "Pad u hodnik traje kratko. Lutke se nisu pomerile. Ali sve tri gledaju u tebe."
    "Šapat se zaustavlja. Svaka lutka govori redom."
    cuvar1 "Izlaz je levo."
    cuvar2 "Čuvar tri govori istinu."
    cuvar3 "Tačno jedan od nas govori istinu."
    "Samo jedan od njih kaže istinu. Ostala dvojica lažu."
    call odluka("T3")
    if _return == "A":
        "Vrata se otvaraju bez zvuka. Čuvar 1 pomera glavu za jedan prst, kao klimanje. Na njegovom džepu vidiš ključ. Uzimaš ga."
        "Platneno lice ostaje bez izraza. Ali kad prolaziš, sve tri lutke okreću glave ka tebi, u isto vreme."
    else:
        $ izraz = "strah"
        scene black with Dissolve(0.8)
        "Vrata ne vode nigde. Hodnik se zatvara iza tebe, i za trenutak stojiš u potpunom mraku."
        "Tada čuješ sopstveno ime, izgovoreno tri puta, u tri različita glasa."
        "U podu se otvara pukotina, i izlaziš kroz kanal, mokrih nogu i bez daha."
    jump expression sledeci

label T4:
    call udji("T4")
    "Šuma ne šapuće, ne šuška, ne cvrči. Šuma čeka."
    if razum_izgubljen() and renpy.random.random() < 0.6:
        "Šuma ne šapuće, ne šuška, ne cvrči. Šuma čeka."
    "Svetlo između drveća se pomera. Ne ide ka tebi. Samo se pomera, kao neko ko nosi baklju i zna da ga gledaš."
    if st["kolega"]:
        scene expression pozadina("cg rub_sume") with dissolve
        kolega "Kako sam te našao... ne pitaj. Pratio sam te. Znao sam da nećeš da kažeš."
    call odluka("T4")
    if _return == "A":
        "Svetlo se sklanja kad mu se približiš, a onda opet zastane i čeka. Posle desetak minuta prestaje da trepće. Stojiš ispred brvnare, a svetlo se ugasilo."
    elif _return == "B":
        kolega "Tu sam. Ne mogu da obećam da ću ostati. Ali tu sam."
        "Hoda pored tebe, rame uz rame, i stalno proverava da li si još tu."
    else:
        "Sediš na peščanom nasipu pored staze i čekaš. Ritam se polako smiruje. Svetlo se više ne pojavljuje."
        "Posle sat vremena jedino je sigurno da ti nešto nije uspelo. A čekaš i dalje."
    jump expression sledeci

label T5:
    call udji("T5")
    $ izraz = "strah"
    "Vatra je mala, i toplo je samo u krugu. Izvan njega, hladno je kao da je već februar."
    if st["zapisnik"]:
        "Zapisnik ti je u džepu. Pisan je za ovo veče."
    if st["kljuc"]:
        "Ključ je teži nego što je bio."
    if st["kolega"]:
        "Kolega stoji pored tebe i ne gleda ni u koga."
    if st["domar"]:
        "Negde iza tebe, u šumi, čuješ Domara kako viče tvoje ime."
    scene expression pozadina("cg sumska_cistina") with dissolve
    profesor "Rado vidim da ste došli."
    if razum_izgubljen() and renpy.random.random() < 0.6:
        profesor "Rado vidim da ste došli."
    profesor "Stolica je prazna već dvadeset godina. Niko vam ne traži mnogo. Samo da sedite."
    if st["uzbuna"]:
        "Svi su okrenuti ka tebi. Čekali su te."
    call odluka("T5")
    jump expression sledeci

################################################################################
## ZAVRŠECI
################################################################################

label END_ODJEK:
    $ renpy.music.stop(channel="ambijent", fadeout=2.0)
    $ renpy.music.play("audio/ritam.ogg", channel="ritam", if_changed=True)
    $ renpy.music.set_volume(1.0, delay=2.0, channel="ritam")
    scene expression mesto() at mutno with fade_spor
    $ izraz = "strah"
    if ulaz == "P5E":
        "Prolaziš kroz krug kao kroz vrata. Nijedna glava se ne okreće. Stolica je prazna, ali ti već sediš na njoj."
    elif ulaz == "K2B":
        "Skidaš slušalice. Ekran piše: SLUŠALAC PRIHVAĆEN. U sali je tiho, ali ritam nastavlja iz tvoje glave."
    elif ulaz == "K5E":
        "Crveni prekidač je hladan. Pritisnut, spušta se tiho. Šuma oko predajnika počinje da diše u istom ritmu."
    elif ulaz == "T5E":
        "Odlaziš od vatre ka tami. Niko te ne zaustavlja. Profesor ti klima glavom, kao da je pitanje već postavljeno i odgovoreno."
    "Zvuk više nije ispred tebe. Unutra je. Zna tvoje korake, tvoj dah, tvoje ime. Ne zahteva ništa. Samo odgovara."
    glas "Prisutan."
    "Ne možeš da znaš da li je to izgovoreno tvojim glasom. Ni da li je neko drugi."
    ## Epilog
    scene expression "bg kraj_odjek" at mutno with fade_spor
    $ sat = "09:00"
    "Sutradan u devet Profesor diktira u amfiteatru. U zadnjem redu sedi [IME] i piše. Olovka ne ostavlja trag."
    if st["kolega"]:
        "Kolega prolazi pored klupe, zastaje i kaže: „Ej.“ Odgovora nema. Kolega ostaje još trenutak, pa odlazi dalje, sporo, kao da ga neko vuče za rukav."
    "U podne, sat u hodniku staje. Niko ne primećuje."
    call licna_scena("ODJEK")
    call kartica_datuma("ODJEK", "audio/kraj_odjek.ogg")
    return

label END_KVORUM:
    $ renpy.music.stop(channel="ambijent", fadeout=2.0)
    $ renpy.music.set_volume(0.3, delay=3.0, channel="ritam")
    scene expression mesto(sa_likovima=True) at toplo with fade_spor
    if ulaz == "P3B":
        "Izlaziš iza police. Profesor ti pruža ruku kao kolegi na konferenciji."
    elif ulaz == "P4A":
        "Probni sluh je prihvaćen. Služba ti već nosi ključ od amfiteatra."
    elif ulaz in ("P5C", "T5C"):
        "Ulaziš u krug. Mesto je toplo, kao da je neko tek ustao."
    elif ulaz == "K5C":
        "Javljaš se na mikrofon. Glas ti izlazi iz zvučnika, a ritam ga prihvata kao svoj."
    scene expression "cg kraj_kvorum" at toplo with fade_crno
    profesor "Hvala. Znao sam da ćete doći."
    profesor "Nije bolno. Samo ćete jednom izgovoriti ono što zgrada čeka da čuje."
    "Dvanaest glasova izgovara jednu reč, istovremeno, tiho. Prisutan. Tvoj je dvanaesti i poslednji."
    $ renpy.music.stop(channel="ritam", fadeout=6.0)
    "Zvuk stane. Prvi put u dvadeset godina, zgrada je tiha."
    ## Epilog
    scene expression "cg amfiteatar" with fade_spor
    $ sat = "09:00"
    $ izraz = "neutral"
    $ renpy.music.play("audio/amb_amfiteatar.ogg", channel="ambijent", fadein=2.0)
    "Ujutru je fakultet isti kao uvek. Predavanje, kafa iz automata, skripte. [IME] sedi u zadnjem redu i ne čuje ništa. Ništa više."
    if st["kolega"]:
        "Kolega pita: „Gde si [BIO] sinoć? Tražio sam te.“ [IME] odgovara: „Bilo je ljudi.“ Kolega klima glavom i ne pita dalje, jer vidi da je to dovoljno."
    "Pet godina kasnije, na predavanju, jedan student podiže glavu."
    call licna_scena("KVORUM")
    call kartica_datuma("KVORUM", "audio/kraj_kvorum.ogg")
    return

label END_EHO:
    $ renpy.music.stop(channel="ambijent", fadeout=2.0)
    scene expression mesto() at tamno with fade_spor
    if ulaz == "P5B":
        "Čitaš redom, naglas, jednu po jednu ulogu: Profesor. Docent. Asistent. Svaka se glava trzne kao da je neko pozvao imenom, a ne titulom."
        "Pošto prozivaš funkcije, a ne ljude, nijedna se ne odaziva."
        "Kad stigneš do dvanaestog reda, praznog, Kolega prelazi preko podijuma i seda na prazno mesto. Ne govori ništa. Krug više nema kvorum."
    elif ulaz == "K5B":
        "Asistent i ti zajedno vadite osigurač. Pult se gasi red po red, kao da neko zatvara oči. Antena u magli stoji još trenutak, pa se ugasi i ona."
    elif ulaz == "T5B":
        "Prilaziš vratima brvnare sa ključem. Brava je stara i napreže se. Kad ključ okreneš, vatra ispred se skuplja u sebe i nestaje."
    if st["domar"]:
        domar "Ja ću čuvati ključ. Ne pitaj me gde."
    scene expression "bg kraj_eho" with fade_crno
    $ renpy.music.stop(channel="ritam")
    "Zvuk se prekida usred takta. Ostaje samo dah, jedan, daleko."
    "Onda ni on."
    ## Epilog
    scene expression "bg hodnik plavo" with fade_spor
    $ sat = "09:00"
    $ izraz = "neutral"
    "Ujutru niko ne zna šta se desilo. Profesor drži predavanje, ništa se na njegovom licu ne menja."
    "Mesecima kasnije [IME] diplomira. U zgradi je potpuna tišina. Samo ponekad, kad prođe praznim hodnikom, čuje kako zid ponavlja poslednju izgovorenu rečenicu, malo kasnije nego što je izgovorena. [IME] ne odgovara."
    if st["kolega"]:
        "Kolega ne pita ništa. Samo donosi dva čaja."
    call licna_scena("EHO")
    call kartica_datuma("EHO", "audio/kraj_eho.ogg")
    return

label END_ISTINA:
    $ renpy.music.stop(channel="ambijent", fadeout=2.0)
    $ renpy.music.set_volume(1.0, delay=1.0, channel="ritam")
    scene expression mesto() at jako_svetlo with fade_spor
    if ulaz == "P5A":
        "Čitaš Zapisnik naglas, od prve do poslednje rečenice. Dvanaest glava se okreće ka tebi. Profesor se ne miče."
        profesor "Čitajte do kraja."
        "Čitaš: „Sledeća sednica: 4. novembar 1996.“"
    elif ulaz == "K5A":
        "Kaseta ulazi u predajnik sa tihim klikom. Crvena lampica pali se i ostaje upaljena. Kroz prozor vidiš kako se antena u magli zatrese."
    elif ulaz == "T5A":
        if st["zapisnik"]:
            "Pružaš Profesoru Zapisnik i čitaš iz njega."
        else:
            "Stojiš uz Kolegu i govoriš naglas ono što se desilo. Kolega klima glavom svaki put kad izgovoriš nešto istinito."
    scene expression "bg kraj_istina" at jako_svetlo with fade_crno
    "Istina ne zaustavlja zvuk. Samo ga čini javnim."
    "Te noći u celom gradu psi prestaju da laju u isto vreme."
    ## Epilog
    $ renpy.music.set_volume(0.0, delay=4.0, channel="ritam")
    scene expression "cg kraj_istina" with fade_spor
    $ sat = "09:00"
    $ izraz = "neutral"
    "U utorak ujutru [IME] dobija poziv od dekana. Dekan ispituje, beleži, pita još jednom. U sredu Profesor odlazi u penziju. Fakultet menja ključeve na svim vratima podruma."
    if st["kolega"]:
        "Kolega čeka ispred zgrade sa dva papirna čaja."
        kolega "Dvadeset godina, a niko nije pitao. Mi smo pitali."
    "U petak, [IME] otvara Zapisnik, da ga vrati u arhivu. Dvanaesti red više nije prazan. Piše: [IME]."
    call licna_scena("ISTINA")
    call kartica_datuma("ISTINA", "audio/kraj_istina.ogg")
    return

label END_TISINA:
    $ renpy.music.play("audio/amb_ulica.ogg", channel="ambijent", fadein=2.0)
    $ renpy.music.set_volume(0.15, delay=3.0, channel="ritam")
    scene expression "bg fon_noc" with fade_spor
    if ulaz in ("P3C", "K3C"):
        "Ne trčiš, nego hodaš brzo, kao neko ko ne želi da bude primećen."
    elif ulaz in ("P5D", "K5D", "T5D"):
        "Okrećeš se i odlaziš. Niko te ne zove."
    elif ulaz == "T4C":
        "Pred zoru ustaješ i vraćaš se bulevarom do prve stanice."
    "Svet izvan zgrade je pun drugih vesti. U trafici neko prodaje novine na čijim naslovnicama su druge, veće stvari."
    "Kod kuće, uveče, sedaš na krevet i ne pališ svetlo. Ne govoriš nikome ništa. Imaš osećaj da su negde ostala otvorena vrata, ali ne znaš ni kuda ni koja."
    ## Epilog
    scene expression "bg kraj_tisina" with fade_spor
    $ izraz = "neutral"
    "Sutradan zgrada izgleda kao uvek. Profesor drži predavanje. U sredu je jedna klupa prazna. U četvrtak još jedna. Niko ne pita."
    if st["kolega"]:
        "Kolega pita: „Šta je bilo sinoć?“ [IME] odgovara: „Ništa.“ Kolega klima glavom kao neko ko je poslednji put ponudio nešto."
    "Svake noći u isto vreme, na prozoru, dugo, kratko, kratko, dugo. [IME] ne odgovara. To je sve što se traži: da ne odgovaraš."
    call licna_scena("TIŠINA")
    call kartica_datuma("TIŠINA", "audio/kraj_tisina.ogg")
    return

## Mesto za ličnu scenu svakog od petoro likova (još nije napisana).
## Primer: if igrac == "marija" and kraj == "ISTINA": "..."
label licna_scena(kraj):
    return
