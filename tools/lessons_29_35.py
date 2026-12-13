# -*- coding: utf-8 -*-
# Уроки 29–35 (неделя 5, 13.12.2026): энергетика, право и суд, еда и сельское хозяйство,
# сельская жизнь и регионы, цифровое государство, искусство, рынок труда и миграция.
# Все тексты учебные, имена, названия и цифры вымышлены.
from lessons_15_21 import M, T, G, ABC, vocab, short, grammar, review

L = []

# ---------------------------------------------------------------- d029 energeetika (длинный текст)
L.append({
 "id": "d029", "day": 29, "version": 1, "skill": "kuulamine",
 "title": "Kust tuleb meie elekter homme?", "title_ru": "Откуда завтра возьмётся наше электричество", "topic": "energeetika",
 "goal_ru": "Длинное аудирование (около 6 минут): радиоинтервью с экспертом по энергетике — ветер, солнце, хранение энергии, цены на бирже. Грамматика — ma-инфинитив или da-инфинитив после глагола.",
 "blocks": [
  vocab([
   ("taastuvenergia", "возобновляемая энергия", "Taastuvenergia osakaal Eesti elektritoodangus kasvab igal aastal."),
   ("tuulepark", "ветропарк", "Merele kavandatakse uut tuuleparki."),
   ("põlevkivi", "горючий сланец", "Ida-Virumaal kaevandatakse põlevkivi juba üle saja aasta."),
   ("varustuskindlus", "надёжность (бесперебойность) снабжения", "Varustuskindlus tähendab, et elektrit jätkub ka kõige külmemal päeval."),
   ("salvestama", "накапливать, сохранять (энергию, данные)", "Päikeseenergiat saab salvestada koduakusse."),
   ("tipptund", "час пик (потребления)", "Õhtusel tipptunnil on elekter kõige kallim."),
   ("börsihind", "биржевая цена", "Börsihind muutub iga tunni järel."),
   ("soojustama", "утеплять", "Vana maja soojustamine vähendab küttekulusid."),
   ("soojuspump", "тепловой насос", "Paljud pered on vahetanud õlikatla soojuspumba vastu."),
  ]),
  {"type": "listening", "minutes": 22, "title": "Raadiointervjuu: Eesti energia tulevik", "plays": 2,
   "instruction_et": "Kuulake intervjuud kaks korda ja vastake küsimustele.",
   "instruction_ru": "Длинный текст (около 6 минут): сначала 1–2 минуты на чтение вопросов. Во время первого прослушивания отмечайте ответы, во время второго — проверяйте. Вопросы идут в порядке текста.",
   "transcript":
    "Saatejuht: Tere, head kuulajad! Selle nädala saates räägime energiast. Talvel, kui elektri hind tõuseb, muutub see teema paljude perede jaoks väga isiklikuks. Stuudios on energeetikaekspert Olga Kask. Tere tulemast!\n"
    "Olga: Tere! Mul on hea meel siin olla.\n"
    "Saatejuht: Alustame ajaloost. Kuidas on Eesti elektritootmine viimastel aastakümnetel muutunud?\n"
    "Olga: Väga palju. Veel paarkümmend aastat tagasi toodeti suurem osa meie elektrist põlevkivist Ida-Virumaal. See tagas küll varustuskindluse, kuid tekitas ka väga palju kasvuhoonegaase. Euroopa kliimaeesmärkide ja kallite heitmekvootide tõttu on põlevkivielekter muutunud kalliks ega ole enam konkurentsivõimeline. Nii on taastuvenergia osakaal järjest kasvanud. Tänapäeval tuleb märkimisväärne osa elektrist tuuleparkidest, päikesepaneelidest ja biomassist.\n"
    "Saatejuht: Kas see tähendab, et elekter muutub odavamaks?\n"
    "Olga: Pikas plaanis tõenäoliselt jah, sest tuul ja päike on tasuta. Probleem on aga selles, et neid ei ole alati saada. Tuul ei puhu iga päev ja talvel paistab päike meil vaid mõne tunni. Elektrit tuleb aga toota täpselt samal hetkel, kui seda tarbitakse. Seepärast kõigubki börsihind nii palju: tuulisel suvepäeval võib elekter olla peaaegu tasuta, aga vaiksel ja külmal talveõhtul väga kallis.\n"
    "Saatejuht: Mis on siis lahendus?\n"
    "Olga: Lahendusi on mitu ja ükski neist ei ole üksi piisav. Esiteks tuleb elektrit salvestada. Suured akupargid suudavad elektrit hoida mõne tunni, mis aitab üle saada õhtusest tipptunnist. Pikemaks ajaks on kavas rajada näiteks pumphüdroelektrijaam: seal pumbatakse vesi odava elektriga üles ja lastakse kalli elektri ajal turbiinide kaudu alla. Teiseks on oluline ühendus naaberriikidega. Kui meil tuult ei ole, võib see puhuda Soomes või Rootsis. Kolmandaks vajame juhitavat võimsust, näiteks gaasijaamu, mida saab vajaduse korral kiiresti käivitada.\n"
    "Saatejuht: Viimastel aastatel on palju räägitud ka tuumajaamast.\n"
    "Olga: Jah, see arutelu käib. Väike moodulreaktor annaks stabiilset elektrit ega tekitaks heitmeid. Samas on küsimusi palju: kui palju see maksab, kuhu panna radioaktiivsed jäätmed ja kas meil on piisavalt spetsialiste. Minu meelest on hea, et otsust ei tehta kiirustades. See on investeering, mis mõjutab Eestit vähemalt kuuskümmend aastat.\n"
    "Saatejuht: Räägime ka tavalisest tarbijast. Mida saab inimene ise teha?\n"
    "Olga: Üllatavalt palju. Kõige odavam on see energia, mida ei kasutata. Vana maja soojustamine võib küttearveid vähendada kolmandiku võrra. Kes on valinud börsihinnaga paketi, saab nihutada energiamahukad tegevused odavamatele tundidele: näiteks pesta pesu öösel või laadida elektriautot varahommikul. Paljud pered on juba vahetanud õlikatla soojuspumba vastu ja see on olnud väga mõistlik samm.\n"
    "Saatejuht: Aga kortermajas elav inimene ei saa ju endale soojuspumpa paigaldada.\n"
    "Olga: See on õige. Enamik kortermaju on liidetud kaugküttega ja seal sõltub arve suuresti sellest, millise kütusega katlamaja töötab. Hea uudis on see, et paljud linnad on vahetanud maagaasi kohaliku hakkpuidu vastu, mis on odavam ja keskkonnasõbralikum. Korteriühistu saab aga ise väga palju ära teha: maja soojustada, aknad välja vahetada ja paigaldada küttesüsteemi, mis reguleerib soojust vastavalt välistemperatuurile. Selliseid renoveerimistöid toetab ka riik.\n"
    "Saatejuht: Kas päikesepaneelid on eramaja omanikule tasuvad?\n"
    "Olga: Sageli on. Kuid ma soovitaksin enne arvutada. Paneelid toodavad kõige rohkem suvel, kui elekter on niigi odav. Kui suurem osa toodangust müüakse võrku madala hinnaga, võib tasuvusaeg venida pikemaks, kui müüja lubas. Seepärast tasub mõelda ka sellele, kuidas oma elektrit ise rohkem ära kasutada.\n"
    "Saatejuht: Tuuleparkide vastu protesteerivad aga sageli kohalikud elanikud.\n"
    "Olga: Nii see on ja nende muret tuleb võtta tõsiselt. Inimesed kardavad müra, maastiku muutumist ja kinnisvara hinna langust. Kogemus näitab, et vastuseis väheneb, kui kohalik kogukond saab tuulepargist otsest kasu: näiteks läheb osa tulust valla eelarvesse või saavad lähedal elavad pered soodsamat elektrit. Oluline on ka see, et elanikke kaasatakse juba planeerimise alguses, mitte siis, kui kõik on otsustatud.\n"
    "Saatejuht: Viimane küsimus: kas Eestis võib kunagi elekter otsa saada?\n"
    "Olga: Täiesti välistada ei saa midagi, aga tõenäosus on väike. Süsteemihaldur jälgib pidevalt, et tootmist ja ühendusi oleks piisavalt. Pigem tasub valmis olla lühemateks katkestusteks tormi ajal, nii nagu ikka. Taskulamp ja laetud akupank ei tee kodus kunagi halba.\n"
    "Saatejuht: Suur tänu, Olga Kask!\n"
    "Olga: Aitäh!",
   "tasks": [
    M("Kust tuli paarkümmend aastat tagasi suurem osa Eesti elektrist?", ["tuuleparkidest", "põlevkivist Ida-Virumaal", "Soomest ja Rootsist"], 1,
      "«Veel paarkümmend aastat tagasi toodeti suurem osa meie elektrist põlevkivist Ida-Virumaal»."),
    M("Miks ei ole põlevkivielekter enam konkurentsivõimeline?", ["Põlevkivi on otsa saanud.", "Kliimaeesmärkide ja kallite heitmekvootide tõttu.", "Elektrijaamad on liiga vanad."], 1,
      "«Euroopa kliimaeesmärkide ja kallite heitmekvootide tõttu on põlevkivielekter muutunud kalliks» — … tõttu = из-за."),
    T("Tänapäeval toodetakse kogu Eesti elekter taastuvatest allikatest.", False,
      "Сказано «märkimisväärne osa» — значительная ЧАСТЬ, а не всё электричество."),
    M("Miks kõigub börsihind nii palju?", ["Tuult ja päikest ei ole alati, aga elektrit tuleb toota tarbimise hetkel.", "Börsil kaubeldakse ainult öösel.", "Riik muudab hinda iga päev."], 0,
      "«neid ei ole alati saada … Elektrit tuleb aga toota täpselt samal hetkel, kui seda tarbitakse»."),
    M("Milleks sobivad Olga sõnul akupargid?", ["elektri hoidmiseks mitu kuud", "õhtusest tipptunnist üle saamiseks", "elektri müümiseks Rootsi"], 1,
      "«suudavad elektrit hoida mõne tunni, mis aitab üle saada õhtusest tipptunnist» — только несколько часов, не месяцы."),
    M("Kuidas töötab pumphüdroelektrijaam?", ["Vett soojendatakse elektriga.", "Vesi pumbatakse odava elektriga üles ja lastakse kalli elektri ajal alla.", "Vett hoitakse maa all akudes."], 1,
      "«pumbatakse vesi odava elektriga üles ja lastakse kalli elektri ajal turbiinide kaudu alla»."),
    T("Olga arvates piisab, kui valida üks hea lahendus.", False,
      "«Lahendusi on mitu ja ükski neist ei ole üksi piisav» — ни одно не достаточно само по себе."),
    M("Mida arvab Olga tuumajaama otsusest?", ["Otsus tuleb teha kohe.", "Tuumajaam on liiga ohtlik.", "On hea, et otsust ei tehta kiirustades."], 2,
      "«Minu meelest on hea, et otsust ei tehta kiirustades»."),
    M("Kui palju võib maja soojustamine küttearveid vähendada?", ["kolmandiku võrra", "poole võrra", "kümme protsenti"], 0,
      "«võib küttearveid vähendada kolmandiku võrra» — kolmandik = треть."),
    M("Mida saab Olga sõnul teha korteriühistu?", ["vahetada kaugkütte maagaasi vastu", "maja renoveerida ja paigaldada nutika küttesüsteemi", "paigaldada igasse korterisse soojuspumba"], 1,
      "«Korteriühistu saab … maja soojustada, aknad välja vahetada ja paigaldada küttesüsteemi, mis reguleerib soojust vastavalt välistemperatuurile». Газ, наоборот, города заменяют местной щепой."),
    M("Miks võib päikesepaneelide tasuvusaeg venida?", ["Paneelid lähevad kiiresti katki.", "Paneelid toodavad kõige rohkem suvel, kui elekter on odav.", "Paneelide eest tuleb maksta maksu."], 1,
      "«Paneelid toodavad kõige rohkem suvel, kui elekter on niigi odav» — излишки продаются в сеть по низкой цене."),
    M("Millal väheneb kohalike elanike vastuseis tuuleparkidele?", ["kui kogukond saab otsest kasu ja elanikke kaasatakse varakult", "kui tuulepark ehitatakse kiiremini", "kui riik maksab kõigile hüvitist"], 0,
      "«vastuseis väheneb, kui kohalik kogukond saab tuulepargist otsest kasu» + «elanikke kaasatakse juba planeerimise alguses»."),
    T("Olga sõnul on väga tõenäoline, et Eestis saab elekter otsa.", False,
      "«Täiesti välistada ei saa midagi, aga tõenäosus on väike» — вероятность мала."),
    M("Mida soovitab Olga kodus hoida?", ["generaatorit", "küünlaid ja tikke", "taskulampi ja laetud akupanka"], 2,
      "«Taskulamp ja laetud akupank ei tee kodus kunagi halba»."),
   ]},
  grammar("Ma-tegevusnimi või da-tegevusnimi?",
   "После одних глаголов идёт ma-инфинитив, после других — da-инфинитив. "
   "ma-инфинитив: hakkama (начинать), pidama (быть должным), minema, tulema, jääma, õppima, kutsuma: Hinnad hakkavad tõusma. Pean arve maksma. "
   "da-инфинитив: tahtma, võima, saama (мочь), oskama, proovima, otsustama, soovitama, unustama, безличные tuleb, tasub, on vaja, on võimalik: Otsustasime katla vahetada. Tasub enne arvutada.", [
   G("Talvel hakkavad elektrihinnad jälle ___.", ["tõusma"], "hakkama + ma-инфинитив: hakkavad tõusma.", "tõusma"),
   G("Me otsustasime vana õlikatla soojuspumba vastu ___.", ["vahetada"], "otsustama + da-инфинитив: otsustasime vahetada.", "vahetama"),
   G("Tarbija peab lepingu tingimused hoolikalt läbi ___.", ["lugema"], "pidama (быть должным) + ma-инфинитив: peab läbi lugema.", "lugema"),
   M("Pesumasinat tasub ___ öösel, kui elekter on odavam.", ["käivitada", "käivitama", "käivitamas"], 0,
     "tasub + da-инфинитив: tasub käivitada. Так же: tuleb teha, on vaja teha."),
   M("Elektrik tuli meile päikesepaneele ___.", ["paigaldada", "paigaldama", "paigaldamast"], 1,
     "Глагол движения tulema + ma-инфинитив (цель): tuli paigaldama — пришёл устанавливать."),
  ], minutes=6),
  review("Итог урока. Главные мысли интервью: сланцевое электричество подорожало; ветер и солнце дешёвые, но непостоянные, поэтому нужны накопители, связи с соседями и управляемые мощности; потребитель может экономить сам (утепление, перенос нагрузки на дешёвые часы). "
         "В длинном тексте ориентируйтесь по ключевым словам вопросов: akupargid, tuumajaam, soojustamine, päikesepaneelid. "
         "Грамматика: hakkama, pidama, tulema → ma (hakkab tõusma); tahtma, otsustama, tasub, tuleb → da (tasub arvutada)."),
 ]})

