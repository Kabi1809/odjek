## ODJEK - tekst igre. Izvor teksta: tekst/scenario_novi.txt (nova verzija), izvor logike:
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
    ## Ako je igra već jednom završena, zna da si se vratio.
    if persistent.krajevi:
        $ renpy.pause(1.0, hard=True)
        show expression Text("Opet ti.", style="odjek_mono", size=40, color="#8e8a7c") as opet at pojava(0.5, 1.5)
        play sound "audio/ritam_jednom.ogg"
        $ renpy.pause(2.5)
        hide opet with Dissolve(1.5)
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
    show expression Text(IME + ". Četvrta godina. Ponedeljak popodne.", style="odjek_naracija", size=40) as potvrda at pojava(0.5, 1.5)
    pause 3.0
    hide potvrda with Dissolve(1.0)
    show screen hud
    jump scena_0

################################################################################
## SCENA 0 - Ulaz u zgradu (13:40)
################################################################################

label scena_0:
    call udji("0")
    "Ponedeljak je, dvadeset do dva. U holu fakulteta miriše na mokre kapute i na kafu iz automata koji radi samo kad hoće."
    "Ti si [IME] i studiraš četvrtu godinu. Znaš ovu zgradu napamet: koja vrata škripe, koji sprat nema grejanje, u kom uglu se ne čuje zvono."
    "Danas je dvadeset godina od osnivanja fakulteta. Na oglasnoj tabli visi plakat sa fotografijom prve generacije. Niko ga ne gleda."
    kolega "Ej, pa ti si. Mislio sam da ćeš i ovo da propustiš."
    kolega "Automat opet ne radi. Treba ga udariti sa leve strane. Tako je Domar rekao."
    "Kolega udara automat dlanom. Čaša pada, i kafa je prelila do pola."
    kolega "Vidi, čak i radi kad ga se ne bojiš. Ma, Domar inače kaže da zgrada ume da šumi kad zahladi. Cevi, kaže. Ja mu ne verujem, ali ga ni ne pitam dalje."
    "Zastajete kod plakata. Dvanaest ljudi stoji ispred drvene kuće u šumi. Na krovu je antena, viša od drveća. Ispod fotografije piše: Radio-klub FON, osnivači, 1971."
    kolega "To ti je ona brvnara preko bulevara, u šumi. Radio-klub. Domar kaže da tamo niko ne ide, sem njih, jednom u pet godina. Kaže to kao da je šala."
    "Dvanaest lica gleda pravo u fotoaparat. Jedno lice, najmlađe, okrenuto je malo u stranu, kao da ga je nešto pozvalo."
    kolega "Hajdemo. Profesor ne voli kad neko uđe posle njega. A danas nešto nije kao obično. Gleda kroz nas kad nas pozdravlja."
    "Ulazite zajedno u amfiteatar."
    jump D1

################################################################################
## Prolog - D1 Amfiteatar (14:05)
################################################################################

label D1:
    call udji("D1")
    profesor "Dakle, kolege, organizacija nije hijerarhija. Organizacija je dogovor o tome ko koga sluša. Zapišite. Ko koga sluša."
    "Pišeš. Ili bar počinješ da pišeš."
    "Negde ispod poda nešto tiho kuca. Možda cevi, ova zgrada je stara. Ali kucanje ima ritam, kao da neko zove. Dugo, kratko, kratko, dugo."
    "Čekaš da neko podigne glavu. Niko ne podiže. Olovke idu dalje."
    kolega "Šta ti je? Piši, za pet minuta diktira formulu."
    "Zvuk se vraća. Dugo, kratko, kratko, dugo. Drvo klupe ispod tvojih stopala jedva primetno vibrira, kao da neko dole broji."
    $ izraz = "strah"
    "Profesor prestaje da govori. Gleda pravo u tebe, samo na trenutak, a onda nastavlja kao da je pogled bio deo rečenice."
    call odluka("D1")
    if _return == "A":
        "Spuštaš olovku. Podižeš torbu tiho, kao da ti je neko rekao da te niko ne sme primetiti. Profesor ne zaustavlja predavanje."
        "Dok prolaziš pored katedre, čuješ ga kako kaže, tako tiho da samo ti možeš da čuješ:"
        profesor "Evo i vas."
    else:
        "Cela sala se okreće. Profesor ostaje miran."
        profesor "Šta to?"
        ti "Zvuk. Ispod poda."
        kolega "Ja ne čujem ništa."
        profesor "Ako vam je potreban vazduh, izađite. Niko neće zameriti."
        "Kolega ustaje sa tobom."
        kolega "Ne čujem ništa i ne verujem ti. Ali neću da sedim ovde dok ceo amfiteatar gleda u mene kao što gleda u tebe."
    $ izraz = "neutral"
    jump expression sledeci

################################################################################
## D2 Hodnik prvog sprata (14:12)
################################################################################

label D2:
    call udji("D2")
    "Hodnik je prazan. Pod ti odjekuje pod nogama čak i kad stojiš."
    "Zvuk više nije samo ispod. Dolazi iz zidova, iz poda, iz tavanice. Kad podigneš glavu, vidiš debeo crni kabl uz plafon. Ide od računarske sale, preko celog hodnika, i nestaje dole, niz stepenice u podrum. Zvuk ide sa njim."
    if st["kolega"]:
        kolega "Dobro. Idemo. Ali biraj ti. Ja ne znam šta tražimo."
        kolega "Čuo sam sebe kako kažem ‚idemo‘. To nije bio moj plan."
    else:
        "Niko nije s tobom. Hodnik ti to ne zamera."
    "Sa leve strane čuješ pisaću mašinu i tih radio. Sa desne bruji ventilator i miriše na toplu plastiku. Odozdo duva hladan vazduh koji miriše na vlažan beton."
    "Ovo je trenutak u kome bi razuman čovek otišao kući. Ti znaš da nećeš. Znaš i da će se, kad izabereš, ostala vrata iza tebe zatvoriti."
    call odluka("D2")
    if _return == "A":
        "Pisaća mašina prestaje čim kreneš prema vratima. Kao da te je čula."
    elif _return == "B":
        "Metalna vrata su hladna na dodir i pomalo vlažna. Kabl iznad njih ulazi u zid kroz rupu zapušenu krpom. Iza vrata neko pretura po kutijama sa papirima."
    else:
        "Ništa ne kažeš. Pratiš kabl niz stepenice. Hladan vazduh ti ide uz noge dok silaziš, i svaka stepenica je malo niža nego što bi trebalo."
    jump expression sledeci

################################################################################
## GRANA PAPIR
################################################################################