# ---------------------------------------------------------------- d030 õigus ja kohus
L.append({
 "id": "d030", "day": 30, "version": 1, "skill": "lugemine",
 "title": "Kohtusse või kokkuleppele?", "title_ru": "В суд или к соглашению?", "topic": "õigus ja kohus",
 "goal_ru": "Чтение статьи о примирении (медиации) в гражданских спорах. Грамматика — послелоги и предлоги: üle, tõttu, kohta, pärast, vaatamata.",
 "blocks": [
  vocab([
   ("vaidlus", "спор", "Naabrite vaidlus aia asukoha üle kestis kolm aastat."),
   ("hagi", "иск", "Ettevõte esitas kohtule hagi lepingu rikkumise tõttu."),
   ("kohtuotsus", "решение суда", "Kohtuotsuse peale saab esitada apellatsiooni."),
   ("lepitus", "примирение, медиация", "Lepitus on kohtumenetlusest tavaliselt kiirem ja odavam."),
   ("erapooletu", "беспристрастный, нейтральный", "Lepitaja peab olema erapooletu ega tohi kumbagi poolt eelistada."),
   ("pool (vaidluses)", "сторона (в споре)", "Mõlemad pooled allkirjastasid kokkuleppe."),
   ("konfidentsiaalne", "конфиденциальный", "Lepitaja juures räägitu on konfidentsiaalne."),
   ("vaidlustama", "оспаривать", "Trahvi saab vaidlustada kolmekümne päeva jooksul."),
   ("kohtutäitur", "судебный исполнитель", "Kui võlgnik ei maksa, pöördutakse kohtutäituri poole."),
  ]),
  short(
   "Mees: Kujuta ette, sain eile parkimistrahvi, kuigi olin parkimise äpis alustanud.\n"
   "Naine: Kas sul on sellest mingi tõend?\n"
   "Mees: Jah, äpis on näha, et parkimine algas kell üheksa, aga trahv kirjutati välja viis minutit hiljem.\n"
   "Naine: Siis esita vaidlustus. Selleks on aega kolmkümmend päeva ja otsus tehakse tavaliselt paari nädalaga.\n"
   "Mees: Hea mõte. Teen seda kohe täna õhtul.", [
   M("Miks on mees trahvi pärast pahane?", ["Ta ei näinud parkimismärki.", "Ta oli parkimise äpis alustanud.", "Trahv oli liiga suur."], 1,
     "«sain eile parkimistrahvi, kuigi olin parkimise äpis alustanud» — kuigi = хотя."),
   M("Mis tõend mehel on?", ["äpis on näha parkimise algusaeg", "tunnistaja", "foto parkimismärgist"], 0,
     "«äpis on näha, et parkimine algas kell üheksa, aga trahv kirjutati välja viis minutit hiljem»."),
   M("Kui palju aega on trahvi vaidlustamiseks?", ["viis päeva", "kaks nädalat", "kolmkümmend päeva"], 2,
     "«Selleks on aega kolmkümmend päeva». Paar nädalat — это срок принятия решения."),
  ]),
  {"type": "reading", "minutes": 16, "title": "Lugemine",
   "instruction_et": "Lugege artiklit ja vastake küsimustele.",
   "instruction_ru": "Сначала прочитайте текст целиком, затем отвечайте. Ответы идут в порядке текста. Следите за сравнениями «в суде — при примирении» и словами erinevalt, samas kui, siiski.",
   "text": "Kohtusse või kokkuleppele?\n\n"
    "Igal aastal pöörduvad Eesti maakohtutesse kümned tuhanded inimesed ja ettevõtted, et lahendada tsiviilvaidlusi: naabritevahelisi tülisid, lepingurikkumisi ja pärimisküsimusi. Kohtumenetlus võib aga kesta kuid, mõnikord isegi aastaid, ning nõuab nii raha kui ka närve. Seepärast soovitavad juristid üha sagedamini kaaluda lepitust.\n\n"
    "Lepitusmenetluses aitab erapooletu lepitaja pooltel jõuda kokkuleppele, mis sobib mõlemale. Erinevalt kohtunikust ei otsusta lepitaja, kellel on õigus. Tema ülesanne on juhtida vestlust nii, et pooled kuulaksid teineteist ja otsiksid koos lahendusi. «Kohtus on alati võitja ja kaotaja. Lepituses võivad võita mõlemad,» ütleb vandeadvokaat ja lepitaja Mart Kuusk.\n\n"
    "Lepituse eelised on selged. See on tavaliselt kiirem ja odavam ning toimub konfidentsiaalselt, samas kui kohtuistung on enamasti avalik. Eriti oluline on see vaidlustes, kus pooled peavad ka edaspidi suhtlema, näiteks naabrite, äripartnerite või lahutatud vanemate vahel. Kuusk toob näiteks kaks naabrit, kes vaidlesid kolm aastat piirdeaia asukoha üle. «Kohtuotsus oleks lahendanud aia küsimuse, kuid mitte nende suhte. Lepitaja juures selgus, et tegelik probleem oli hoopis müras ja ühes ammuses solvangus.»\n\n"
    "Lepitus ei sobi siiski igale juhule. Kui üks pool on teisest palju tugevam, näiteks perevägivalla korral, ei saa läbirääkimised olla võrdsed. Samuti pole sellel mõtet, kui üks pool ei soovi tegelikult kokkuleppele jõuda, vaid tahab protsessi venitada. Lepitus on vabatahtlik ja kumbki pool võib sellest igal ajal loobuda.\n\n"
    "Oluline on teada, et lepituses sõlmitud kokkuleppe saab kinnitada kohtus. Siis on sellel samasugune jõud nagu kohtuotsusel ja kui üks pool seda ei täida, saab teine pool pöörduda kohtutäituri poole. Kuusk usub, et lepituse populaarsus kasvab aeglaselt, sest inimesed ei tea sellest piisavalt. «Paljud arvavad, et kohtusse minek on ainus võimalus õigust saada. Tegelikult peaks kohus olema viimane, mitte esimene samm.»",
   "tasks": [
    M("Miks soovitavad juristid lepitust kaaluda?", ["Kohtud ei võta enam tsiviilasju vastu.", "Kohtumenetlus on pikk ning nõuab raha ja närve.", "Lepitus on seadusega kohustuslik."], 1,
      "«Kohtumenetlus võib aga kesta kuid … ning nõuab nii raha kui ka närve. Seepärast soovitavad juristid …»."),
    M("Mille poolest erineb lepitaja kohtunikust?", ["Ta ei otsusta, kellel on õigus.", "Ta võtab vähem raha.", "Ta on alati jurist."], 0,
      "«Erinevalt kohtunikust ei otsusta lepitaja, kellel on õigus» — erinevalt kellestki = в отличие от кого-то."),
    T("Lepitus toimub nagu kohtuistung avalikult.", False,
      "«toimub konfidentsiaalselt, samas kui kohtuistung on enamasti avalik» — samas kui = тогда как."),
    M("Millistes vaidlustes on lepitus eriti kasulik?", ["kus vaidluse summa on väga suur", "kus pooled peavad ka edaspidi suhtlema", "kus üks pool on ettevõte"], 1,
      "«Eriti oluline on see vaidlustes, kus pooled peavad ka edaspidi suhtlema» — соседи, партнёры, разведённые родители."),
    M("Mis oli naabrite tegelik probleem?", ["aia asukoht", "müra ja ammune solvang", "maa hind"], 1,
      "«selgus, et tegelik probleem oli hoopis müras ja ühes ammuses solvangus». Забор был лишь поводом."),
    M("Millal lepitus ei sobi?", ["kui üks pool on teisest palju tugevam", "kui pooled on naabrid", "kui vaidlus on kestnud üle aasta"], 0,
      "«Kui üks pool on teisest palju tugevam, näiteks perevägivalla korral, ei saa läbirääkimised olla võrdsed»."),
    T("Kumbki pool võib lepitusest igal ajal loobuda.", True,
      "«Lepitus on vabatahtlik ja kumbki pool võib sellest igal ajal loobuda» — kumbki = каждая из двух."),
    M("Mis juhtub, kui lepituses sõlmitud kokkulepe kinnitatakse kohtus?", ["See muutub salajaseks.", "Sellel on samasugune jõud nagu kohtuotsusel.", "Seda ei saa enam muuta ega täita."], 1,
      "«Siis on sellel samasugune jõud nagu kohtuotsusel» — при неисполнении можно обратиться к судебному исполнителю."),
    M("Mida arvab Mart Kuusk kohtust?", ["Kohus peaks olema viimane samm.", "Kohus on ainus võimalus õigust saada.", "Kohtud on liiga aeglased ja tuleks kaotada."], 0,
      "«Tegelikult peaks kohus olema viimane, mitte esimene samm». Мнение «единственная возможность» — это то, что думают «многие» (paljud arvavad)."),
   ]},
  grammar("Kaassõnad: üle, tõttu, kohta, pärast, vaatamata",
   "Большинство послелогов требуют родительного падежа: aia ÜLE (о, по поводу — в спорах), haiguse TÕTTU (из-за), lepingu KOHTA (о, касательно), naabri VASTU (против). "
   "pärast: перед словом + партитив = «после» (pärast istungit); после слова + родительный = «из-за, ради» (sinu pärast). "
   "vaatamata + аллатив (-le): vaatamata raskustele — несмотря на трудности.", [
   G("Naabrid vaidlesid kolm aastat aia asukoha ___.", ["üle"], "vaidlema millegi üle — спорить о чём-то: родительный + üle."),
   G("Istung lükati edasi tunnistaja haiguse ___.", ["tõttu", "pärast"], "Причина → родительный + tõttu (из-за болезни). Разговорно возможно и haiguse pärast."),
   G("Vaatamata ___ jõudsid pooled kokkuleppele.", ["raskustele"], "vaatamata + аллатив: raskused → raskustele (несмотря на трудности).", "raskused"),
   M("Kas teil on küsimusi lepingu ___?", ["kohta", "üle", "vastu"], 0,
     "küsimus millegi kohta — вопрос о чём-то: lepingu kohta."),
   M("«После обеда» — kuidas öelda?", ["pärast lõunat", "lõuna pärast", "lõunat pärast"], 0,
     "pärast + партитив = после: pärast lõunat. «lõuna pärast» — из-за обеда / ради обеда."),
  ], minutes=6),
  review("Итог урока. Логика статьи: проблема (суд долгий и дорогой) → решение (примирение) → преимущества → когда не подходит → юридическая сила соглашения. "
         "В вопросах часто проверяют сравнения: erinevalt kohtunikust, samas kui kohtuistung on avalik. "
         "Послелоги: vaidlus aia üle, haiguse tõttu, lepingu kohta; pärast lõunat (после) ≠ sinu pärast (из-за тебя); vaatamata raskustele."),
 ]})

# ---------------------------------------------------------------- d031 toit ja põllumajandus
L.append({
 "id": "d031", "day": 31, "version": 1, "skill": "kirjutamine",
 "title": "Kas kohalik toit on hinda väärt?", "title_ru": "Стоит ли местная еда своих денег", "topic": "toit ja põllumajandus",
 "goal_ru": "Письмо-рассуждение (около 180 слов) о местных продуктах и сельском хозяйстве. Грамматика — падеж дополнения: полный (номинатив/генитив) и частичный (партитив).",
 "blocks": [
  vocab([
   ("talunik", "фермер, хуторянин", "Talunik müüb oma saaki otse turul."),
   ("omamaine", "отечественный", "Poed on hakanud omamaist toitu rohkem esile tõstma."),
   ("saak", "урожай", "Põuase suve tõttu jäi kartulisaak väikeseks."),
   ("mahepõllumajandus", "органическое (био-) сельское хозяйство", "Mahepõllumajanduses ei kasutata sünteetilisi väetisi."),
   ("hooajaline", "сезонный", "Hooajalised köögiviljad on suvel kõige odavamad."),
   ("toidujulgeolek", "продовольственная безопасность", "Kriisi ajal on toidujulgeolek eriti oluline."),
   ("isevarustatus", "самообеспеченность", "Eesti isevarustatus piimaga on üle saja protsendi."),
   ("kokkuostuhind", "закупочная цена", "Piima kokkuostuhind langes ja paljud farmerid on raskustes."),
   ("hoidistama", "консервировать, заготавливать", "Vanaema hoidistab igal sügisel kurke ja moosi."),
  ]),
  short(
   "Naine: Kui palju need maasikad maksavad?\n"
   "Mees: Liiter maksab kuus eurot. Need on täna hommikul korjatud, meie oma talust Põlvamaalt.\n"
   "Naine: Poes olid Hispaania maasikad poole odavamad.\n"
   "Mees: Võib-olla küll, aga need on olnud nädal aega teel ja korjatud toorelt. Proovige, maitse on hoopis teine.\n"
   "Naine: Tõesti magusad! Võtan kaks liitrit. Kas teil värskeid kartuleid ka on?\n"
   "Mees: Esimesed tulevad alles järgmisel nädalal.", [
   M("Kust maasikad pärit on?", ["Hispaaniast", "müüja talust Põlvamaalt", "naabri aiast"], 1,
     "«meie oma talust Põlvamaalt»."),
   M("Miks on poe maasikad müüja sõnul halvemad?", ["Need on olnud kaua teel ja korjatud toorelt.", "Need on mahedad.", "Need on külmutatud."], 0,
     "«need on olnud nädal aega teel ja korjatud toorelt» — toores = незрелый."),
   M("Mida naine täna osta ei saa?", ["maasikaid", "moosi", "värskeid kartuleid"], 2,
     "«Esimesed tulevad alles järgmisel nädalal» — свежего картофеля ещё нет."),
  ]),
  grammar("Sihitise kääne: täis- ja osasihitis",
   "Полный объект (номинатив или генитив) — действие завершено и объект целиком: Ostsin maasikad (все). Talunik koristas saagi. В повелительном наклонении полный объект в номинативе: Söö supp ära! "
   "Частичный объект (партитив): 1) отрицание: Ma ei osta kartuleid; 2) действие не завершено или количество не определено: Ostsin maasikaid (немного клубники); 3) после слов меры: kilo maasikaid; 4) глаголы чувств и процесса: armastama, ootama, otsima, aitama — Armastan värsket leiba.", [
   G("Me ei osta talvel ___ välismaalt.", ["kartuleid"], "Отрицание → всегда партитив: kartulid → kartuleid.", "kartulid"),
   M("Ema ostis turult kilo ___.", ["maasikaid", "maasikad", "maasikate"], 0,
     "После слова меры (kilo, liiter, pakk) — партитив: kilo maasikaid."),
   M("Talunik koristas eile kogu ___ ära.", ["saagi", "saaki", "saak"], 0,
     "Действие завершено, объект целиком (kogu, ära) → полный объект, генитив: saagi."),
   G("Söö ___ ära, muidu see jahtub! (supp)", ["supp"], "Повелительное наклонение + завершённое действие → полный объект в НОМИНАТИВЕ: Söö supp ära!"),
   M("Ma armastan värsket ___.", ["leiba", "leib", "leiva"], 0,
     "armastama — глагол чувства, требует партитива: armastan leiba."),
  ], minutes=6),
  {"type": "writing", "minutes": 17, "title": "Kirjutamine: arvamuskirjutis",
   "prompt_et": "Eesti toit on poes sageli kallim kui imporditud toit. Kirjutage arvamuskirjutis teemal «Kas kohalikku toitu tasub osta ka siis, kui see on kallim?». Kirjutage:\n• milliseid eeliseid on kohalikul toidul;\n• miks kõik inimesed ei saa või ei taha seda osta;\n• millised on teie enda harjumused.",
   "prompt_ru": "Второй текст письменной части (около 180 слов). Структура: вступление → преимущества → почему не все покупают → ваши привычки → вывод. Используйте хотя бы два разных падежа дополнения (ostan maasikaid / ostsin maasikad).",
   "words": {"min": 160, "max": 200},
   "checklist": [
    "Есть заголовок и вступление, где понятна тема",
    "Раскрыты все три пункта задания, каждый — в отдельном абзаце",
    "Минимум два преимущества с пояснением (esiteks …, teiseks …)",
    "Показана и другая сторона (samas, teisalt)",
    "Объекты в правильном падеже: ei osta + партитив, kilo + партитив",
    "Последний абзац — вывод (Kokkuvõtteks …)",
    "160–200 слов"
   ],
   "phrases": ["Poes valides näeme sageli, et …", "Esiteks …, teiseks …", "Samas ei saa eeldada, et …", "Teisalt …", "Mina eelistan …", "Kokkuvõtteks arvan, et …"],
   "model": "Kas kohalikku toitu tasub osta ka siis, kui see on kallim?\n\n"
    "Poes valides näeme sageli, et Eesti maasikad või kurgid maksavad rohkem kui imporditud. Seetõttu peavad paljud pered iga kord otsustama, kas maksta kohaliku toidu eest lisaraha.\n\n"
    "Minu arvates on kohalikul toidul mitu eelist. Esiteks on see värskem, sest see ei ole päevi teel olnud. Teiseks toetame oma ostudega Eesti talunikke ja maapiirkondade töökohti. Kolmandaks on toidu transpordil väiksem keskkonnamõju.\n\n"
    "Samas ei saa eeldada, et kõik ostavad ainult kohalikku toitu. Paljude perede eelarve on väga piiratud ja hind on nende jaoks kõige olulisem. Lisaks ei kasva Eestis talvel värskeid köögivilju ilma kasvuhooneteta.\n\n"
    "Mina ostan kohalikku toitu eelkõige hooajal, kui seda on palju ja hind on mõistlik. Suvel ostan turult marju ja hoidistan osa neist talveks. Talvel valin sageli külmutatud Eesti marju.\n\n"
    "Kokkuvõtteks arvan, et kohaliku toidu ostmine on hea investeering nii tervisesse kui ka oma piirkonda. Siiski peaks see jääma vabaks valikuks, mitte põhjustama süütunnet."},
  review("Итог урока. Сравните свой текст с образцом по чек-листу. В рассуждении важно показать обе стороны (Samas …, Teisalt …) и закончить своим выводом. "
         "Проверьте падежи дополнений: ei osta kartuleid (отрицание → партитив), kilo maasikaid (мера → партитив), koristas saagi ära (завершено → генитив). "
         "Если чек-лист выполнен меньше чем на 80%, перепишите абзац о другой стороне вопроса."),
 ]})