label P1:
    call udji("P1")
    if st["kolega"]:
        kolega "Ja ću ovde da sačekam. Službenica me ne voli otkad sam joj prosuo kafu na indeks."
        "Seda na klupu u hodniku."
    "Roletna za prijem je već spuštena, ali Službenica još sedi i slaže kartone. Pored nje radio govori nešto o ratu, tihim, ravnim glasom."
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
        sluzbenica "Pre pet godina, baš ovog dana, jedna devojka sa treće godine stajala je tu gde ti stojiš. Imala je oči kao tvoje. Pitala me je da li i ja čujem. Rekla sam joj da su to cevi."
        sluzbenica "Posle toga je sve ređe dolazila. Sve manje je govorila. Jutros sam joj zaključila dosije. Nju tada nisam slušala. Tebe neću ni da ispitujem."
        sluzbenica "Evo ti ključ od arhive, soba dvadeset jedan. Tamo Radio-klub drži svoje papire. I nemoj Profesoru da kažeš za ovaj razgovor."
    elif _return == "B":
        "Čekaš da se okrene prema radiju. Fioka ne škripi. Na privesku piše: ARHIVA 21, RADIO-KLUB. Ključ je hladan i težak."
        $ izraz = "strah"
        "Kad podigneš pogled, ona te gleda kroz staklo. Ne kaže ništa. Podiže slušalicu telefona i okreće tri broja."
    else:
        sluzbenica "Za Profesora? Gore je, soba trista dvanaest. Ljubazan je. To ti je ono što treba da te brine."
        "Ne smeje se."
    jump expression sledeci

label P2:
    call udji("P2")
    if st["kolega"]:
        "Kolega drži vrata da se ne zalupe. Gleda u police kao da će se nešto pomeriti."
    sluzbenica "Klub se sastaje svakih pet godina i posle svakog sastanka donesu mi svesku da je zaključam. Ja ne znam šta piše u njima. Nikad nisam pitala."
    "Kvaka na ormaru je hladna. Četiri fioke, četiri godine: 1971, 1976, 1981, 1986."
    call odluka("P2")
    if _return == "A":
        "Fioka se otvara bez otpora. Unutra je sveska u platnenim koricama. Na prvoj strani, rukom:"
        "„Radio-klub. Zapisnik sa sednice, 5. novembar 1986, 00:00, Dom kluba. Prisutni: jedanaest članova i glas. Glas: studentkinja treće godine. Glas dat u ponoć. Zvuk je utihnuo na pet godina. Sledeća sednica: 5. novembar 1991, 00:00, Dom kluba.“"
        "Na margini, sitno, olovkom: „-..- = glas. Kuca dok neko ne odgovori.“ Crta, tačka, tačka, crta. Dugo, kratko, kratko, dugo."
        "Čitaš dva puta. Sledeća sednica je noćas, u ponoć. A Dom kluba je ona brvnara sa plakata."
    elif _return == "B":
        "Fioka se zaglavljuje. Udaraš šakom. Iz zida se vraća isti udarac, ali sa zakašnjenjem, kao da ti neko sa druge strane odgovara."
        "Fioka popušta. Unutra je sveska iz 1981, ali je vlažna i stranice su slepljene. Kad pokušaš da ih razdvojiš, papir ti se raspada u prstima."
        "Ostaje samo korica, sa urezanim krstićem. Službenica gleda u prašinu na podu i ništa ne kaže. Fioku 1986 zaključava pre nego što stigneš da je otvoriš."
        sluzbenica "Dosta. Ako baš hoćeš da znaš, pitaj onoga ko ih piše. Trista dvanaest."
        if razum_izgubljen():
            "Neonka je prestala da zuji. Samo za trenutak. Dovoljno da čuješ sebe kako dišeš u istom ritmu."
    else:
        sluzbenica "Kad već pitaš, neću te zaustavljati. Gore je. Trista dvanaest. Ali ono što je u ovim fiokama, on je pisao."
    jump expression sledeci

label P3:
    $ _odakle = ulaz
    call udji("P3")
    $ izraz = "strah"
    if _odakle == "P1B":
        "Satima čekaš na stepeništu da se hodnik isprazni. Kad padne mrak, otključavaš sobu dvadeset jedan i zaključavaš vrata za sobom. U fioci sa godinom 1986 leži sveska. Tek što je otvaraš, čuješ ključ u bravi. Vraćaš je u fioku pre nego što se vrata otvore."
    else:
        "Profesor te vodi do arhive tihim korakom, kao da te prati kući. Otključava vrata ključem iz svoje fioke."
        scene expression pozadina("cg arhiva_nocu") with dissolve
        profesor "Ono što ste tražili je ovde. Kad već volite da čitate tuđe fioke, imaćete vremena. Vratiću se kad padne mrak."
        scene expression pozadina("bg arhiva_nocu") with dissolve
        "Izlazi i zaključava vrata spolja. Kvaka se ne pomera. Prozor je zatvoren rešetkom. Prolazi sat. Pa još jedan. Kad se ključ ponovo okrene u bravi, napolju je mrak."
    scene expression pozadina("cg arhiva_nocu") with dissolve
    profesor "Ne trudite se da se sakrijete. Zgrada je stara. Svaki korak se čuje."
    if _odakle == "P1B":
        profesor "Službenica mi je javila. A i bez nje bih znao. Nisam žurio. Znao sam da ćete doći baš ovde."
    profesor "Niste prvi i nećete biti poslednji. Samo želim da razgovaramo."
    call odluka("P3")
    if _return == "A":
        scene expression pozadina("bg arhiva_nocu") with dissolve
        "Ne pomeraš se i ne kažeš ništa. Profesor ne čeka odgovor. Otvara fioku 1986 kao da je njegova i čita naglas, tiho:"
        profesor "Prisutni: jedanaest i glas."
        "Podiže pogled sa sveske. Ovo više ne čita."
        profesor "Ove godine opet jedanaest. A stolica glasa je prazna od jutros."
        "Zatvara svesku i tapka je dva puta, kao da je smiruje."
        profesor "Večeras ćemo je popuniti. U ponoć, u Domu. Sada znate i vi. Lakše je kad se zna."
        "Svesku nosi sa sobom. Vrata ostavlja otvorena."
    elif _return == "B":
        "Staješ pred njega i pitaš ga pravo: šta se dešava u ponoć? Profesor se ne iznenađuje."
        profesor "Rado vidim da ste hrabri. To će nam trebati."
        profesor "U ponoć, u Domu kluba, preko bulevara. Dođite i videćete sve. Neću vas zadržavati, ni ovde ni tamo."
        "Otključava vrata i pušta te da prođeš prvi, kao da je sve već dogovoreno."
    else:
        "Ne trčiš, nego hodaš brzo, kao neko ko ne želi da ga primete. Iza tebe Profesor ne zove. Čuješ samo kako zatvara fioku i kako sveska pada nazad na svoje mesto."
    jump expression sledeci

label P4:
    call udji("P4")
    if razum_izgubljen():
        call ritam(0.5)
    if st["kolega"]:
        "Profesor zamoli Kolegu da sačeka u hodniku. Kaže to tako ljubazno da Kolega izlazi pre nego što shvati da je mogao da odbije."
    profesor "Uđite. Vrata ne škripe, ja sam ih podmazao. Ljudi ne vole da uđu negde gde vrata škripe."
    profesor "Sedite. Kafu? Mogu da donesem. Ovde, na ovom fakultetu, svako ko čuje nešto baš na dan osnivanja dođe kod mene. Nije vas mnogo. U proseku jedan na pet godina."
    profesor "Mi to zovemo probni sluh. Niste bolesni. Ne umišljate. Samo ste jedan od retkih koji čuju ono što zgrada već dvadeset godina govori."
    "Pogleda kroz prozor, ka anteni iznad šume."
    profesor "Radio-klub, mi stari ga tako zovemo, pazi da zgrada ostane tiha. Ne traži se mnogo. Jedan glas. Jedno veče. Pet godina mira za sve ostale."
    "Govori mirno i tiho, kao čovek koji čita dobru knjigu naglas. Na stolu ispred njega leži otvoren imenik, a pored njega u čaši jedanaest sivih olovaka i mesto za još jednu."
    call odluka("P4")
    if _return == "A":
        profesor "Dobro. To je mudro. Ne morate ništa da nosite. U pola dvanaest čekam vas u holu, pa idemo zajedno."
        "Ne pitaš ga na šta zapravo pristaješ. On ne kaže."
    elif _return == "B":
        "Profesor ne insistira. Pruža ti presavijen list."
        profesor "Ako se predomislite, ponoć. Dom kluba, preko bulevara, videli ste ga na plakatu. Ne treba vam kaput, toplo je kad se okupimo."
        "Na listu je spisak članova Radio-kluba: jedanaest redova, uloga i godina. Dvanaesti red je odvojen crtom. Glas. Prazan."
        "Ispod, Profesorovim rukopisom: „Prozivka samo jednom. Na dvanaesti red odgovara onaj ko sedi na dvanaestoj stolici. Ako ćuti, sednica ne važi do sledeće.“"
    else:
        "Profesor izlazi. U gornjoj fioci pronalaziš ključ od arhive i staru fotografiju prve generacije. Isti onaj kadar sa plakata, samo što je ovde najmlađe lice iseckano makazama. Dok gledaš u rupu na mestu lica, ritam ti se uvlači u uši i ne izlazi."
        $ izraz = "strah"
        "Čuješ korake. Kafa nije trajala dugo. Profesor ulazi, ne pita ništa."
        profesor "Vidim da ste već našli ono što ste tražili. Hajdemo, pokazaću vam ostalo."
    jump expression sledeci

label P5:
    call udji("P5")
    $ izraz = "strah"
    "Ostatak dana prolazi kao da ga neko drugi živi. U pola dvanaest prelaziš bulevar i ulaziš u šumu. Put nalaziš bez lampe. Antena se vidi iznad drveća, a vrata brvnare su otključana."
    if st["kolega"]:
        "Kolega ide sa tobom. Čekao te je ceo dan ispred zgrade. Ne pita ništa, samo nosi lampu."
    "Unutra je toplije nego što bi trebalo. Sobu znaš sa fotografije, samo spolja. Iznutra deluje veća."
    "U podu, kod zida, otvoren je gvozdeni poklopac. Odozdo dolazi hladan vazduh i ritam."
    if razum_izgubljen() and renpy.random.random() < 0.6:
        "Unutra je toplije nego što bi trebalo. Sobu znaš sa fotografije, samo spolja. Iznutra deluje veća."
    if st["zapisnik"]:
        "Zapisnik ti peče džep."
    if st["spisak"]:
        "Spisak je presavijen u tvojoj ruci. Dvanaesti red ostaje prazan."
    scene expression pozadina("cg brvnara") with dissolve
    "Dvanaest stolica u krugu. Na deset sede ljudi u tamnim kaputima. Jedanaesta je Profesorova, ali on stoji, jer vodi prozivku. Dvanaesta je prazna."
    profesor "Rado vidim da ste došli."
    profesor "Ne brinite. Niko neće ništa da vam učini. Samo ćete da sedite i da odgovorite kad vas prozovu."
    if st["uzbuna"]:
        "Svi se okreću istovremeno. Znaju da si ovde. Znaju još od popodneva."
    "Niko iz kruga ne ustaje. Krug je seo, a po pravilu iz sedamdeset prve, od trenutka kad se sedne pa do kraja prozivke, niko ne napušta stolicu i niko ne govori van prozivke. Govori samo onaj ko je vodi, a ni on nikoga ne dira. Kvorum, kaže, nikoga ne tera."
    call odluka("P5")
    jump expression sledeci

################################################################################
## GRANA KOD
################################################################################

label K1:
    call udji("K1")
    if st["kolega"]:
        "Kolega seda za treći terminal, pali ga i pravi se da radi vežbu. Kuca sporo, jednim prstom."
    asistent "Ne diraj četvrti. Taj ne voli kad ga neko budi."
    asistent "Čekaj, ti si četvrta godina. Nije ti ovo prvi put ovde. Ali ovaj terminal nije za nastavu. On ne ide u računski centar. On ide preko bulevara."
    "Uzima termos i izlazi na hodnik. Vrata ostavlja odškrinuta."
    "Na ekranu piše: VEZA RK-71. NEPOZNAT KORISNIK. UNESI SIGNAL. Pored tastature stoji drvena kutija sa dva dugmeta, jednim dužim i jednim kraćim. Na poklopcu je nalepnica: Radio-klub."
    "Signal već znaš. Dugo, kratko, kratko, dugo. Isti je kao onaj iz amfiteatra i iz hodnika."
    call odluka("K1")
    if _return == "A":
        "Prsti idu sami. Duže dugme, dva puta kraće, pa opet duže. Terminal škljocne, kao da se nešto pomerilo iza zida."
        "Na ekranu, preko celog ekrana, zeleno slovo X. Pa ispod njega: -..- = GLAS? ČEKA SE ODGOVOR."
        "Pa: VEZA RK-71 OTVORENA. ZAPIS 04.11.1971–04.11.1991. SLEDEĆA SEDNICA: 05.11.1991, 00:00. UČITAVANJE."
    elif _return == "B":
        $ izraz = "strah"
        "Kucaš brzo, bez misli. Svaki pogrešan pokušaj vraća se kao zvuk iz zida, malo kasnije i malo glasnije."
        "Na trećem pokušaju zid ti odgovara u istom ritmu. Negde preko bulevara, na drugom kraju kabla, pali se lampica. Vrata sale se otvaraju do kraja."
    else:
        "Asistent se vraća sa hodnika i odlaže termos. Dugo ne govori."
        asistent "Ako me pitaš kako da otvoriš četvrti, ne otvaraš ga ti. On otvori tebe."
        asistent "Čujem ga i ja. Pet godina, od dana kad sam rekao ne. Tiho, sve do jutros. Nikome ne govorim, poslali bi me lekaru. Dođi, pokazaću ti nešto."
    jump expression sledeci