# ---------------------------------------------------------------- d032 maaelu ja regioonid
L.append({
 "id": "d032", "day": 32, "version": 1, "skill": "kuulamine",
 "title": "Tagasi maale", "title_ru": "Обратно в деревню", "topic": "maaelu ja regioonid",
 "goal_ru": "Аудирование: радиорепортаж (около 2,5 минуты) о деревне, куда переезжают молодые семьи, и короткий диалог о сельском автобусе. Грамматика — причастия прошедшего времени -nud и -tud как определения.",
 "blocks": [
  vocab([
   ("maapiirkond", "сельская местность, сельский регион", "Maapiirkondades on teenuseid vähem kui linnades."),
   ("hajaasustus", "рассредоточенное (хуторское) расселение", "Hajaasustusega aladel on ühistransporti keeruline korraldada."),
   ("kaugtöö", "удалённая работа", "Kaugtöö võimaldab elada maal ja töötada linnafirmas."),
   ("tühjenema", "пустеть", "Paljud külad on viimastel aastakümnetel tühjenenud."),
   ("külaselts", "сельское общество (объединение жителей)", "Külaselts korraldab igal suvel jaanipidu."),
   ("omavalitsus", "местное самоуправление", "Kooli pidamine on omavalitsuse ülesanne."),
   ("pöördumine", "обращение (письменное)", "Elanikud saatsid vallale pöördumise uue bussiliini asjus."),
   ("kättesaadav", "доступный", "Arstiabi peab olema kättesaadav ka maal."),
   ("eestvedamine", "руководство, инициатива", "Uus mänguväljak valmis lapsevanemate eestvedamisel."),
  ]),
  short(
   "Naine: Kas sa kuulsid, et vald muudab bussigraafikut? Hommikune buss hakkab sõitma pool tundi varem.\n"
   "Mees: Mis? Siis ei jõua lapsed ju enam hommikust süüa. Ja tagasi tuleb buss ikka alles kell viis?\n"
   "Naine: Jah. Aga külaselts kogub allkirju. Neljapäeval on rahvamajas koosolek, kuhu tuleb ka vallavanem.\n"
   "Mees: Siis tulen kindlasti. Võtan naabri ka kaasa, tal pole autot ja tema sõltub bussist kõige rohkem.", [
   M("Mis bussigraafikus muutub?", ["Hommikune buss sõidab pool tundi varem.", "Õhtune buss jääb ära.", "Buss hakkab sõitma ainult neljapäeviti."], 0,
     "«Hommikune buss hakkab sõitma pool tundi varem»."),
   M("Mis toimub neljapäeval?", ["Uus bussiliin avatakse.", "Rahvamajas on koosolek vallavanemaga.", "Lapsed lähevad ekskursioonile."], 1,
     "«Neljapäeval on rahvamajas koosolek, kuhu tuleb ka vallavanem»."),
   M("Miks võtab mees naabri kaasa?", ["Naaber on külaseltsi juht.", "Naabril ei ole autot ja ta sõltub bussist.", "Naaber töötab vallas."], 1,
     "«tal pole autot ja tema sõltub bussist kõige rohkem» — sõltuma millestki = зависеть от чего-то."),
  ]),
  {"type": "listening", "minutes": 12, "title": "Raadiolugu: küla, mis ärkas uuesti ellu", "plays": 2,
   "instruction_et": "Kuulake raadiolugu kaks korda ja vastake küsimustele.",
   "instruction_ru": "Репортаж около 2,5 минуты. Перед прослушиванием прочитайте вопросы и подчеркните ключевые слова: числа, причины, кто что сделал. Ответы идут в порядке текста.",
   "transcript":
    "Tere! Saates «Maa ja inimesed» käime täna Võrumaal väikeses külas, kus veel kümme aastat tagasi elas vaid kaheksa inimest, enamasti pensionärid. Täna on külas kolmkümmend elanikku, nende seas üheksa last.\n"
    "Üks esimesi uusi tulijaid oli Pärnade pere. Kristjan ja Liis elasid varem Tallinnas korteris ning käisid iga päev kesklinnas tööl. Kui kaugtöö muutus tavaliseks, ostsid nad küla servas mahajäetud talu. «Alguses mõtlesime, et tuleme ainult suveks,» räägib Liis. «Aga juba esimesel sügisel saime aru, et linna me tagasi ei taha.» Kristjan töötab tarkvaraarendajana ühe Soome ettevõtte heaks ja käib Tallinnas kontoris vaid kord kuus. Liis avas talus väikese keraamikatöökoja.\n"
    "Kõik ei ole siiski olnud lihtne. Suurimaks mureks peavad uued elanikud ühistransporti: buss sõidab maanteele vaid kaks korda päevas ja ilma autota on külas võimatu hakkama saada. Talvel võib lumi teed ummistada ja sahk jõuab kohale alles keskpäeval. Ka kiire internet jõudis külla alles kolm aastat tagasi, pärast seda, kui elanikud olid saatnud vallale mitu pöördumist.\n"
    "Kõige rohkem kardeti aga, et suletakse lähim kool. Kaks aastat tagasi arutas vald, kas väikest põhikooli on mõtet edasi pidada, sest õpilasi oli alla neljakümne. Külaseltsi eestvedamisel kogusid elanikud allkirju ja tegid vallale ettepaneku muuta kool ühtlasi kogukonnakeskuseks, kus toimuvad kursused ja kus asub ka raamatukogu. Vald nõustus ja nüüd on õpilaste arv taas kasvamas.\n"
    "Külaseltsi juht Maie, kes on külas elanud kogu elu, on muutustega rahul. «Kui noored tulid, hakkas küla jälle elama. Korraldame koos talgupäevi ja jaanipidu. Vanad ja uued elanikud õpivad üksteiselt.» Tema sõnul ei piisa siiski ainult entusiasmist: maapiirkonnad vajavad ka riigi tuge, et teenused jääksid inimestele kättesaadavaks.",
   "tasks": [
    M("Kui palju inimesi elas külas kümme aastat tagasi?", ["kolmkümmend", "üheksa", "kaheksa"], 2,
      "«kus veel kümme aastat tagasi elas vaid kaheksa inimest». 30 — сейчас, 9 — число детей сейчас."),
    M("Mis võimaldas Pärnade perel maale kolida?", ["Nad kaotasid Tallinnas töö.", "Kaugtöö muutus tavaliseks.", "Nad pärisid talu."], 1,
      "«Kui kaugtöö muutus tavaliseks, ostsid nad küla servas mahajäetud talu» — хутор они купили, а не унаследовали."),
    T("Pärnad plaanisid algusest peale jäädavalt maale elama jääda.", False,
      "«Alguses mõtlesime, et tuleme ainult suveks» — сначала только на лето."),
    M("Millega tegeleb Liis?", ["Ta peab talus keraamikatöökoda.", "Ta töötab Soome ettevõttes.", "Ta õpetab külakoolis."], 0,
      "«Liis avas talus väikese keraamikatöökoja». В финской фирме работает Kristjan."),
    M("Mida peavad uued elanikud suurimaks mureks?", ["internetti", "ühistransporti", "kooli"], 1,
      "«Suurimaks mureks peavad uued elanikud ühistransporti» — автобус только два раза в день."),
    M("Kuidas jõudis külla kiire internet?", ["Selle tõi Soome ettevõte.", "Pärast elanike mitut pöördumist vallale.", "Elanikud ehitasid selle ise."], 1,
      "«pärast seda, kui elanikud olid saatnud vallale mitu pöördumist»."),
    M("Miks kaalus vald kooli sulgemist?", ["Koolimaja oli halvas seisus.", "Õpetajaid ei olnud.", "Õpilasi oli alla neljakümne."], 2,
      "«sest õpilasi oli alla neljakümne»."),
    M("Mida elanikud kooli päästmiseks tegid?", ["kogusid allkirju ja tegid ettepaneku muuta kool ka kogukonnakeskuseks", "korjasid raha uue koolimaja jaoks", "kirjutasid ministrile"], 0,
      "«kogusid elanikud allkirju ja tegid vallale ettepaneku muuta kool ühtlasi kogukonnakeskuseks»."),
    T("Maie arvates piisab küla elus hoidmiseks elanike entusiasmist.", False,
      "«Tema sõnul ei piisa siiski ainult entusiasmist: maapiirkonnad vajavad ka riigi tuge»."),
   ]},
  grammar("Minevikukesksõnad -nud ja -tud täiendina",
   "Причастие на -nud — действительное («который сделал сам»): kolima → kolinud pere (переехавшая семья). Причастие на -tud/-dud — страдательное («который сделали»): maha jätma → mahajäetud talu (заброшенный хутор), sulgema → suletud kool. "
   "Важно: перед существительным эти причастия НЕ склоняются: suletud koolis, mahajäetud talust, maale kolinud peredele.", [
   G("Pere ostis küla servas ___ talu.", ["mahajäetud", "maha jäetud"], "Хутор бросили (его бросили) → страдательное -tud: mahajäetud.", "maha jätma"),
   G("Linnast maale ___ pered vajavad kiiret internetti.", ["kolinud"], "Семьи переехали сами → действительное -nud: kolinud.", "kolima"),
   M("Nad elavad ___ koolimajas.", ["renoveeritud", "renoveeritus", "renoveerituses"], 0,
     "Причастие -tud как определение не склоняется: renoveeritud koolimajas (в отремонтированном здании)."),
   M("Vald toetab maale elama ___ noori.", ["asunud", "asutud", "asuma"], 0,
     "Молодые поселились сами → -nud: elama asunud noored; партитив noori, а причастие не меняется."),
   G("Raamatukogu asub kaks aastat tagasi ___ vallamajas.", ["suletud"], "Здание закрыли → страдательное -tud: sulgema → suletud. Перед существительным в инессиве — без изменения.", "sulgema"),
  ], minutes=6),
  review("Итог урока. Главное в репортаже: деревня ожила благодаря удалённой работе; проблемы — транспорт, снег, интернет; школу спасли жители, превратив её в общинный центр; но без поддержки государства не обойтись. "
         "Типичная ловушка аудирования — числа: 8 жителей тогда, 30 сейчас, 9 детей. Записывайте числа сразу. "
         "Грамматика: kolinud pere (сами переехали), mahajäetud talu (его бросили); перед существительным -nud/-tud не склоняются."),
 ]})

# ---------------------------------------------------------------- d033 digiriik
L.append({
 "id": "d033", "day": 33, "version": 1, "skill": "kirjutamine",
 "title": "E-teenus ei töötanud", "title_ru": "Электронная услуга не сработала", "topic": "digiriik",
 "goal_ru": "Официальное письмо (около 140 слов) в городскую управу о сбое электронной услуги. Грамматика — союзы в сложном предложении: kuna, kuigi, et, kuni, enne kui.",
 "blocks": [
  vocab([
   ("e-teenus", "электронная услуга", "Peaaegu kõiki riigi teenuseid saab kasutada e-teenusena."),
   ("digiallkiri", "цифровая подпись", "Lepingu saab allkirjastada digiallkirjaga kodust lahkumata."),
   ("autentima", "аутентифицировать, подтверждать личность", "Portaali sisenemiseks tuleb end ID-kaardiga autentida."),
   ("taotlus", "заявление, ходатайство", "Taotlus tuleb esitada hiljemalt märtsi lõpuks."),
   ("tõrge", "сбой", "Süsteemis tekkis tõrge ja teenus ei olnud mitu tundi kättesaadav."),
   ("menetlema", "рассматривать (заявление, дело)", "Ametnik menetleb taotlust kümne tööpäeva jooksul."),
   ("andmekogu", "база данных (государственная)", "Riigi andmekogudes hoitakse infot elanike kohta."),
   ("pöörduma", "обращаться", "Probleemi korral pöörduge klienditoe poole."),
   ("tähtaega pikendama", "продлевать срок", "Linn otsustas taotluste tähtaega pikendada."),
  ]),
  short(
   "Mees: Appi, ma sisestasin kolm korda vale PIN-koodi ja nüüd on ID-kaart lukus.\n"
   "Naine: Ära muretse, PUK-koodiga saad selle lahti. See on koodiümbrikus, mille said kaardiga koos.\n"
   "Mees: Ümbrik on kuskil kodus sahtlis. Aga mul on vaja täna lepingule digiallkiri anda.\n"
   "Naine: Siis kasuta Smart-ID-d või Mobiil-ID-d. Kui sul neid ei ole, pead minema teenindusse ja uued koodid tellima.", [
   M("Miks ei saa mees ID-kaarti kasutada?", ["Kaart on aegunud.", "Ta sisestas kolm korda vale PIN-koodi.", "Ta kaotas kaardi."], 1,
     "«ma sisestasin kolm korda vale PIN-koodi ja nüüd on ID-kaart lukus»."),
   M("Mida on vaja kaardi lukust lahti tegemiseks?", ["PUK-koodi", "uut kaarti", "pangakaarti"], 0,
     "«PUK-koodiga saad selle lahti» — PUK-код в конверте с кодами."),
   M("Mida peab mees täna tegema?", ["minema arsti juurde", "andma lepingule digiallkirja", "uuendama passi"], 1,
     "«mul on vaja täna lepingule digiallkiri anda»."),
  ]),
  grammar("Sidesõnad: kuna, kuigi, et, kuni, enne kui",
   "kuna — так как (причина, часто в начале предложения): Kuna süsteemis oli tõrge, … (sest в начале предложения не ставится). "
   "kuigi — хотя: Kuigi proovisin mitu korda, … "
   "et — что / чтобы: Kirjutan, et küsida … "
   "kuni — пока (не), до тех пор пока: Oodake, kuni taotlus on menetletud. "
   "enne kui — прежде чем: Lugege tingimused läbi, enne kui nõustute. Перед придаточным всегда запятая.", [
   G("___ süsteemis oli tõrge, ei saanud ma taotlust esitada.", ["Kuna", "kuna"], "Причина в начале предложения → kuna. «Sest» в начало предложения не ставится."),
   G("Palun oodake, ___ teie taotlus on menetletud.", ["kuni"], "kuni — «пока не, до тех пор пока»: ждите, пока заявление не рассмотрят."),
   M("___ proovisin mitu korda, ei õnnestunud mul sisse logida.", ["Kuigi", "Sest", "Et"], 0,
     "Уступка «хотя пробовал — не получилось» → kuigi."),
   M("Lugege tingimused läbi, ___ nõusoleku annate.", ["enne kui", "pärast", "kuni"], 0,
     "«Прежде чем дадите согласие» → enne kui. «pärast» — послелог, придаточное им не вводят."),
   M("Kirjutan teile, ___ küsida tähtaja pikendamist.", ["et", "kuna", "kuigi"], 0,
     "Цель «чтобы спросить» → et + da-инфинитив: et küsida."),
  ], minutes=6),
  {"type": "phrases", "minutes": 5, "title": "Ametliku kirja väljendid",
   "instruction_ru": "Формулы официального письма: впишите или выберите — ответ проверится автоматически. Потом используйте их в письме. В официальном письме обращение «Teie» пишется с большой буквы.",
   "phrases": ["Lugupeetud … (Уважаемый …)", "Pöördun Teie poole seoses … (Обращаюсь к Вам в связи с …)", "Palun Teil … (Прошу Вас …)", "Oleksin tänulik, kui … (Был(а) бы признателен/льна, если …)", "Lisan kirjale … (Прилагаю к письму …)", "Ootan Teie vastust. (Жду Вашего ответа.)", "Lugupidamisega (С уважением)"],
   "tasks": [
    G("Pöördun Teie poole ___ kooli vastuvõtuga.", ["seoses"], "seoses + комитатив (-ga): seoses vastuvõtuga — в связи с приёмом."),
    G("___ kirjale kuvatõmmise veateatest.", ["Lisan", "lisan"], "Lisan kirjale … — прилагаю к письму …"),
    G("Oleksin väga ___, kui saaksite mind aidata.", ["tänulik"], "Oleksin tänulik, kui … — вежливая просьба в условном наклонении."),
    M("Milline lõpetus sobib ametlikku kirja?", ["Lugupidamisega", "Kallistades", "Tsau!"], 0,
      "Lugupidamisega — стандартное завершение официального письма. Kallistades — другу, Tsau — разговорное."),
   ]},
  {"type": "writing", "minutes": 16, "title": "Kirjutamine: ametlik kiri",
   "prompt_et": "Te soovisite registreerida oma lapse esimesse klassi linna e-teenuse kaudu. Viimasel päeval tekkis süsteemis tõrge ja te ei saanud taotlust esitada. Kirjutage linnavalitsuse haridusosakonnale ametlik kiri. Kirjutage:\n• mis juhtus;\n• paluge võimalust taotlus hiljem esitada;\n• küsige, kuidas saab taotluse esitada muul viisil.",
   "prompt_ru": "Первый текст письменной части — официальное письмо (около 140 слов). Обращение на «Вы» с большой буквы, без эмоций и разговорных слов. Опишите факты (дата, что именно не сработало), изложите просьбу и вопрос. Используйте хотя бы два союза из урока (kuna, kuigi, et).",
   "words": {"min": 120, "max": 160},
   "checklist": [
    "Официальное обращение: Lugupeetud …",
    "Первое предложение называет повод письма (Pöördun Teie poole seoses …)",
    "Факты: когда и что произошло, что вы пробовали сделать",
    "Чёткая просьба (Palun Teil … / Oleksin tänulik, kui …)",
    "Вопрос о другом способе подачи заявления",
    "Хотя бы два союза: kuna, kuigi, et",
    "Lugupidamisega + имя, 120–160 слов"
   ],
   "phrases": ["Lugupeetud …", "Pöördun Teie poole seoses …", "Kuigi proovisin …, …", "Kuna tähtaeg lõppes …, palun Teil …", "Lisan kirjale …", "Samuti sooviksin teada, kas …", "Ootan Teie vastust."],
   "model": "Lugupeetud haridusosakonna spetsialist\n\n"
    "Pöördun Teie poole seoses esimesse klassi vastuvõtu taotlusega.\n\n"
    "Soovisin 31. märtsil registreerida oma poja Marteni kooli linna e-teenuse kaudu. Kuigi proovisin mitu korda nii hommikul kui ka õhtul, ilmus pärast ID-kaardiga sisselogimist veateade ja taotlust ei olnud võimalik esitada. Lisan kirjale kuvatõmmise veateatest.\n\n"
    "Kuna taotluste esitamise tähtaeg lõppes samal päeval, palun Teil võimaldada mul taotlus esitada hiljem. Oleksin väga tänulik, kui minu poja taotlust saaks menetleda koos teiste taotlustega.\n\n"
    "Samuti sooviksin teada, kas taotlust on võimalik esitada digiallkirjastatult e-posti teel või paberil linnavalitsuse teenindussaalis.\n\n"
    "Ootan Teie vastust.\n\n"
    "Lugupidamisega\n"
    "Nimi Perekonnanimi"},
  review("Итог урока. Сравните письмо с образцом по чек-листу. Официальное письмо строится по схеме: повод → факты → просьба → вопрос → вежливое завершение. "
         "Союзы делают текст связным: Kuigi proovisin …, Kuna tähtaeg lõppes …, et küsida … Не забывайте запятую перед придаточным. "
         "Слова цифрового государства: e-teenus, digiallkiri, autentima, tõrge, taotlust menetlema."),
 ]})