label K2:
    call udji("K2")
    "Na ekranu je zapis dug dvadeset godina. Talas teče bez prekida, tih kao disanje. Samo na četiri mesta, razmaknuta tačno pet godina, naraste do kucanja, pa se prekine, i u toj tišini neko izgovori jednu reč. Četiri puta drugi glas."
    "U susednom fajlu stoji lista: CLANOVI.TXT. Dvanaest redova."
    call odluka("K2")
    if _return == "A":
        "Kaseta se okreće u magnetofonu. Ekran pokazuje procenat. Kad stigne do sto, slušalice kratko škljocnu."
        "Na kaseti je sada dvadeset godina zvuka, četiri izgovorene reči i glasovi ljudi koji su ih prozvali. Kaseta je tvoja."
    elif _return == "B":
        $ izraz = "strah"
        "Stavljaš slušalice. Prva dva minuta je samo ritam. Pa disanje. Pa reči, tiho, kao da ih nešto čita iz tebe."
        "Poslednja reč je tvoje ime. Ne skačeš. Samo sediš."
        "Kad skineš slušalice, u sali je tiho, a na ekranu stoji: SLUŠALAC PRIHVAĆEN."
    else:
        "Računar dugo učitava. Fajl je kratak: jedanaest redova sa ulogom i godinom, i dvanaesti, odvojen crtom, sa naslovom GLAS."
        "U njemu četiri godine, svaka sa kratkim opisom: student prve generacije, 1971. Student druge godine, 1976. Studentkinja prve godine, 1981. Studentkinja treće godine, 1986. Sva četiri opisa su precrtana. Pored 1991. nema ništa. Samo: „čeka se glas.“"
    jump expression sledeci

label K3:
    call udji("K3")
    "Asistent stoji u vratima, sa termosom u ruci. Čuo je zid."
    asistent "Ovo nije igra. Svaki pogrešan unos stiže do njih, preko kabla. Sad znaju da je neko seo za četvrti terminal."
    if st["kolega"]:
        kolega "Ja sam samo kucao vežbu. Stvarno."
        "Asistent ga i ne pogleda."
    "Gleda te dugo. Ne izgleda ljutito. Izgleda kao čovek koji je ovaj trenutak već jednom proživeo, sa druge strane."
    if razum_izgubljen() and renpy.random.random() < 0.5:
        "Gleda te dugo. Ne izgleda ljutito. Izgleda kao čovek koji je ovaj trenutak već jednom proživeo, sa druge strane."
    call odluka("K3")
    if _return == "A":
        "Pričaš mu o amfiteatru, o ritmu, o hodniku. Asistent ne prekida."
        asistent "Da. Čuješ ga. Sedi."
        "Naliva čaj iz termosa u čašu i pruža ti je."
        asistent "Nije otrovan. Znam da tako izgleda."
    elif _return == "B":
        asistent "Projekat. U ponedeljak popodne. Dobro."
        "Ne veruje ti. Ali ne zove nikoga. Dok izlaziš, samo kaže:"
        asistent "Ako ideš tamo gde mislim, idi posle jedanaest, kad Domar ode iz šume. I pazi gde staješ."
    else:
        "Izlaziš pre nego što završi rečenicu. Hodnik je prazan, ali ritam je i dalje iza tebe, kao korak koji te prati i ne žuri."
    jump expression sledeci

label K4:
    call udji("K4")
    asistent "Zvuk ne dolazi iz zgrade. Zgrada je samo ozvučena kutija. Ovaj kabl ide kroz tunel ispod bulevara, do brvnare Radio-kluba. Tamo je stari predajnik iz sedamdeset prve. On ga hvata i šalje ovamo."
    asistent "Pre pet godina Profesor je pozvao mene. Da budem glas. Rekao sam ne. Umesto mene je sela jedna devojka sa treće godine. Jutros je ponovo počeo da kuca glasno. To se dešava samo kad se glas potroši. Znači da nje više nema. Večeras u ponoć traže novi glas."
    asistent "Od tada im svakog petka u pola jedanaest pošaljem ‚dobro veče‘. Ne odgovaraju. Samo ritam."
    asistent "Imam mapu brvnare i jednu kasetu, presnimljenu sa četvrtog terminala: svih dvadeset godina. Ne mogu oba da ti dam, a da sebi ne ostavim ništa."
    asistent "Zato biraj. Ili idem s tobom, sa mapom, i znam kako se taj predajnik gasi. Ili nosiš kasetu, bez mene, a ja ostajem ovde."
    call odluka("K4")
    if _return == "A":
        "Asistent uzima kaput i bateriju za lampu."
        asistent "Posle jedanaest. Dotad je tamo Domar. Ako nešto pođe naopako, bar ću biti svedok. Ovog puta."
        "Mapu stavlja u unutrašnji džep. Kasetu ostavlja u fioci i zaključava je."
    else:
        "Asistent ostaje u sali."
        asistent "Neko mora da javi ako se ne vratiš."
        "Pruža ti kasetu kao što se nekome pruža poslednja cigareta."
        "Kad izađeš iz sale, ritam ide uz tebe, korak po korak. Bez Asistenta, nema ko da ga nadglasa."
    jump expression sledeci