# ---------------------------------------------------------------- d034 kunst ja looming
L.append({
 "id": "d034", "day": 34, "version": 1, "skill": "lugemine",
 "title": "Kui hallist seinast saab kunst", "title_ru": "Когда серая стена становится искусством", "topic": "kunst ja looming",
 "goal_ru": "Чтение в формате экзамена: соотнести утверждения с абзацами A–E и ответить на вопросы. Тема — настенные росписи и уличное искусство. Грамматика — управление глаголов (osalema milleski, sõltuma millestki, keskenduma millelegi).",
 "blocks": [
  vocab([
   ("seinamaaling", "настенная роспись, мурал", "Koolimaja otsaseinale valmis suur seinamaaling."),
   ("tänavakunst", "уличное искусство", "Tänavakunst toob kunsti välja muuseumide seinte vahelt."),
   ("avalik ruum", "общественное пространство", "Linn soovib avalikku ruumi elavamaks muuta."),
   ("teos", "произведение", "Kunstniku uus teos sai palju tähelepanu."),
   ("kavand", "эскиз, проект", "Elanikud said kavandite seast valida endale meelepärase."),
   ("silmatorkav", "бросающийся в глаза, заметный", "Kõige silmatorkavam muutus on toimunud väikelinnades."),
   ("ühetaoline", "однообразный, одинаковый", "Sarnased pildid võivad muuta linnad ühetaoliseks."),
   ("omanäoline", "самобытный, своеобразный", "Igal linnaosal peaks olema oma omanäoline ilme."),
   ("kultuuripärand", "культурное наследие", "Vanad seinamaalingud on osa linna kultuuripärandist."),
  ]),
  short(
   "Naine: Kas sa oled kunstimuuseumi uut näitust juba näinud?\n"
   "Mees: Veel mitte. Kas see on see, kus on ainult videoinstallatsioonid?\n"
   "Naine: Jah, aga see on palju huvitavam, kui ma arvasin. Pühapäeval on tasuta giidituur. Kas tuled kaasa?\n"
   "Mees: Pühapäeval ma ei saa, mul on õe sünnipäev. Aga reedel on muuseum lahti kella kaheksani, siis saaksime minna.\n"
   "Naine: Sobib, ainult et siis peame piletid ise ostma.", [
   M("Mis on uuel näitusel?", ["maalid", "videoinstallatsioonid", "fotod"], 1,
     "«Kas see on see, kus on ainult videoinstallatsioonid? — Jah»."),
   M("Miks ei saa mees pühapäeval minna?", ["Tal on trenn.", "Tal on õe sünnipäev.", "Muuseum on suletud."], 1,
     "«Pühapäeval ma ei saa, mul on õe sünnipäev»."),
   M("Mis on reedel külastamise puudus?", ["Muuseum sulgeb vara.", "Giidituuri ei ole ja piletid tuleb ise osta.", "Näitus on juba lõppenud."], 1,
     "«ainult et siis peame piletid ise ostma» — бесплатная экскурсия только в воскресенье."),
  ]),
  {"type": "reading", "minutes": 16, "title": "Lugemine",
   "instruction_et": "Lugege teksti. Millises lõigus (A–E) räägitakse järgmisest? Seejärel vastake küsimustele.",
   "instruction_ru": "Задание как на экзамене: сначала быстро прочитайте все абзацы и для каждого сформулируйте главную мысль одним словом (история, деньги, критика, участие, срок жизни). Затем соотносите утверждения.",
   "text": "Kui hallist seinast saab kunst\n\n"
    "A. Veel kümmekond aastat tagasi seostati tänavakunsti Eestis peamiselt grafitiga, mida peeti vandalismiks. Tänapäeval tellivad omavalitsused ise seinamaalinguid ja mitmes linnas on tekkinud terved vabaõhugaleriid. Eriti silmatorkav on muutus väikelinnades, kus nõukogudeaegsete korrusmajade hallid otsaseinad on muutunud värvikirevateks teosteks.\n\n"
    "B. Linnade jaoks on maalingud odav viis avalikku ruumi elavdada. Üks suur seinamaaling maksab tavaliselt vähem kui uus mänguväljak, kuid võib muuta terve tänava ilmet. Turismiettevõtjad on märganud, et maalinguid tullakse vaatama ka teistest linnadest, et neid pildistada ja sotsiaalmeediasse postitada. «Inimesed, kes muidu meie linnast lihtsalt läbi sõidaksid, peatuvad nüüd siin ja käivad ka kohvikus,» ütleb ühe väikelinna kultuurinõunik.\n\n"
    "C. Kõik ei ole siiski vaimustuses. Kriitikud leiavad, et maalingute valik sõltub liiga palju ametnike maitsest ja elanikelt küsitakse arvamust harva. Mõnikord ilmub kortermaja seinale teos, mis ei meeldi enamikule majaelanikest, kuigi just nemad näevad seda iga päev oma aknast. Kunstiajaloolane Eva Mets hoiatab ka, et liiga palju sarnaseid, «Instagrami jaoks tehtud» pilte võib muuta linna pigem ühetaoliseks kui omanäoliseks.\n\n"
    "D. Mitmes linnas on seetõttu hakatud elanikke kaasama juba kavandamise etapis. Kunstnikud tutvustavad oma kavandeid avalikel kohtumistel ja elanikud saavad hääletada, milline teos nende maja seinale tuleb. Ühes linnaosas maalisid kunstnikud seinale hoopis kohalike eakate lood, mille nad olid kogunud intervjuude käigus. Selline maaling ei ole lihtsalt kaunistus, vaid jutustab paiga ajaloost.\n\n"
    "E. Seinamaalingu eluiga on piiratud. Eesti kliimas pleegivad värvid päikese käes ja kooruvad külma tõttu ning paarikümne aasta pärast on enamik teoseid kadunud, kui neid ei restaureerita. Mõned kunstnikud peavad seda loomulikuks: tänavakunst ongi ajutine ja annab ruumi uutele autoritele. Teised leiavad, et väärtuslikumaid teoseid tuleks kaitsta samamoodi nagu muud kultuuripärandit.",
   "tasks": [
    M("Millises lõigus räägitakse maalingute majanduslikust kasust linnale?", ABC, 1,
      "B: «odav viis avalikku ruumi elavdada», туристы останавливаются и заходят в кафе."),
    M("Millises lõigus kirjeldatakse, kuidas elanikud saavad teose valikus kaasa rääkida?", ABC, 3,
      "D: «elanikud saavad hääletada, milline teos nende maja seinale tuleb»."),
    M("Millises lõigus on juttu sellest, et teosed ei säili igavesti?", ABC, 4,
      "E: «Seinamaalingu eluiga on piiratud … paarikümne aasta pärast on enamik teoseid kadunud»."),
    M("Millises lõigus kirjeldatakse, kuidas suhtumine tänavakunsti on muutunud?", ABC, 0,
      "A: раньше граффити считали вандализмом, теперь самоуправления сами заказывают росписи."),
    M("Millises lõigus tuuakse välja maalingute kriitika?", ABC, 2,
      "C: «Kõik ei ole siiski vaimustuses. Kriitikud leiavad …»."),
    T("Suur seinamaaling on tavaliselt kallim kui uus mänguväljak.", False,
      "B: «maksab tavaliselt vähem kui uus mänguväljak» — дешевле."),
    T("Eva Metsa arvates võivad sarnased maalingud muuta linna ühetaoliseks.", True,
      "C: «võib muuta linna pigem ühetaoliseks kui omanäoliseks»."),
    M("Mille poolest erines lõigus D kirjeldatud maaling teistest?", ["See oli kõige suurem.", "See põhines kohalike eakate lugudel.", "Selle maalisid lapsed."], 1,
      "D: «maalisid kunstnikud seinale hoopis kohalike eakate lood, mille nad olid kogunud intervjuude käigus»."),
   ]},
  grammar("Verbirektsioon: osalema milleski, sõltuma millestki",
   "Многие глаголы требуют определённого падежа, и он часто не совпадает с русским. Учите глагол сразу с вопросом: "
   "osalema milleski (участвовать в чём-то) — инессив -s; sõltuma millestki (зависеть от) — элатив -st; huvituma millestki (интересоваться чем) — элатив -st; "
   "keskenduma millelegi (сосредоточиться на) — аллатив -le; tutvuma millegagi (знакомиться с) — комитатив -ga; nõustuma millegagi (соглашаться с) — комитатив -ga.", [
   G("Paljud elanikud osalesid kavandi ___.", ["arutelus"], "osalema milleski → инессив: arutelu → arutelus.", "arutelu"),
   G("Kunstnik keskendub oma töös ___.", ["loodusele"], "keskenduma millelegi → аллатив: loodus → loodusele.", "loodus"),
   G("Maalingu eluiga sõltub ___.", ["ilmast"], "sõltuma millestki → элатив: ilm → ilmast (по-русски «от погоды»).", "ilm"),
   M("Kas olete uue näitusega juba ___?", ["tutvunud", "huvitunud", "osalenud"], 0,
     "tutvuma millegagi — знакомиться с чем-то: näitusega tutvunud. huvituma и osalema требуют других падежей."),
   M("Ta huvitub ___.", ["tänavakunstist", "tänavakunsti", "tänavakunstile"], 0,
     "huvituma millestki → элатив: tänavakunstist (интересуется уличным искусством)."),
  ], minutes=6),
  review("Итог урока. В задании на соотнесение помогает «ярлык» для каждого абзаца: A — история, B — деньги и туризм, C — критика, D — участие жителей, E — срок жизни. "
         "Ищите в абзаце синонимы слов из утверждения: «ei säili igavesti» = «eluiga on piiratud». "
         "Управление глаголов: osalema arutelus, sõltuma ilmast, keskenduma loodusele, tutvuma näitusega, huvituma kunstist."),
 ]})

# ---------------------------------------------------------------- d035 tööturg ja ränne (мини-пробный экзамен)
L.append({
 "id": "d035", "day": 35, "version": 1, "skill": "proovieksam",
 "title": "Väike proovieksam: tööturg ja ränne", "title_ru": "Мини-пробный экзамен: рынок труда и миграция", "topic": "tööturg ja ränne",
 "goal_ru": "Письмо, аудирование и чтение в сжатом виде по таймеру, тема — нехватка работников, иностранные специалисты и возвращение на родину. Итог пятой недели и повторение грамматики недели.",
 "blocks": [
  {"type": "intro", "minutes": 1, "title": "Reeglid",
   "text": "Работайте без словаря и подсказок, как на экзамене. Не открывайте расшифровку и образцы до конца урока. Порядок частей как на настоящем экзамене: письмо → аудирование → чтение. Аудиотекст звучит только один раз."},
  vocab([
   ("tööjõupuudus", "нехватка рабочей силы", "Tööjõupuudus on kõige teravam tervishoius ja ehituses."),
   ("välistööjõud", "иностранная рабочая сила", "Ettevõte kaalub välistööjõu palkamist."),
   ("tööluba", "разрешение на работу", "Tööloa saamine võib võtta mitu kuud."),
   ("ametiühing", "профсоюз", "Ametiühing nõuab töötajatele paremaid töötingimusi."),
   ("tagasipöörduja", "вернувшийся (на родину)", "Tagasipöördujatel aitab nõustaja leida tööd ja lasteaiakohta."),
   ("ajude äravool", "утечка мозгов", "Ajude äravool naaberriikidesse teeb tööandjatele muret."),
   ("elamisluba", "вид на жительство", "Ta kaalub alalise elamisloa taotlemist."),
  ], minutes=4),
  {"type": "writing", "minutes": 11, "title": "1. Kirjutamine (lühike)",
   "prompt_et": "Teie töökohta tuleb Saksamaalt uus kolleeg Leon. Kirjutage personalijuht Kadrile lühike kiri:\n• pakkuge end Leoni tugiisikuks;\n• kirjutage, mida te esimesel nädalal koos temaga teeksite;\n• küsige, millal Leon tööle tuleb.",
   "words": {"min": 60, "max": 90},
   "checklist": ["Обращение: Tere, Kadri!", "Предложение стать опорным лицом (tugiisik)", "Что вы сделаете в первую неделю — в условном наклонении (näitaksin, tutvustaksin)", "Вопрос о дате начала работы", "Прощание и подпись"],
   "phrases": ["Kuulsin, et …", "Oleksin hea meelega …", "Esimesel nädalal võiksin …", "Kas oskate öelda, millal …?", "Parimate soovidega"],
   "model": "Tere, Kadri!\n\nKuulsin, et meie osakonda tuleb Saksamaalt uus kolleeg Leon. Oleksin hea meelega tema tugiisik, sest olen ise kunagi teises riigis tööd alustanud ja tean, kui raske see on.\n\nEsimesel nädalal tutvustaksin talle kolleege ja meie töökorraldust ning näitaksin, kus on lähim pood ja bussipeatus. Võiksime koos ka lõunal käia.\n\nKas oskate öelda, millal Leon tööle tuleb?\n\nParimate soovidega\nNimi"},
  {"type": "listening", "minutes": 7, "title": "2. Kuulamine", "plays": 1,
   "instruction_ru": "Как первое задание на экзамене — текст звучит только ОДИН раз. Сначала прочитайте вопросы (1 минута).",
   "transcript":
    "Tere õhtust! Räägime täna tööturust. Statistikute hinnangul jääb Eestis lähiaastatel tööealisi inimesi järjest vähemaks. Juba praegu on tööandjatel raske leida töötajaid tervishoidu, ehitusse ja tööstusse.\n"
    "Tööandjate esindajad leiavad, et välistööjõu palkamine peaks olema lihtsam ja kiirem. Praegu võib tööloa saamine võtta mitu kuud. Ametiühingud on aga ettevaatlikumad. Nende sõnul ei tohi välistöötajate palkamine viia selleni, et kõigi palgad jäävad madalaks. Ametiühingud rõhutavad, et ka välistöötajatele tuleb maksta õiglast palka ja tagada samad töötingimused.\n"
    "Teine probleem on noorte lahkumine. Igal aastal lahkub Eestist mitu tuhat inimest, kõige sagedamini Soome või teistesse Põhjamaadesse. Samas on viimastel aastatel tagasipöördujaid olnud peaaegu sama palju kui lahkujaid. Paljud tulevad tagasi siis, kui neil on lapsed ja nad soovivad, et lapsed kasvaksid kodumaal. Tagasipöördujate jaoks on loodud nõustamisteenus, mis aitab leida tööd ja lasteaiakohta.\n"
    "Ekspertide hinnangul ei lahenda tööjõupuudust ükski meede üksi. Vaja on nii välistöötajaid ja tagasipöördujaid kui ka seda, et vanemad inimesed saaksid soovi korral kauem tööl käia.",
   "tasks": [
    M("Millistes valdkondades on töötajaid juba praegu raske leida?", ["tervishoius, ehituses ja tööstuses", "kaubanduses ja turismis", "hariduses ja kultuuris"], 0,
      "«raske leida töötajaid tervishoidu, ehitusse ja tööstusse»."),
    M("Mida soovivad tööandjate esindajad?", ["kõrgemaid makse", "et välistööjõu palkamine oleks lihtsam ja kiirem", "et noored ei lahkuks"], 1,
      "«välistööjõu palkamine peaks olema lihtsam ja kiirem»."),
    M("Mida kardavad ametiühingud?", ["et välismaalased ei õpi eesti keelt", "et kõigi palgad jäävad madalaks", "et töölubade saamine võtab kaua"], 1,
      "«ei tohi välistöötajate palkamine viia selleni, et kõigi palgad jäävad madalaks»."),
    T("Viimastel aastatel on Eestisse tagasi tulnud peaaegu sama palju inimesi, kui on lahkunud.", True,
      "«tagasipöördujaid olnud peaaegu sama palju kui lahkujaid»."),
    M("Millal tulevad paljud tagasi?", ["kui nad kaotavad välismaal töö", "kui nad lähevad pensionile", "kui neil on lapsed"], 2,
      "«Paljud tulevad tagasi siis, kui neil on lapsed»."),
    M("Mida arvavad eksperdid?", ["Tööjõupuuduse lahendab välistööjõud.", "Ükski meede ei lahenda probleemi üksi.", "Vanemad inimesed peaksid varem pensionile minema."], 1,
      "«ei lahenda tööjõupuudust ükski meede üksi» — нужны и иностранцы, и вернувшиеся, и пожилые работники."),
   ]},
  {"type": "reading", "minutes": 10, "title": "3. Lugemine",
   "instruction_ru": "Прочитайте текст и ответьте на вопросы. Время — 10 минут.",
   "text": "Kolmas aasta Tartus\n\n"
    "Portugallane Carlos tuli Tartusse kolm aastat tagasi ühe tarkvarafirma kutsel. «Firma aitas mul tööloa vormistada ja leidis esimeseks kuuks korteri. Paberimajandus oli lihtsam, kui ma kartsin,» meenutab ta.\n\n"
    "Raskemaks osutus hoopis kohanemine. Tööl räägiti inglise keelt, nii et esimesel aastal ei tundnud Carlos vajadust eesti keelt õppida. «Kolleegid olid sõbralikud, aga pärast tööd läksid kõik koju. Tundsin end üksildasena, eriti pimedal talvel,» räägib ta.\n\n"
    "Murrang toimus siis, kui Carlos hakkas mängima kohaliku jalgpalliklubi harrastajate võistkonnas. Treeningutel räägiti ainult eesti keelt ja ta pidi kiiresti õppima. Lisaks hakkas ta käima tasuta keelekursusel, mida riik pakub uussisserändajatele. Nüüd saab ta poes, arsti juures ja treeningul eesti keeles hakkama, kuigi tööl räägib endiselt peamiselt inglise keelt.\n\n"
    "Carlose sõnul võiksid tööandjad teha rohkem, et välistöötajad paremini lõimuksid. «Firma maksis minu lennupileti ja korteri, aga mitte keeletunde. Kui tööandja annaks keeleõppeks aega tööpäeva sees, õpiksid paljud palju kiiremini.»\n\n"
    "Praegu kaalub Carlos alalise elamisloa taotlemist. «Kui keegi küsib, miks ma siia jäin, vastan alati: inimeste ja looduse pärast. Kui eestlane on sinuga kord sõbraks saanud, on ta sõber kogu eluks.»",
   "tasks": [
    M("Milline oli Carlose kogemus paberimajandusega?", ["See oli lihtsam, kui ta kartis.", "See võttis aasta.", "Ta pidi kõik ise korraldama."], 0,
      "«Paberimajandus oli lihtsam, kui ma kartsin» — фирма помогла с разрешением и квартирой."),
    M("Miks ei õppinud Carlos esimesel aastal eesti keelt?", ["Tal ei olnud aega.", "Kursused olid liiga kallid.", "Tööl räägiti inglise keelt."], 2,
      "«Tööl räägiti inglise keelt, nii et esimesel aastal ei tundnud Carlos vajadust eesti keelt õppida»."),
    M("Mis aitas Carlosel eesti keelt õppida?", ["eesti tüdruksõber", "jalgpallitreeningud ja tasuta keelekursus", "töö eesti keeles"], 1,
      "«Treeningutel räägiti ainult eesti keelt» + «hakkas ta käima tasuta keelekursusel»."),
    T("Nüüd räägib Carlos ka tööl peamiselt eesti keelt.", False,
      "«kuigi tööl räägib endiselt peamiselt inglise keelt» — endiselt = по-прежнему."),
    M("Mida võiksid tööandjad Carlose arvates teha?", ["maksta suuremat palka", "anda keeleõppeks aega tööpäeva sees", "palgata ainult eesti keelt oskajaid"], 1,
      "«Kui tööandja annaks keeleõppeks aega tööpäeva sees, õpiksid paljud palju kiiremini»."),
   ]},
  grammar("Kordamine: 5. nädala grammatika",
   "Повторение тем недели: ma- и da-инфинитив, послелоги, падеж дополнения, причастия -nud/-tud, союзы, управление глаголов.", [
   G("Kolmandal kuul hakkas Carlos eesti keelt ___.", ["õppima"], "hakkama + ma-инфинитив: hakkas õppima.", "õppima"),
   G("Paljud noored lahkusid kõrgemate palkade ___.", ["tõttu", "pärast"], "Причина → родительный + tõttu (из-за более высоких зарплат)."),
   M("Ma ei leidnud esimesel kuul sobivat ___.", ["tööd", "töö", "töösse"], 0,
     "Отрицание → объект всегда в партитиве: ei leidnud tööd."),
   G("Eestisse ___ inimesed saavad tasuta nõustamist.", ["naasnud", "tagasi tulnud"], "Люди вернулись сами → действительное -nud: naasma → naasnud.", "naasma"),
   M("___ tööl räägitakse inglise keelt, õppis Carlos eesti keele ära.", ["Kuigi", "Kuna", "Et"], 0,
     "Уступка «хотя на работе говорят по-английски» → kuigi."),
   G("Palk sõltub töötaja ___.", ["kvalifikatsioonist"], "sõltuma millestki → элатив: kvalifikatsioon → kvalifikatsioonist.", "kvalifikatsioon"),
  ], minutes=4),
  review("Теперь откройте образцы и расшифровку. Проходной балл экзамена — 60% от общей суммы, и ни одна часть не может быть 0. "
         "Отметьте, в какой части результат ниже 60%: в следующем круге уделите ей больше внимания. "
         "Пятая неделя пройдена: энергетика, право, еда и сельское хозяйство, деревня, цифровое государство, искусство, рынок труда. Новые уроки приходят автоматически с обновлениями базы.",
         title="Tulemus"),
 ]})