label K5:
    call udji("K5")
    $ izraz = "strah"
    "Satima čekaš da padne noć. Sednica je u ponoć. U jedanaest prelaziš bulevar. Put znaš sa plakata u holu: antena se vidi iznad drveća."
    if st["kolega"]:
        "Kolega je ceo dan sedeo za trećim terminalom i nije hteo da ode bez tebe. Sada ide pored tebe, sa lampom."
    if st["asistent"]:
        "Po Asistentovoj mapi obilazite brvnaru i ulazite na zadnja vrata."
    else:
        "Brvnaru obilaziš u mraku. Na zadnjem zidu, kroz mali prozor, trepće crvena lampica nekog uređaja. Vrata pored prozora su otključana."
    "Ulaziš. Radio-soba je hladna. Iz glavne sobe dopire toplota i tihi glasovi, kao kad se ljudi okupljaju pre nego što počne."
    if razum_izgubljen() and renpy.random.random() < 0.6:
        "Radio-soba je hladna. Iz glavne sobe dopire toplota i tihi glasovi, kao kad se ljudi okupljaju pre nego što počne."
    if st["asistent"] or st["uzbuna"]:
        scene expression pozadina("cg radio_soba") with dissolve
    if st["kolega"]:
        "Kolega stoji uz vrata i gleda u krug stolica. Šapne:"
        kolega "Ovo su oni sa plakata. Dvadeset godina stariji, ali isti. I svi gledaju u praznu stolicu."
    if st["asistent"]:
        "Asistent drži lampu. Ruke mu se tresu."
        asistent "Rekao sam sebi da nikad neću doći ovde."
        "Mapa je bila tačna. Iz glavne sobe vas niko nije video."
    if st["traka"]:
        "Kaseta u džepu teži kao da je od olova."
    if st["spisak"]:
        "Odštampan spisak ti je u džepu. Mikrofon na pultu je uključen u predajnik."
    if st["uzbuna"]:
        "Lampica na pultu svetli još od popodneva. Na stolici pored pulta sedi Profesor, opušten, ruke na kolenima."
        profesor "Znao sam da ćete doći baš ovde. Vi ste zvonili na naša vrata."
        profesor "Krug može da me sačeka. Prozivka ne počinje bez mene."
    "Iz glavne sobe niko ne izlazi. Krug je već seo, a od tada do kraja prozivke niko iz kruga ne napušta stolicu."
    call odluka("K5")
    jump expression sledeci

################################################################################
## GRANA TUNEL
################################################################################

label T1:
    call udji("T1")
    domar "Četvrta godina u podrumu. Dobro. Nisu ovo vrata za studente."
    if st["kolega"]:
        domar "I to dvoje. Lepo."
    domar "Ja ih otvaram jednom godišnje, za popis. I jednom u pet godina, za ono drugo: prođem tunelom do njihove kuće i podignem im poklopac. Oni dolaze spolja, na glavna vrata. Ono drugo je večeras."
    "Ne pita šta hoćeš. Gleda te kao čovek koji je već odgovorio u sebi."
    call odluka("T1")
    if _return == "A":
        "Domar dugo ne govori. Zatim se nasmeje, suvo, kao čovek koji se nasmejao pre nego što je smeo da zaplače."
        domar "Dvadeset godina to čujem. Od prvog dana. Tiho, kao kad neko diše iza zida. Glasno samo kad mu dođe vreme. I mene su zvali, sedamdeset prve. Rekao sam ne, i od tada nosim ključeve i ćutim."
        domar "Vidiš ovaj krstić na vratima? To je njihov znak. Dugo, kratko, kratko, dugo. Tako su glasali. Kad kuca, neko treba da odgovori. Ja dvadeset godina ne odgovaram."
        domar "Ovaj tunel nosi kabl do brvnare Radio-kluba. Ispod brvnare je otvor u zemlji, a u podu iznad njega gvozdeni poklopac. Kroz procep prolazi kabl, pa se poklopac nikad ne zatvara do kraja. Kad bi se spustio preko kabla i zaključao, ništa ne bi izlazilo."
        domar "Ključ od te brave imam ja. Dvadeset godina se nisam usudio. Idi dole. Ne diraj ono što svetli. Idem s tobom do raskrsnice. Dalje ne."
    elif _return == "B":
        $ izraz = "strah"
        "Prozor je mali i prlja ti rukave. Ispod njega je tama koja miriše na vlažan kamen. Skakućeš."
        "Doskok je tvrd. Kad se pridigneš, ritam je glasniji nego gore, i više ne prestaje."
        "Iza tebe Domar viče nešto, ali glas se gubi u hodniku, kao da mu je neko stavio dlan preko usta."
        "Prozor ne vodi na raskrsnicu, nego pravo u bočni hodnik ispod nje."
    else:
        "Domar klima glavom, kao da mu je lakše."
        domar "Pametno. Brvnara sa plakata, preko bulevara. Ali ne pre mraka. I ne pre jedanaest."
        "Penješ se nazad. Čekaš u čitaonici dok je ne zatvore, pa u kafani preko puta dok ne zatvore i nju."
    jump expression sledeci

label T2:
    call udji("T2")
    "Odozgo se čuje promet. Automobile voze ljudi koji se vraćaju kući s posla. Ti stojiš ispod njih, ispod asfalta, ispod pogleda."
    if st["kolega"]:
        kolega "Tri hodnika. Naravno da su tri."
    domar "Levo je arhivski hodnik. Klub je tu ostavljao kopije svega što je gore. Pravo, uz kabl, su čuvari. Ne volim ih, ali neće te dirati ako ne pogrešiš. Desno je kanal. Kanal izlazi u šumu, nedaleko od brvnare. Suvlji je kad ga znaš."
    domar "Ja ostajem ovde. Ako nešto pođe naopako, viči."
    call odluka("T2")
    if _return == "A":
        "Police se pružaju u mrak. Na jednoj leži kopija zapisnika sa sednice iz 1986. Sveska je ista kao ona iz arhive gore, samo vlažna."
        "„Prisutni: jedanaest članova i glas. Glas: studentkinja treće godine. Zvuk je utihnuo na pet godina. Sledeća sednica: 5. novembar 1991, 00:00, Dom kluba.“"
        "Na kraju hodnika su gvozdena vrata sa nekoliko brava i urezanim krstićem. Isti krstić je i na Domarovim vratima. Otvaraju se sama."
    elif _return == "B":
        "Domar klima glavom."
        domar "Ako te zovu po imenu, ne odgovaraj."
    else:
        "Domar ipak ide sa tobom, bar do vode. Voda je ledena, ali on zna gde je plitko. Krećete se u koloni, od betona do zemlje, pa do korenja."
        "Kad Domar stane, iznad vas je rešetka, a kroz nju se vidi nebo. Crno."
        domar "Evo. Šuma. Dalje ideš bez mene."
    jump expression sledeci

label T3:
    call udji("T3")
    if st["domar"]:
        "Domar je ostao na raskrsnici, ali i dalje osećaš kako te prati pogledom."
    if ulaz == "T1B":
        $ izraz = "strah"
        "Pad sa prozora traje kratko. Lutke se nisu pomerile. Ali sve tri gledaju u tebe."
    if st["kolega"]:
        "Kolega se drži uz tebe i gleda u pod."
    "Šapat se zaustavlja. Svaka lutka govori redom."
    cuvar1 "Izlaz nije levo."
    cuvar2 "Izlaz je pravo."
    cuvar3 "Čuvar dva laže."
    "Samo jedan od njih govori istinu. Ostala dvojica lažu."
    call odluka("T3")
    if _return == "A":
        "Vrata se otvaraju bez zvuka. Čuvar 1 polako spusti glavu, kao da te pušta da prođeš."
        "U džepu njegovog mantila je ključ sa drvenom pločicom i urezanom antenom, isti kao Domarov. Neko je davno napravio drugi primerak. Uzimaš ga."
        "Platneno lice ostaje bez izraza. Ali kad prolaziš, sve tri lutke okreću glave ka tebi, u isto vreme. Iza vrata, hodnik se penje."
    else:
        $ izraz = "strah"
        scene black with Dissolve(0.8)
        "Vrata ne vode nigde. Hodnik se zatvara iza tebe i za trenutak stojiš u potpunom mraku."
        "Tada čuješ sopstveno ime, izgovoreno tri puta, u tri različita glasa."
        "U podu se otvara pukotina i izlaziš kroz kanal, mokrih nogu i bez daha, pod crno nebo."
    jump expression sledeci

label T4:
    $ _odakle = ulaz
    call udji("T4")
    if _odakle in ("T2C", "T3B", "T3C"):
        "Gledaš na sat. Pola jedanaest uveče. Na stepenicama za podrum sat je pokazivao pola tri. Ne znaš gde je otišlo osam sati. Dole ti je trebalo možda pola sata."
    elif _odakle == "T1C":
        "Kafana se zatvara u pola jedanaest. Konobar ti ne naplaćuje čaj. Kaže da mu je svejedno."
    "Šuma ne šapuće, ne šuška, ne cvrči. Šuma čeka."
    if razum_izgubljen() and renpy.random.random() < 0.6:
        "Šuma ne šapuće, ne šuška, ne cvrči. Šuma čeka."
    "Svetlo između drveća se pomera. Ne ide ka tebi. Samo se pomera, kao neko ko nosi lampu i zna da ga gledaš."
    if st["kolega"]:
        scene expression pozadina("cg rub_sume") with dissolve
        kolega "To je ona antena sa plakata. Znači, ipak nije šala."
    call odluka("T4")
    if _return == "A":
        "Svetlo se sklanja kad mu se približiš, a onda opet zastane i čeka. Posle desetak minuta prestaje da trepće."
        "Stojiš pred brvnarom sa plakata. Svetlo je bilo lampa na tremu, a sada je ugašeno. Vrata su odškrinuta."
        "Čekaš iza drveća dok jedan po jedan ne uđu svi sa plakata. Tek pred ponoć prilaziš vratima."
    elif _return == "B":
        kolega "Tu sam. Ne mogu da obećam da ću ostati. Ali tu sam."
        "Hoda pored tebe, rame uz rame, i stalno proverava da li si još tu. Zajedno nalazite stazu do brvnare."
        "Čekate iza drveća dok jedan po jedan ne uđu svi sa plakata. Tek pred ponoć prilazite vratima."
    else:
        "Sediš na peščanom nasipu pored staze i čekaš. Ritam se polako smiruje. Svetlo se više ne pojavljuje."
        "Posle sat vremena jedino je sigurno da ti nešto nije uspelo. A čekaš i dalje."
    jump expression sledeci

label T5:
    $ _odakle = ulaz
    call udji("T5")
    $ izraz = "strah"
    if _odakle in ("T2A", "T3A"):
        "Hodnik se penje dugo i završava se u okruglom oknu. Gledaš na sat: petnaest do ponoći. Na stepenicama za podrum sat je pokazivao pola tri, a dole ti je trebalo možda pola sata. Ne znaš gde je otišlo ostalo."
        "Okno je crno i široko kao bunar. Iz njegove dubine dolazi ritam. Ovde počinje. Kabl ide uz zid okna, gore, do gvozdenog poklopca, i ulazi u kuću kroz procep na njegovoj ivici. Uz zid je drvena lestvica."
        "Penješ se. Poklopac je već podignut, kao da te neko odozgo čeka."
    else:
        "Ulaziš na glavna vrata. U podu je otvoren gvozdeni poklopac, i iz njega se diže hladan vazduh. Ritam dolazi odande, odozdo."
    "Vatra je mala, i toplo je samo u krugu. Izvan njega, hladno je kao da je već februar."
    if st["zapisnik"]:
        "Zapisnik ti je u džepu. Pisan je za ovo veče."
    if st["kljuc"]:
        "Ključ sa antenom je teži nego što je bio. Na poklopcu u podu je brava baš za njega, a oko nje urezano: ZAKLJUČANO JE TIHO."
    if st["kolega"]:
        "Kolega stoji pored tebe i ne gleda ni u koga."
    if st["domar"] and _odakle in ("T2A", "T3A"):
        "Iza tebe, iz otvora u podu, čuješ Domara kako se penje lestvicom i zove te. Ipak je pošao za tobom."
    elif st["domar"]:
        "Iza tebe, na vratima, pojavljuje se Domar, mokar do kolena. Ipak je pošao za tobom."
    scene expression pozadina("cg brvnara") with dissolve
    "Dvanaest stolica u krugu. Na deset sede ljudi u tamnim kaputima. Jedanaesta je Profesorova, ali on stoji, jer vodi prozivku. Dvanaesta je prazna."
    profesor "Rado vidim da ste došli."
    if razum_izgubljen() and renpy.random.random() < 0.6:
        profesor "Rado vidim da ste došli."
    profesor "Stolica je prazna od jutros. Niko vam ne traži mnogo. Samo da sednete."
    if st["uzbuna"]:
        "Svi su okrenuti ka tebi. Čekali su te. Znaju još od popodneva."
    "Niko iz kruga ne ustaje. Krug je seo, a po pravilu iz sedamdeset prve, od trenutka kad se sedne pa do kraja prozivke, niko ne napušta stolicu i niko ne govori van prozivke. Govori samo onaj ko je vodi, a ni on nikoga ne dira. Kvorum, kaže, nikoga ne tera."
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
        "Prolaziš kroz krug kao kroz vrata, ka poklopcu u podu. Nijedna glava se ne okreće. Silaziš. Kad pogledaš gore, stolica je i dalje prazna. Više ne čeka tebe."
    elif ulaz == "K2B":
        "Skidaš slušalice. Ekran piše: SLUŠALAC PRIHVAĆEN. U sali je tiho, ali ritam nastavlja iz tvoje glave."
        "Na drugom kraju kabla, preko bulevara, neko u brvnari ustaje i oblači kaput. Ne žuri. Zna da više ne moraš nigde da ideš."
    elif ulaz == "K5E":
        "Crveni prekidač je hladan. Pritisnut, spušta se tiho. Antena u magli počinje da zuji, a šuma oko brvnare diše u istom ritmu."
    elif st["razum"] <= 0:
        "Negde između dva koraka prestaješ da razlikuješ ritam od sopstvenog srca. Ne ideš nigde. Zvuk dolazi po tebe."
    elif ulaz == "T5E":
        "Spuštaš se lestvicom u otvor. Niko te ne zaustavlja. Profesor ti klima glavom, kao da je pitanje već postavljeno i odgovoreno."
    "Zvuk više nije ispred tebe. Unutra je. Zna tvoje korake, tvoj dah, tvoje ime. Ne zahteva ništa. Samo kuca."
    "Negde daleko, neko kaže: „Ovde.“ Ne znaš ko. Znaš samo da je odgovorio tebi."
    "Više ne čekaš da neko pokuca. Sada kucaš ti."
    ## Epilog
    scene expression "bg kraj_odjek" at mutno with fade_spor
    $ sat = "14:00"
    "Sutradan u dva Profesor diktira u amfiteatru. U zadnjem redu sedi [IME] i piše. Olovka ne ostavlja trag."
    if st["kolega"]:
        "Kolega prolazi pored klupe, zastaje i kaže: „Ej.“ Odgovora nema. Kolega ostaje još trenutak, pa odlazi dalje, sporo, kao da ga neko vuče za rukav."
    "Na plakatu u holu, na fotografiji prve generacije, najmlađe lice više nije okrenuto u stranu. Gleda pravo u fotoaparat, kao i svi ostali. Niko ne primećuje."
    call licna_scena("ODJEK")
    call kartica_datuma("ODJEK", "audio/kraj_odjek.ogg")
    return

label END_KVORUM:
    $ renpy.music.stop(channel="ambijent", fadeout=2.0)
    $ renpy.music.set_volume(0.3, delay=3.0, channel="ritam")
    scene expression pozadina("cg brvnara") at toplo with fade_spor
    if ulaz == "P4A":
        "U pola dvanaest Profesor te čeka u holu, ispod plakata. Kaže da je lepo veče za šetnju. Zajedno prelazite bulevar."
    elif ulaz in ("P5C", "T5C"):
        "Sedaš na praznu stolicu. Toplo je, kao da je neko tek ustao."
    elif ulaz == "K5C":
        "Javljaš se na mikrofon. Tvoj glas izlazi iz zvučnika u glavnoj sobi, a ritam ga prihvata kao svoj. Kad uđeš u sobu, stolica te čeka."
    scene expression "cg kraj_kvorum" at toplo with fade_crno
    profesor "Hvala. Znao sam da ćete doći."
    profesor "Ne boli. Samo ćete jednom izgovoriti ono što zgrada čeka da čuje."
    "Profesor prozove jedanaest uloga, poslednju svoju. Svaki put neko tiho kaže „Ovde“. Onda svi pogledaju u tebe."
    "Kažeš to i ti. Ovde. Prvi put mu odgovaraš."
    $ renpy.music.stop(channel="ritam", fadeout=6.0)
    "Kucanje stane. Neko je otvorio vrata."
    "Zvuk se povuče. Na pet godina, zgrada je tiha. Čuće ga, jedva, samo oni koji su nekad rekli ne."
    ## Epilog
    scene expression "cg amfiteatar" with fade_spor
    $ sat = "09:00"
    $ izraz = "neutral"
    $ renpy.music.play("audio/amb_amfiteatar.ogg", channel="ambijent", fadein=2.0)
    "Ujutru je fakultet isti kao uvek. Predavanje, kafa iz automata, skripte. [IME] sedi u zadnjem redu i ne čuje ništa. Ništa više."
    if st["kolega"]:
        "Kolega pita: „Šta je bilo s tobom sinoć? Tražio sam te.“ [IME] odgovara: „Bilo je ljudi.“ Kolega klima glavom i ne pita dalje."
    "Sledećih nedelja [IME] sve manje govori. Ne zato što mora. Prosto, reči kao da se troše."
    "Pet godina kasnije, na predavanju, jedan student podiže glavu."
    call licna_scena("KVORUM")
    call kartica_datuma("KVORUM", "audio/kraj_kvorum.ogg")
    return

label END_EHO:
    $ renpy.music.stop(channel="ambijent", fadeout=2.0)
    scene expression mesto() at tamno with fade_spor
    if ulaz != "K5B":
        "Profesor stoji uz praznu stolicu i ne pomera se. Pravilo je njegovo, i ne može da ga prekrši pred svima."
    if ulaz == "P5B":
        "Pre nego što Profesor otvori sednicu, čitaš spisak naglas, ulogu po ulogu: Profesor. Docent. Bibliotekar. Laborant. Svako ko čuje svoju ulogu, po navici kaže „Ovde“. Profesor te ne prekida. Prozivka je prozivka, ko god da je čita."
        "Kad stigneš do dvanaestog reda, Kolega prelazi preko sobe i seda na praznu stolicu. Ne čuje zvuk. Nema šta da kaže, i ne kaže ništa."
        "Pročitaš i dvanaesti red. Kolega ćuti, jer nema na šta da odgovori. Prozivka je pročitana i ne može da se ponovi. U krugu je dvanaest ljudi, a glasa nema. Krug više nema kvorum."
        "Zvuk kuca da bi neko seo na stolicu glasa i odgovorio. Sada je stolica zauzeta do sledeće sednice, a onaj ko na njoj sedi ne čuje ništa. Poziv više nema kome da ode."
    elif ulaz == "K5B":
        "Asistent i ti zajedno vadite osigurač. Pult se gasi red po red, kao da neko zatvara oči. Antena u magli stoji još trenutak, pa se ugasi i ona."
        "U glavnoj sobi deset ljudi istovremeno podiže glavu, kao da je neko isključio muziku."
    elif ulaz == "T5B":
        if not st["kljuc"]:
            "Domar ti bez reči dobacuje svoj ključ sa antenom."
        "Spuštaš gvozdeni poklopac preko otvora. Ivica preseče kabl koji je prolazio kroz procep. Guraš ključ sa antenom u bravu. Brava je stara i opire se. Kad se ključ okrene, vatra na ognjištu se skuplja u sebe i nestaje."
    if st["domar"]:
        domar "Daj mi taj ključ. Od sada ga čuvam ja, i niko ga više neće okrenuti nazad. Dvadeset godina sam nosio svoj, a nisam ga okrenuo. Ne pitaj me gde ću ga sakriti."
    scene expression "bg kraj_eho" with fade_crno
    $ renpy.music.stop(channel="ritam")
    "Kucanje se prekida usred takta. Dugo, kratko. I ništa. Poziv nije završen, i niko ne može da mu odgovori. Ostaje samo dah, jedan, daleko."
    "Onda ni on."
    ## Epilog
    scene expression "bg hodnik plavo" with fade_spor
    $ sat = "09:00"
    $ izraz = "neutral"
    "Ujutru niko ne zna šta se desilo. Profesor drži predavanje, na licu mu se ništa ne menja. Samo više ne gleda ka prozoru."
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
    "Niko iz kruga ne ustaje da te zaustavi. Krug je seo i ne sme da ustane pre kraja prozivke. Profesor stoji tamo gde je stajao i ne prilazi ti."
    if ulaz == "P5A":
        "Čitaš Zapisnik naglas, od prve do poslednje rečenice. Deset glava se okreće ka tebi. Profesor se ne miče."
        profesor "Čitajte do kraja."
        "Okrećeš stranu. Na sledećoj, istim rukopisom, već piše: „Sledeća sednica: 5. novembar 1996, 00:00.“ Čitaš i to. Posle toga niko u sobi više ne gleda u Profesora."
    elif ulaz == "K5A" and st["traka"]:
        "Kaseta ulazi u magnetofon sa tihim klikom. Crvena lampica se pali i ostaje upaljena. Kroz prozor vidiš kako se antena u magli zatrese."
        "Sve što je dvadeset godina išlo samo kroz kabl do jedne zgrade, sada ide u ceo grad: ritam, četiri izgovorene reči i glasovi ljudi koji su ih prozivali."
    elif ulaz == "K5A":
        "Pališ mikrofon. Crvena lampica se pali i ostaje upaljena. Kroz prozor vidiš kako se antena u magli zatrese."
        "Čitaš spisak u eter, red po red, sa ulogama i godinama. I dvanaesti red, sa četiri godine i četiri precrtana opisa. Ono što je dvadeset godina išlo samo do jedne zgrade, sada čuje ceo grad."
        "U glavnoj sobi neko prepoznaje sopstveni glas iz sedamdeset prve."
    elif ulaz == "T5A":
        if st["zapisnik"]:
            "Pružaš Profesoru Zapisnik i čitaš iz njega, pred svima."
        else:
            "Staješ uz Kolegu i naglas govoriš sve što se danas desilo, redom, od amfiteatra do podruma. Kolega klima glavom svaki put kad kažeš nešto istinito."
            kolega "Ja ne čujem ništa. Nikad nisam ni čuo. A video sam sve što je danas moglo da se vidi: kabl, otvor u podu ove kuće i vas, sa plakata. Meni niko ne može da kaže da sam umislio zvuk. Sutra to isto pričam dekanu."
    scene expression "bg kraj_istina" at jako_svetlo with fade_crno
    "Istina ne zaustavlja zvuk. Samo ga čini javnim. Sada svi znaju da kuca, i ko je godinama otvarao vrata. A krug koji svi gledaju više ne može da se sastane."
    "Te noći u celom gradu psi prestaju da laju u isto vreme."
    ## Epilog
    $ renpy.music.set_volume(0.0, delay=4.0, channel="ritam")
    scene expression "cg kraj_istina" with fade_spor
    $ sat = "09:00"
    $ izraz = "neutral"
    "U utorak ujutru [IME] dobija poziv od dekana. Dekan ispituje, beleži, pita još jednom. U sredu Profesor odlazi u penziju. Fakultet menja brave na svim vratima podruma, a Radio-klub se briše iz registra."
    if st["zapisnik"] or st["traka"] or st["spisak"]:
        "Sve što je stiglo iz brvnare ostaje na dekanovom stolu."
    else:
        "Posle [IME], dekan zove Kolegu. Kolega ponavlja sve, redom, istim rečima."
    if st["kolega"]:
        "Kolega čeka ispred zgrade sa dva čaja."
        kolega "Dvadeset godina, a niko nije pitao. Mi smo pitali."
    if st["sluzbenica"]:
        "Službenica ponovo otvara dosije one devojke. Na koricu, rukom, upisuje: „Pitala je. Nisam slušala.“"
    "U petak [IME] prolazi kroz hol. Plakat prve generacije je skinut. Na zidu je ostao samo svetliji pravougaonik."
    "Ispod poda i dalje kuca, glasno, jer niko nije odgovorio. Čuju ga samo oni koji mogu da ga čuju. Ali sada svi znaju šta je to, i niko ne odgovara."
    call licna_scena("ISTINA")
    call kartica_datuma("ISTINA", "audio/kraj_istina.ogg")
    return

label END_TISINA:
    $ renpy.music.play("audio/amb_ulica.ogg", channel="ambijent", fadein=2.0)
    $ renpy.music.set_volume(0.15, delay=3.0, channel="ritam")
    scene expression "bg fon_noc" with fade_spor
    if ulaz in ("P3C", "K3C"):
        "Ne trčiš, nego hodaš brzo, kao neko ko ne želi da ga primete."
    elif ulaz in ("P5D", "K5D", "T5D"):
        "Okrećeš se i odlaziš iz brvnare. Niko te ne zove. Kroz šumu, preko bulevara, sve do stanice."
        "Na ivici šume mimoilaziš se sa nekim ko ide ka brvnari. Mlad je, sa torbom preko ramena, i ne gleda u tebe. Ide brzo, kao da kasni na predavanje."
    elif ulaz == "T4C":
        "Pred zoru ustaješ i vraćaš se bulevarom do prve stanice."
    "Svet izvan zgrade je pun drugih vesti. Na kiosku su novine sa drugim, većim naslovima."
    "Kod kuće sedaš na krevet i ne pališ svetlo. Nikome ništa ne govoriš. Imaš osećaj da su negde ostala otvorena vrata, ali ne znaš ni gde ni koja."
    ## Epilog
    scene expression "bg kraj_tisina" with fade_spor
    $ izraz = "neutral"
    "Sutradan zgrada izgleda kao uvek. Profesor drži predavanje. Jedan student sa druge godine danas je tiši nego inače. Neko drugi je rekao da. Niko ne pita ko."
    if st["kolega"]:
        "Kolega pita: „Šta je bilo sinoć?“ [IME] odgovara: „Ništa.“ Kolega klima glavom kao neko ko je poslednji put nešto ponudio."
    "Svake noći u isto vreme neko kuca na prozor. Dugo, kratko, kratko, dugo. [IME] ne odgovara. To je sve što se traži: da ne odgovaraš."
    call licna_scena("TIŠINA")
    call kartica_datuma("TIŠINA", "audio/kraj_tisina.ogg")
    return

## Mesto za ličnu scenu svakog od petoro likova (još nije napisana).
## Primer: if igrac == "marija" and kraj == "ISTINA": "..."
label licna_scena(kraj):
    return
