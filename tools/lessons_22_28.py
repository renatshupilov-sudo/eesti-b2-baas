# -*- coding: utf-8 -*-
# Уроки 22–28 (неделя 4, 06.12.2026): природа, экология, наука, культура и история, деньги,
# спорт, язык и идентичность. Все тексты учебные, имена, названия и цифры вымышлены.
from lessons_15_21 import M, T, G, vocab, short, grammar, review

L = []

# ---------------------------------------------------------------- d022 loodus (длинный текст)
L.append({
 "id": "d022", "day": 22, "version": 1, "skill": "kuulamine",
 "title": "Hunt, karu ja ilves meie kõrval", "title_ru": "Волк, медведь и рысь рядом с нами", "topic": "loodus",
 "goal_ru": "Длинное аудирование (около 6 минут): радиоинтервью с зоологом о крупных хищниках в Эстонии. Грамматика — причастия настоящего времени -v и -tav (kasvav, kaitstav).",
 "blocks": [
  vocab([
   ("suurkiskja", "крупный хищник", "Eestis elab kolm liiki suurkiskjaid: hunt, karu ja ilves."),
   ("asurkond", "популяция", "Hundi asurkond on viimastel aastatel püsinud stabiilsena."),
   ("seire", "мониторинг (природы)", "Seire põhjal saab hinnata, kui palju loomi metsas elab."),
   ("küttima", "добывать на охоте, отстреливать", "Igal aastal lubatakse küttida kindel arv hunte."),
   ("murdma (looma)", "задрать (о хищнике)", "Ilves murdis öösel kaks lammast."),
   ("hüvitis", "компенсация", "Riik maksab loomapidajale hüvitist, kui kiskjad tekitavad kahju."),
   ("kaitsemeede", "мера защиты", "Elektrikarjus on üks tõhusamaid kaitsemeetmeid."),
   ("pelglik", "пугливый, осторожный", "Karu on tavaliselt pelglik ja väldib inimest."),
   ("arvukus", "численность", "Metssigade arvukus on pärast haigust vähenenud."),
  ]),
  {"type": "listening", "minutes": 22, "title": "Raadiointervjuu: suurkiskjad Eesti metsades", "plays": 2,
   "instruction_et": "Kuulake intervjuud kaks korda ja vastake küsimustele.",
   "instruction_ru": "Длинный текст (около 6 минут): сначала 1–2 минуты на чтение вопросов. Во время первого прослушивания отмечайте ответы, во время второго — проверяйте. Вопросы идут в порядке текста.",
   "transcript":
    "Ajakirjanik: Tere, head kuulajad! Täna räägime loomadest, keda enamik meist pole looduses kunagi näinud, kuid kelle kohta on peaaegu igaühel oma arvamus. Stuudios on zooloog Andres Lepp, kes on suurkiskjaid uurinud üle kahekümne aasta. Tere tulemast!\n"
    "Andres: Tere! Aitäh kutsumast.\n"
    "Ajakirjanik: Alustame lihtsast küsimusest. Millised suurkiskjad Eestis elavad?\n"
    "Andres: Meil on kolm liiki: hunt, pruunkaru ja ilves. Võrreldes paljude Lääne-Euroopa riikidega on meie olukord erakordne. Näiteks Saksamaal ja Prantsusmaal hävitati hundid juba ammu peaaegu täielikult ning alles viimastel aastakümnetel on nad sinna tagasi jõudnud. Eestis ei ole need loomad kunagi päris kadunud.\n"
    "Ajakirjanik: Miks just Eestis?\n"
    "Andres: Peamiselt seetõttu, et meil on palju metsa ja inimasustus on hõre. Üle poole Eesti maismaast on metsa all. Lisaks on meil pikk jahipidamise traditsioon, nii et asurkondi on jälgitud juba pikka aega. Igal talvel loendatakse jälgi lumel, kogutakse jahimeeste vaatlusi ning osale loomadele pannakse ka GPS-kaelus. Selle seire põhjal otsustatakse, mitu looma võib järgmisel hooajal küttida.\n"
    "Ajakirjanik: Paljud kuulajad küsivad, kas metsas on ohtlik käia.\n"
    "Andres: Lühike vastus on: ei ole. Karu on tegelikult väga pelglik loom. Ta kuuleb ja haistab inimest ammu enne, kui inimene teda märkab, ning lahkub tavaliselt vaikselt. Viimase poolsaja aasta jooksul on karu Eestis inimest rünnanud vaid üksikutel juhtudel ja peaaegu alati oli tegu kas emakaruga, kelle pojad olid lähedal, või haavatud loomaga. Hundid väldivad inimest veelgi rohkem. Kui liigute metsas rääkides ega hiili vaikselt, näete karu suure tõenäosusega ainult tema jälgede järgi.\n"
    "Ajakirjanik: Ja kui siiski kohtute?\n"
    "Andres: Siis tuleb jääda rahulikuks. Ärge jookske, sest põgenemine võib äratada looma jahiinstinkti. Rääkige rahuliku häälega ja taganege aeglaselt sinnapoole, kust tulite. Karule ei tohi kunagi läheneda, isegi kui ta tundub sõbralik. Hea foto ei ole seda riski väärt.\n"
    "Ajakirjanik: Kõige rohkem pingeid tekitavad aga hundid ja lambakasvatus.\n"
    "Andres: Täpselt nii. Viimastel aastatel on lambakasvatus Eestis laienenud, ja kui lambad on öösel karjamaal ilma kaitseta, on nad hundile kerge saak. Mõnes vallas murdsid hundid ühe suve jooksul mitusada lammast. Sellistel juhtudel on loomapidaja viha täiesti mõistetav.\n"
    "Ajakirjanik: Mida saab teha?\n"
    "Andres: Riik maksab kahjude eest hüvitist, aga hüvitis ei ole lahendus, vaid pigem plaaster. Palju tõhusamad on ennetavad kaitsemeetmed. Kõige paremini toimib korralik elektrikarjus, mis on piisavalt kõrge ja mille alumine traat on maapinna lähedal, et hunt ei saaks alt läbi pugeda. Selle rajamiseks saab taotleda toetust. Mõnes riigis kasutatakse ka karjavalvekoeri, kes elavad koos lammastega ja peletavad kiskjad eemale. Eestis on neid koeri veel vähe, aga huvi kasvab.\n"
    "Ajakirjanik: Kas ei oleks lihtsam hunte rohkem küttida?\n"
    "Andres: See tundub loogiline, aga mitmed uuringud näitavad, et alati see ei aita. Kui karjas lastakse maha kogenud vanaloomad, lagunevad hundikarjad. Noored hundid, kes pole veel õppinud metsloomi jahtima, ründavad siis sageli just kergemat saaki ehk koduloomi. Seega võib liigne küttimine probleemi hoopis süvendada. Küttimine on vajalik, et asurkond ei kasvaks liiga suureks, kuid see peab põhinema teadusandmetel, mitte emotsioonidel.\n"
    "Ajakirjanik: Miks me üldse peaksime suurkiskjaid kaitsma?\n"
    "Andres: Neil on looduses oluline roll. Hundid ja ilvesed hoiavad kontrolli all metskitsede, põtrade ja metssigade arvukust. Kui sõralisi on liiga palju, söövad nad noori puid ja metsa uuenemine aeglustub. Hundid murravad sageli just haigeid ja nõrku loomi, mistõttu nad aitavad ka haiguste levikut piirata. Minu arvates on veel üks põhjus: need loomad on osa meie loodusest ja kultuurist. Mõelge, kui palju on eesti muinasjuttudes karusid ja hunte.\n"
    "Ajakirjanik: Viimane küsimus. Mida peaks tavaline inimene meeles pidama?\n"
    "Andres: Kõige olulisem on mitte toita metsloomi ja hoida prügi kinni, eriti maakodudes. Kui karu harjub, et inimeste juures leidub kerget toitu, hakkab ta tulema üha lähemale ja siis tekivad tõesti probleemid. Ja kui näete hunti või karu, andke sellest teada keskkonnaametile. Iga vaatlus aitab teadlastel paremini mõista, kuidas need loomad meie kõrval elavad.\n"
    "Ajakirjanik: Suur tänu, Andres Lepp!\n"
    "Andres: Aitäh!",
   "tasks": [
    M("Mis teeb Eesti olukorra Lääne-Euroopaga võrreldes eriliseks?", ["Eestis ei kütita suurkiskjaid.", "Eestis ei ole suurkiskjad kunagi päris kadunud.", "Eestisse on hundid toodud tagasi Saksamaalt."], 1,
      "«Eestis ei ole need loomad kunagi päris kadunud» — в отличие от Германии и Франции, где волков почти истребили."),
    M("Miks on suurkiskjad Eestis säilinud?", ["Jahipidamine on keelatud.", "Loomi toidetakse talvel.", "Metsa on palju ja asustus on hõre."], 2,
      "«meil on palju metsa ja inimasustus on hõre». Охота, наоборот, есть — и давно."),
    T("Seire käigus pannakse mõnele loomale GPS-kaelus.", True,
      "«osale loomadele pannakse ka GPS-kaelus» — osa = часть, некоторые."),
    M("Mida teeb karu tavaliselt, kui ta inimest kuuleb?", ["Ta lahkub vaikselt.", "Ta tuleb uudistama.", "Ta jääb paigale."], 0,
      "«Ta kuuleb ja haistab inimest … ning lahkub tavaliselt vaikselt»."),
    M("Millistel juhtudel on karu inimest rünnanud?", ["kui inimene oli metsas üksi", "kui emakaru pojad olid lähedal või loom oli haavatud", "kui loomal oli talvel nälg"], 1,
      "«peaaegu alati oli tegu kas emakaruga, kelle pojad olid lähedal, või haavatud loomaga»."),
    M("Mida ei tohi karuga kohtudes teha?", ["rääkida rahuliku häälega", "aeglaselt taganeda", "joosta"], 2,
      "«Ärge jookske, sest põgenemine võib äratada looma jahiinstinkti». Говорить спокойно и медленно отступать — как раз советуют."),
    T("Andrese arvates on lambakasvatajate viha arusaamatu.", False,
      "«Sellistel juhtudel on loomapidaja viha täiesti mõistetav» — mõistetav = понятный."),
    M("Mida arvab Andres hüvitisest?", ["See on liiga väike.", "See ei lahenda probleemi.", "Seda ei maksta kõigile."], 1,
      "«hüvitis ei ole lahendus, vaid pigem plaaster» — заплатка, а не решение."),
    M("Mis on Andrese sõnul kõige tõhusam kaitse?", ["korralik elektrikarjus", "öine valve", "suurem küttimine"], 0,
      "«Kõige paremini toimib korralik elektrikarjus»."),
    M("Miks võib liigne küttimine probleemi süvendada?", ["Hundid muutuvad julgemaks ja tulevad linna.", "Hundid rändavad naaberriikidesse.", "Karjad lagunevad ja noored hundid ründavad koduloomi."], 2,
      "«lagunevad hundikarjad. Noored hundid, kes pole veel õppinud metsloomi jahtima, ründavad siis sageli … koduloomi»."),
    M("Mis juhtub, kui sõralisi on liiga palju?", ["Metsa uuenemine aeglustub.", "Hundid kaovad.", "Ilveseid tuleb juurde."], 0,
      "«söövad nad noori puid ja metsa uuenemine aeglustub» — sõralised = копытные (косули, лоси, кабаны)."),
    T("Hundid murravad enamasti kõige tugevamaid loomi.", False,
      "«Hundid murravad sageli just haigeid ja nõrku loomi» — больных и слабых, а не сильных."),
    M("Mida peaks tavaline inimene tegema?", ["toitma metsloomi talvel", "hoidma prügi kinni ja teatama vaatlustest keskkonnaametile", "vältima metsas käimist"], 1,
      "«mitte toita metsloomi ja hoida prügi kinni … andke sellest teada keskkonnaametile»."),
   ]},
  grammar("Olevikukesksõnad: -v ja -tav",
   "Причастие настоящего времени. -v (действительное, «который сам делает»): основа ma-инфинитива + -v: kasvama → kasvav (растущий), lahkuma → lahkuv, elama → elav. "
   "-tav/-dav (страдательное, «который делают / можно делать»): возьмите форму на -tud/-dud и замените окончание на -tav/-dav: kaitstud → kaitstav (охраняемый), tehtud → tehtav, söödud → söödav (съедобный), loetud → loetav. "
   "В роли определения причастие согласуется с существительным: kasvava asurkonna, kaitstavaid liike.", [
   G("Ilves on Eestis ___ liik.", ["kaitstav"], "kaitsma → kaitstud → kaitstav: охраняемый (его охраняют) → страдательное -tav.", "kaitsma"),
   G("___ hundiasurkond tekitab lambakasvatajatele muret.", ["Kasvav", "kasvav"], "kasvama → kasvav: растущая (сама растёт) → действительное -v.", "kasvama"),
   G("Metsas ___ inimene peaks olema tähelepanelik.", ["liikuv"], "liikuma → liikuv: движущийся, тот, кто ходит по лесу.", "liikuma"),
   M("Neid seeni võib süüa — need on ___ seened.", ["söödavad", "söövad", "sööjad"], 0,
     "söödud → söödav (съедобный), мн. ч. söödavad. «söövad» — глагол «едят», «sööjad» — «едоки»."),
   M("Järgmisel aastal ___ tööd on juba planeeritud.", ["tehtavad", "tegevad", "tehtud"], 0,
     "tehtav — «которые будут делаться» (страдательное настоящего времени). tehtud — уже сделанные, что противоречит «järgmisel aastal»."),
  ], minutes=6),
  review("Итог урока. Главные мысли интервью: крупные хищники в Эстонии не исчезали; медведь пуглив; лучшая защита овец — электроизгородь, а не только компенсации; бездумный отстрел может навредить. "
         "В длинном тексте ответы идут по порядку: отметьте ключевое слово вопроса (hüvitis, küttimine, sõralised) и ждите его в речи. "
         "Грамматика: -v — тот, кто делает сам (kasvav), -tav — то, что делают (kaitstav)."),
 ]})

# ---------------------------------------------------------------- d023 keskkond ja kliima
L.append({
 "id": "d023", "day": 23, "version": 1, "skill": "lugemine",
 "title": "Läänemeri ootab tegusid", "title_ru": "Балтийское море ждёт действий", "topic": "keskkond ja kliima",
 "goal_ru": "Чтение научно-популярной статьи о загрязнении Балтийского моря. Грамматика — отглагольные существительные на -mine и -us, типичные для газетного стиля.",
 "blocks": [
  vocab([
   ("vetikaõitsemine", "цветение водорослей", "Kuumal suvel algas rannikul ulatuslik vetikaõitsemine."),
   ("reostus", "загрязнение", "Põllumajandusest pärit reostus jõuab jõgede kaudu merre."),
   ("väetis", "удобрение", "Liigne väetis uhutakse vihmaga põldudelt kraavidesse."),
   ("hapnikuvaegus", "нехватка кислорода", "Merepõhjas on hapnikuvaegus tekitanud nn surnud tsoone."),
   ("reovesi", "сточные воды", "Uus puhastusjaam puhastab kogu linna reovee."),
   ("ökosüsteem", "экосистема", "Läänemere ökosüsteem on väga tundlik."),
   ("taastuma", "восстанавливаться", "Meri taastub aeglaselt, sest vesi vahetub harva."),
   ("piiriülene", "трансграничный", "Mere kaitse on piiriülene probleem, mida üks riik üksi ei lahenda."),
   ("leevendama", "смягчать, ослаблять", "Märgalade rajamine aitab reostust leevendada."),
  ]),
  short(
   "Naine: Kas sa lähed homme randa? Ilm tuleb jälle palav.\n"
   "Mees: Tahtsin küll, aga terviseamet soovitab meie rannas praegu mitte ujuda. Vees on sinivetikad.\n"
   "Naine: Oi, kas need on ohtlikud?\n"
   "Mees: Eriti lastele ja koertele. Need võivad tekitada nahalöövet ja kõhuhädasid. Kui vesi on roheline ja hägune, on parem mitte minna.\n"
   "Naine: Siis sõidame parem järve äärde. Seal oli vesi viimase proovi järgi puhas.", [
   M("Miks ei soovitata homme rannas ujuda?", ["Vesi on liiga külm.", "Vees on sinivetikad.", "Rand on remondis."], 1,
     "«terviseamet soovitab meie rannas praegu mitte ujuda. Vees on sinivetikad»."),
   M("Kellele on sinivetikad mehe sõnul eriti ohtlikud?", ["lastele ja koertele", "eakatele", "kaluritele"], 0,
     "«Eriti lastele ja koertele»."),
   M("Mida nad lõpuks otsustavad?", ["jääda koju", "minna basseini", "sõita järve äärde"], 2,
     "«Siis sõidame parem järve äärde» — там вода по последней пробе чистая."),
  ]),
  {"type": "reading", "minutes": 16, "title": "Lugemine",
   "instruction_et": "Lugege artiklit ja vastake küsimustele.",
   "instruction_ru": "Сначала прочитайте текст целиком, затем отвечайте. Ответы идут в порядке текста. Обращайте внимание на слова-противопоставления: ei … vaid, siiski, samas.",
   "text": "Läänemeri ootab tegusid\n\n"
    "Läänemeri on üks maailma noorimaid ja samal ajal reostunumaid meresid. Kuna see on madal ja peaaegu suletud, vahetub vesi Taani väinade kaudu väga aeglaselt: kogu veemassi uuenemiseks kulub umbes kolmkümmend aastat. Seetõttu jääb kõik, mis merre jõuab, sinna pikaks ajaks.\n\n"
    "Suurim probleem ei ole tänapäeval naftareostus ega prügi, vaid liigsed toitained, eelkõige lämmastik ja fosfor. Need pärinevad peamiselt põllumajandusest ja asulate reoveest. Toitainete rohkus põhjustab vetikate vohamist. Kui vetikad surevad ja vajuvad põhja, kulub nende lagunemiseks palju hapnikku. Nii tekivad merepõhjas alad, kus kalad ja teised organismid elada ei saa. Teadlased nimetavad neid surnud tsoonideks ning nende pindala on viimase sajandi jooksul mitu korda suurenenud.\n\n"
    "Häid uudiseid on siiski ka. Pärast seda, kui Läänemere-äärsed riigid ehitasid kaasaegsed reoveepuhastid, on linnadest pärit reostus oluliselt vähenenud. Eesti suuremates linnades puhastatakse reovett tänapäeval nii põhjalikult, et sealt merre jõudva fosfori hulk on paarikümne aastaga kahanenud mitu korda. «Linnade osas oleme teinud suure töö. Nüüd on järg põllumajanduse käes,» ütleb mereökoloog Kadri Tamm.\n\n"
    "Põllumajanduses on lahendusi mitu. Väetist saab kasutada täpsemalt, arvestades mulla tegelikku vajadust. Põldude ja kraavide vahele saab jätta taimestatud puhvervööndi, mis seob osa toitainetest enne, kui need vette jõuavad. Ka väikeste märgalade rajamine aitab vett puhastada. Tamme sõnul on probleem selles, et need meetmed maksavad ja põllumees ei näe tulu kohe. «Seepärast peavad toetused olema üles ehitatud nii, et loodust säästev tegutsemine oleks ka majanduslikult mõistlik,» märgib ta.\n\n"
    "Kliimamuutus teeb olukorra keerulisemaks. Soojemas vees kasvavad vetikad kiiremini ning sagedasemad paduvihmad uhuvad põldudelt jõgedesse rohkem toitaineid. Mõned teadlased hoiatavad, et isegi kui reostus lõpeks täna, kuluks mere taastumiseks aastakümneid.\n\n"
    "Tamm ei pea olukorda siiski lootusetuks. «Läänemeri on näidanud, et ta suudab taastuda, kui talle selleks võimalus anda. Merikotkas ja hallhüljes olid kunagi väljasuremise äärel, nüüd on nende arvukus taas kasvanud. See näitab, et rahvusvaheline koostöö toimib.»",
   "tasks": [
    M("Miks jääb reostus Läänemerre kauaks?", ["Meri on väga sügav.", "Meri on madal ja vesi vahetub aeglaselt.", "Merre voolab vähe jõgesid."], 1,
      "«Kuna see on madal ja peaaegu suletud, vahetub vesi … väga aeglaselt» — около 30 лет."),
    M("Mis on teksti järgi tänapäeval Läänemere suurim probleem?", ["naftareostus", "prügi", "liigsed toitained"], 2,
      "«Suurim probleem ei ole … naftareostus ega prügi, vaid liigsed toitained» — конструкция ei … ega …, vaid …"),
    M("Kuidas tekivad surnud tsoonid?", ["Surnud vetikate lagunemine kulutab põhjas hapnikku.", "Kalu püütakse liiga palju.", "Vesi muutub liiga soolaseks."], 0,
      "«Kui vetikad surevad ja vajuvad põhja, kulub nende lagunemiseks palju hapnikku. Nii tekivad … alad»."),
    T("Surnud tsoonide pindala on viimase saja aastaga vähenenud.", False,
      "«nende pindala on viimase sajandi jooksul mitu korda suurenenud» — увеличилась, а не уменьшилась."),
    T("Eesti linnadest merre jõudva fosfori hulk on märgatavalt vähenenud.", True,
      "«merre jõudva fosfori hulk on paarikümne aastaga kahanenud mitu korda» — kahanema = уменьшаться."),
    M("Mida tähendab Kadri Tamme lause «Nüüd on järg põllumajanduse käes»?", ["Põllumajandus on probleemi juba lahendanud.", "Nüüd peab oma osa tegema põllumajandus.", "Põllumajandus ei saa midagi muuta."], 1,
      "«järg on kellegi käes» — «теперь очередь за кем-то»: города своё сделали, теперь очередь сельского хозяйства."),
    M("Miks ei võta põllumehed meetmeid alati kasutusele?", ["Meetmed on keelatud.", "Nad ei tea meetmetest midagi.", "Meetmed maksavad ja tulu ei tule kohe."], 2,
      "«need meetmed maksavad ja põllumees ei näe tulu kohe»."),
    M("Kuidas mõjutab kliimamuutus Läänemerd?", ["Vetikad kasvavad kiiremini ja vihmad uhuvad rohkem toitaineid merre.", "Meri muutub külmemaks.", "Toitaineid jõuab merre vähem."], 0,
      "«Soojemas vees kasvavad vetikad kiiremini ning sagedasemad paduvihmad uhuvad … rohkem toitaineid»."),
    M("Mida näitab merikotka ja hallhülge näide?", ["et neid loomi tuleb küttida", "et meri suudab taastuda ja koostöö toimib", "et olukord on lootusetu"], 1,
      "«nüüd on nende arvukus taas kasvanud. See näitab, et rahvusvaheline koostöö toimib»."),
   ]},
  grammar("Tegevusnimed: -mine ja -us",
   "В газетном и научном стиле вместо глагола часто используют существительное. -mine — сам процесс: основа ma-инфинитива + -mine: puhastama → puhastamine, kaitsma → kaitsmine, rajama → rajamine. "
   "Склонение: родительный -mise (kaitsmise), партитив -mist (rajamist). "
   "-us — чаще результат или явление: reostama → reostus (загрязнение), kasvama → kasv (рост), muutma → muutus (изменение).", [
   G("Reovee ___ on Eesti linnades hästi korraldatud.", ["puhastamine"], "Процесс → -mine: puhastama → puhastamine. Это подлежащее, поэтому именительный падеж.", "puhastama"),
   G("Konverentsil räägiti mere ___ võimalustest.", ["kaitsmise"], "Возможности ЧЕГО → родительный: kaitsmine → kaitsmise (-mine → -mise).", "kaitsma"),
   G("Teadlased toetavad märgalade ___.", ["rajamist"], "toetama требует партитива (toetan ideed): rajamine → rajamist.", "rajama"),
   M("Läänemere ___ on suur probleem. (явление, результат)", ["reostus", "reostaja", "reostav"], 0,
     "reostus — загрязнение как явление. reostaja — загрязнитель (кто), reostav — загрязняющий (причастие)."),
   M("Sõnast «kasutama» tuleb tegevusnimi:", ["kasutamine", "kasutumine", "kasutmine"], 0,
     "Основа ma-инфинитива сохраняется целиком: kasutama → kasuta- + -mine = kasutamine."),
  ]),
  review("Итог урока. Логика статьи: проблема (лишние питательные вещества → водоросли → нехватка кислорода) → что уже сделано (очистка сточных вод) → что ещё нужно (сельское хозяйство) → осложнение (климат) → надежда (орлан и серый тюлень). "
         "Такую схему «проблема — решение — вывод» полезно узнавать в любом тексте экзамена. "
         "В газетном стиле много слов на -mine: reovee puhastamine, märgalade rajamine — учитесь видеть за ними глагол."),
 ]})

# ---------------------------------------------------------------- d024 teadus ja tehnoloogia
L.append({
 "id": "d024", "day": 24, "version": 1, "skill": "kirjutamine",
 "title": "Kas terviseandmeid tasub teadusele jagada?", "title_ru": "Стоит ли делиться данными о здоровье с наукой", "topic": "teadus ja tehnoloogia",
 "goal_ru": "Письмо-рассуждение (около 180 слов) о науке и защите данных. Грамматика — глаголы с приставкой-наречием (läbi viima, välja töötama, tagasi võtma).",
 "blocks": [
  vocab([
   ("teadustöö", "научная работа, исследования", "Teadustöö rahastamine on viimastel aastatel kasvanud."),
   ("andmekaitse", "защита данных", "Andmekaitse reeglid määravad, kes võib isikuandmeid töödelda."),
   ("isikuandmed", "персональные данные", "Terviseandmed on eriti tundlikud isikuandmed."),
   ("nõusolek", "согласие", "Uuringus osalemiseks on vaja kirjalikku nõusolekut."),
   ("kodeerima", "кодировать, обезличивать", "Andmed kodeeritakse, et uurija ei näeks inimese nime."),
   ("avastus", "открытие", "Teadlaste avastus aitab haigust varem diagnoosida."),
   ("lekkima", "утекать (о данных)", "Häkkerirünnaku järel lekkisid tuhanded paroolid."),
   ("ennetama", "предупреждать, предотвращать", "Geeniandmed võivad aidata haigusi ennetada."),
   ("väärkasutus", "злоупотребление, неправомерное использование", "Seadus peab kaitsma andmeid väärkasutuse eest."),
  ]),
  short(
   "Naine: Kujuta ette, mulle pakuti võimalust liituda ühe suure terviseuuringuga. Vastutasuks saaksin teada oma pärilikest terviseriskidest.\n"
   "Mees: Ja kas liitud?\n"
   "Naine: Mõtlen veel. Ühelt poolt on huvitav teada, kas mul on mõne haiguse risk suurem. Teiselt poolt ei taha ma, et mu andmed kuhugi lekiksid.\n"
   "Mees: Minu teada andmed kodeeritakse ja teadlased ei näe nimesid. Ma ise liitusin juba kolm aastat tagasi.\n"
   "Naine: Siis loen enne otsustamist tingimused hoolikalt läbi.", [
   M("Mida naisele pakuti?", ["uut töökohta laboris", "võimalust liituda terviseuuringuga", "tasuta arstivisiiti"], 1,
     "«mulle pakuti võimalust liituda ühe suure terviseuuringuga»."),
   M("Mis teeb naise murelikuks?", ["et tema andmed võivad lekkida", "et uuring on kallis", "et ta peab arsti juurde minema"], 0,
     "«ei taha ma, et mu andmed kuhugi lekiksid»."),
   M("Mida naine enne otsustamist teeb?", ["küsib arstilt nõu", "loeb tingimused hoolikalt läbi", "ootab kolm aastat"], 1,
     "«Siis loen enne otsustamist tingimused hoolikalt läbi». Три года назад присоединился мужчина."),
  ]),
  grammar("Ühendverbid: läbi viima, välja töötama",
   "Многие глаголы состоят из глагола и частицы-наречия, и вместе у них новое значение: läbi viima (проводить), välja töötama (разрабатывать), tagasi võtma (отзывать), kokku leppima (договориться), ette nägema (предусматривать). "
   "В главном предложении частица стоит после глагола, часто в конце: Ülikool viis uuringu läbi. "
   "В придаточном (et, kas, kui) и после модального глагола частица идёт перед глаголом в конце: …, et ülikool uuringu läbi viis; Ülikool tahab uuringu läbi viia.", [
   G("Ülikool viis eelmisel aastal ___ suure terviseuuringu.", ["läbi"], "läbi viima — проводить (исследование, опрос)."),
   G("Osaleja võib oma nõusoleku igal ajal ___ võtta.", ["tagasi"], "tagasi võtma — отозвать (согласие, заявление)."),
   G("Teadlased töötasid ___ uue testi, mis leiab haiguse varem.", ["välja"], "välja töötama — разработать."),
   M("Seadus ___ ette, et andmeid võib kasutada ainult teadustööks.", ["näeb", "vaatab", "teeb"], 0,
     "ette nägema — предусматривать: Seadus näeb ette … (закон предусматривает)."),
   M("Vali õige sõnajärg: «Ma ei tea, …»", ["kas nad uuringu läbi viisid", "kas nad viisid läbi uuringu", "kas läbi nad uuringu viisid"], 0,
     "В придаточном предложении глагол уходит в конец, частица — прямо перед ним: … uuringu läbi viisid."),
  ], minutes=6),
  {"type": "writing", "minutes": 17, "title": "Kirjutamine: arvamuskirjutis",
   "prompt_et": "Paljud teadusuuringud vajavad inimeste terviseandmeid. Kirjutage arvamuskirjutis teemal «Kas oma terviseandmeid tasub teadusele jagada?». Kirjutage:\n• millist kasu võib andmete jagamine tuua;\n• milliseid riske te näete;\n• millistel tingimustel oleksite ise valmis oma andmeid jagama.",
   "prompt_ru": "Второй текст письменной части (около 180 слов). Структура: вступление → польза → риски → ваше условие → вывод. Обязательно выразите собственное мнение и оставьте 3 минуты на проверку.",
   "words": {"min": 160, "max": 200},
   "checklist": [
    "Есть заголовок и вступление, где понятна тема",
    "Раскрыты все три пункта задания, каждый — в отдельном абзаце",
    "Собственное мнение выражено ясно (minu arvates, olen veendunud, et …)",
    "Минимум три связки: esiteks / teiseks, samas, lisaks, seetõttu",
    "Хотя бы один глагол с частицей (läbi viima, tagasi võtma, välja töötama)",
    "Последний абзац — вывод (Kokkuvõtteks …)",
    "160–200 слов"
   ],
   "phrases": ["Tänapäeval …", "Esiteks …, teiseks …", "Samas ei tohi alahinnata …", "Lisaks sellele …", "Mina oleksin valmis …, kui …", "Kokkuvõtteks arvan, et …"],
   "model": "Kas oma terviseandmeid tasub teadusele jagada?\n\n"
    "Tänapäeva meditsiin areneb kiiresti ja suur osa avastustest põhineb andmetel. Mida rohkem inimesi uuringutes osaleb, seda täpsemad on tulemused. Seetõttu küsitakse meilt üha sagedamini, kas oleme nõus oma terviseandmeid teadusele andma.\n\n"
    "Andmete jagamisest võib olla palju kasu. Esiteks aitavad suured andmekogud leida haiguste põhjuseid ja välja töötada uusi ravimeid. Teiseks võib inimene ise saada teavet oma terviseriskide kohta ja haigusi varem ennetada. Sellest võidab lõpuks kogu ühiskond.\n\n"
    "Samas ei tohi riske alahinnata. Terviseandmed on väga tundlikud ja nende lekkimine võib inimesele kahju teha, näiteks tööle kandideerimisel või kindlustuse ostmisel. Lisaks ei tea inimene alati, kes ja milleks tema andmeid hiljem kasutab.\n\n"
    "Mina oleksin valmis oma andmeid jagama, kui need on kodeeritud ja nende kasutamine on seadusega selgelt piiratud. Samuti peaks mul olema võimalus oma nõusolek igal ajal tagasi võtta.\n\n"
    "Kokkuvõtteks arvan, et andmete jagamine on mõistlik, kui riik suudab tagada nende kaitse. Usaldus on teaduse jaoks sama tähtis kui andmed ise."},
  review("Итог урока. Сравните свой текст с образцом по чек-листу. В рассуждении «за и против» важно не только перечислить аргументы, но и прийти к своему выводу с условием (Olen nõus, kui …). "
         "Проверьте порядок слов в глаголах с частицей: в главном предложении «Teadlased töötasid välja testi», в придаточном «…, et teadlased testi välja töötasid». "
         "Если чек-лист выполнен меньше чем на 80%, перепишите абзац о рисках."),
 ]})

# ---------------------------------------------------------------- d025 kultuur ja ajalugu
L.append({
 "id": "d025", "day": 25, "version": 1, "skill": "kuulamine",
 "title": "Mõisast sai kool", "title_ru": "Из поместья — школа", "topic": "kultuur ja ajalugu",
 "goal_ru": "Аудирование: радиорепортаж (около 2 минут) об истории эстонских мызных школ и короткий диалог о ночи музеев. Грамматика — три прошедших времени: lihtminevik, täisminevik, enneminevik.",
 "blocks": [
  vocab([
   ("mõis", "мыза, поместье", "Paljud Eesti koolid asuvad endistes mõisates."),
   ("kultuuripärand", "культурное наследие", "Kultuuripärandi hoidmine on iga põlvkonna kohustus."),
   ("muinsuskaitse", "охрана памятников старины", "Hoone on muinsuskaitse all, seega ei tohi selle fassaadi muuta."),
   ("taastama", "восстанавливать, реставрировать", "Peahoone taastati vanade jooniste järgi."),
   ("võõrandama", "отчуждать, национализировать", "Maareformiga võõrandati mõisamaad."),
   ("lagunema", "разрушаться, приходить в упадок", "Nõukogude ajal lagunesid paljud mõisahooned."),
   ("ülalpidamine", "содержание (здания)", "Suure hoone ülalpidamine on vallale kallis."),
   ("seinamaaling", "настенная роспись", "Restauraatorid leidsid seinamaalingu mitme värvikihi alt."),
   ("talupoeg", "крестьянин", "Pärast maareformi said talupojad endale maad."),
  ]),
  short(
   "Mees: Kas sa tuled laupäeval muuseumiööle? Sel aastal on teema «Öised lood».\n"
   "Naine: Tahaksin, aga kas seal ei ole tohutuid järjekordi?\n"
   "Mees: Vabaõhumuuseumis olid eelmisel aastal küll pikad järjekorrad, aga meremuuseumisse sai kohe sisse. Ja kõik on tasuta.\n"
   "Naine: Hea küll. Kohtume siis kell kaheksa sadama juures, enne kui rahvast liiga palju tuleb.\n"
   "Mees: Sobib. Võta soojad riided kaasa, osa programmist toimub väljas.", [
   M("Mis on sel aastal muuseumiöö teema?", ["«Öised lood»", "«Meri ja sadam»", "«Vanad mõisad»"], 0,
     "«Sel aastal on teema «Öised lood»»."),
   M("Kus olid eelmisel aastal pikad järjekorrad?", ["meremuuseumis", "vabaõhumuuseumis", "kunstimuuseumis"], 1,
     "«Vabaõhumuuseumis olid eelmisel aastal küll pikad järjekorrad, aga meremuuseumisse sai kohe sisse»."),
   M("Miks soovitab mees soojad riided kaasa võtta?", ["Muuseumid ei ole köetud.", "Osa programmist toimub väljas.", "Nad lähevad laevaga sõitma."], 1,
     "«Võta soojad riided kaasa, osa programmist toimub väljas»."),
  ]),
  {"type": "listening", "minutes": 12, "title": "Raadiolugu: mõisakool", "plays": 2,
   "instruction_et": "Kuulake raadiolugu kaks korda ja vastake küsimustele.",
   "instruction_ru": "Репортаж около 2 минут: голос диктора и интервью с директором школы. Сначала прочитайте вопросы. Следите за временем событий: до 1919 года, советское время, сегодня.",
   "transcript":
    "Eestis on säilinud sadu mõisahooneid, ja paljudes neist on mingil ajal tegutsenud kool. Kuidas see juhtus?\n"
    "Pärast Vabadussõda, 1919. aastal, võttis Asutav Kogu vastu maaseaduse. Baltisaksa mõisnike maad võõrandati ja jagati talupoegadele ning sõjas osalenutele. Suured peahooned jäid aga tühjaks. Noor riik vajas koole, eriti maal, ja nii kolisidki paljud vallakoolid avaratesse mõisasaalidesse.\n"
    "Nõukogude ajal kasutati mõisaid väga erinevalt: koolidena, kolhoosikontoritena ja ladudena. Paljud hooned, mida keegi ei hooldanud, lagunesid.\n"
    "Leesimäe mõisakooli direktor mäletab hästi, milline oli olukord veel paarkümmend aastat tagasi.\n"
    "Naine: Kui ma siia direktoriks tulin, sadas katusest vihma sisse ja talvel oli klassides kõigest kaksteist kraadi sooja. Vald kaalus tõsiselt, kas kool sulgeda ja hoone maha müüa.\n"
    "Seekord läks teisiti. Vald sai Euroopa toetust ning maja taastati muinsuskaitse nõuete järgi kuue aasta jooksul.\n"
    "Naine: Restauraatorid leidsid värvikihtide alt seinamaalingud, millest keegi ei teadnud. Need olid maalitud juba ammu enne seda, kui mõisas kool avati. Nüüd on maalingud meie aulas ja lapsed on nende üle väga uhked.\n"
    "Uuenenud maja ei ole siiski kõiki muresid lahendanud. Õpilasi on viimase kümne aastaga jäänud vähemaks ja suure hoone ülalpidamine maksab palju.\n"
    "Naine: Me oleme hakanud maja kasutama ka õhtuti. Siin käivad külaelanikud kooris ja tantsuringis, suvel korraldame kontserte. Mõis on jälle küla süda, nagu ta kunagi oli. Ainult et nüüd kuulub ta kõigile.",
   "tasks": [
    M("Mis juhtus 1919. aasta maaseaduse järel?", ["Mõisad müüdi mõisnikele tagasi.", "Mõisamaad võõrandati ja jagati talupoegadele ja sõjas osalenutele.", "Kõik mõisad muudeti kohe koolideks."], 1,
      "«Baltisaksa mõisnike maad võõrandati ja jagati talupoegadele ning sõjas osalenutele»."),
    M("Miks kolisid paljud koolid mõisatesse?", ["Riik vajas koole ja peahooned olid tühjad.", "Mõisnikud kinkisid hooned koolidele.", "Vanad koolimajad põlesid maha."], 0,
      "«Suured peahooned jäid aga tühjaks. Noor riik vajas koole … ja nii kolisidki paljud vallakoolid … mõisasaalidesse»."),
    T("Nõukogude ajal kasutati mõisaid ainult koolidena.", False,
      "«koolidena, kolhoosikontoritena ja ladudena» — по-разному, не только как школы."),
    M("Milline oli olukord, kui direktor kooli tuli?", ["Maja oli just remonditud.", "Kool oli suletud.", "Katus lasi vett läbi ja klassides oli külm."], 2,
      "«sadas katusest vihma sisse ja talvel oli klassides kõigest kaksteist kraadi sooja»."),
    M("Kuidas maja taastati?", ["valla toetusel ühe suvega", "Euroopa toetusega muinsuskaitse nõuete järgi", "külaelanike talgutel"], 1,
      "«Vald sai Euroopa toetust ning maja taastati muinsuskaitse nõuete järgi kuue aasta jooksul»."),
    T("Seinamaalingud tehti pärast seda, kui mõisas avati kool.", False,
      "«Need olid maalitud juba ammu enne seda, kui mõisas kool avati» — задолго ДО открытия школы."),
    M("Mis on koolil praegu mureks?", ["Õpilasi on vähem ja hoone ülalpidamine on kallis.", "Õpetajaid ei jätku.", "Maja on jälle lagunemas."], 0,
      "«Õpilasi on … jäänud vähemaks ja suure hoone ülalpidamine maksab palju»."),
    M("Mida tähendab direktori lause «Mõis on jälle küla süda»?", ["Mõisas elab jälle mõisnik.", "Mõis on küla elu keskus.", "Mõis asub küla keskel."], 1,
      "Переносное значение: «сердце деревни» — центр жизни; там поют в хоре, танцуют, проводят концерты."),
   ]},
  grammar("Minevikuvormid: lihtminevik, täisminevik, enneminevik",
   "lihtminevik (-s/-i) — законченное действие в прошлом, часто с указанием времени: Maja taastati 2015. aastal. Ta tuli kooli 2004. "
   "täisminevik (olen/on + -nud) — опыт или результат, важный сейчас: Olen selles mõisas käinud. Õpilasi on jäänud vähemaks. "
   "enneminevik (olin/oli + -nud) — действие, случившееся ДО другого прошедшего: Kui direktor tuli, oli katus juba aastaid läbi lasknud.", [
   G("Kui direktor kooli tuli, ___ katus juba aastaid läbi lasknud.", ["oli"], "Действие ДО другого прошедшего (директор пришёл) → enneminevik: oli + -nud."),
   G("Eelmisel aastal ___ vald mõisa katuse.", ["remontis", "parandas"], "Законченное действие с указанием времени (eelmisel aastal) → lihtminevik: remontis.", "remontima"),
   G("Ma ___ selles mõisas juba kolm korda käinud.", ["olen"], "Опыт к настоящему моменту (juba kolm korda) → täisminevik: olen + -nud."),
   M("Kui me muuseumi jõudsime, ___ näitus juba lõppenud.", ["oli", "on", "sai"], 0,
     "Выставка закончилась ДО того, как мы пришли → enneminevik: oli lõppenud."),
   M("Milline lause räägib kogemusest, mis on oluline praegu?", ["Külastasin Kadrioru lossi eelmisel suvel.", "Olen Kadrioru lossi kaks korda külastanud.", "Olin enne seda Kadrioru lossi külastanud."], 1,
     "Опыт «на сегодня» → täisminevik (olen külastanud). Первый вариант — конкретное время в прошлом, третий — действие до другого прошлого."),
  ]),
  review("Итог урока. История мызных школ в трёх шагах: 1919 — земельная реформа и пустые господские дома → школы; советское время — склады и разрушение; сегодня — реставрация и новые заботы. "
         "В аудировании о прошлом полезно сразу отмечать, к какому времени относится каждое утверждение: многие ловушки построены на «до» и «после» (enne seda, kui … / pärast). "
         "Грамматика: lihtminevik — когда, täisminevik — опыт, enneminevik — до другого события."),
 ]})

# ---------------------------------------------------------------- d026 tarbimine ja raha
L.append({
 "id": "d026", "day": 26, "version": 1, "skill": "kirjutamine",
 "title": "Kiri sõbrale: kas osta järelmaksuga?", "title_ru": "Письмо другу: покупать ли в рассрочку", "topic": "tarbimine ja raha",
 "goal_ru": "Неофициальное письмо другу (около 140 слов), как первое задание письменной части: совет о рассрочке и кредитах. Грамматика — прошедшее время условного наклонения (oleksin teadnud).",
 "blocks": [
  vocab([
   ("järelmaks", "рассрочка", "Ostsin pesumasina järelmaksuga."),
   ("kiirlaen", "быстрый кредит", "Kiirlaenu intress võib olla väga kõrge."),
   ("krediidi kulukuse määr", "годовая процентная ставка с учётом всех расходов (полная стоимость кредита)", "Enne lepingu sõlmimist võrdle krediidi kulukuse määra."),
   ("sissemakse", "первоначальный взнос", "Liisingu sissemakse on tavaliselt vähemalt kümme protsenti."),
   ("kulutused", "расходы", "Jaanuaris on pere kulutused tavaliselt väiksemad."),
   ("säästma", "копить, экономить", "Säästame raha suvepuhkuse jaoks."),
   ("võlg", "долг", "Ta ei suutnud võlga õigel ajal tagasi maksta."),
   ("impulssost", "импульсивная покупка", "Allahindluste ajal tehakse palju impulssoste."),
   ("finantskirjaoskus", "финансовая грамотность", "Finantskirjaoskust tuleks õpetada juba koolis."),
  ]),
  short(
   "Naine: Vaata, see teler on täna neljakümne protsendi võrra soodsam! Ostame ära?\n"
   "Mees: Aga meil on ju teler olemas ja see töötab täiesti korralikult.\n"
   "Naine: Jah, aga see on juba vana ja väike.\n"
   "Mees: Kuule, me leppisime kokku, et sel kuul säästame puhkusereisi jaoks. Pealegi vaatasin eelmisel nädalal sama telerit: siis maksis see vähem kui praegu allahindlusega.\n"
   "Naine: Tõesti? Siis see pakkumine polegi nii hea. Jätame ostu ära.", [
   M("Miks tahab naine telerit osta?", ["Vana teler läks katki.", "Teler on täna soodushinnaga.", "Ta sai palka juurde."], 1,
     "«see teler on täna neljakümne protsendi võrra soodsam»."),
   M("Mille üle nad olid varem kokku leppinud?", ["et sel kuul säästavad nad puhkusereisi jaoks", "et ostavad uue teleri jõuludeks", "et ei osta midagi järelmaksuga"], 0,
     "«me leppisime kokku, et sel kuul säästame puhkusereisi jaoks»."),
   T("Eelmisel nädalal oli teler kallim kui praegu.", False,
     "«siis maksis see vähem kui praegu allahindlusega» — неделю назад телевизор был ДЕШЕВЛЕ, «скидка» ненастоящая."),
  ]),
  grammar("Tingiva kõneviisi minevik: oleksin teinud",
   "«Сделал бы (но не сделал)» — о нереальном прошлом. Форма: oleks + окончание лица + -nud: (ma) oleksin, (sa) oleksid, (ta) oleks, (me) oleksime, (te) oleksite, (nad) oleksid + teinud. "
   "Отрицание: ei oleks / poleks + -nud. "
   "Типичная модель: Kui ma oleksin hinnad võrrelnud, oleksin raha säästnud. — Если бы я сравнил цены, я бы сэкономил.", [
   G("Kui ma ___ hinnad varem võrrelnud, oleksin raha säästnud.", ["oleksin"], "Нереальное прошлое, лицо «ma» → oleksin + -nud."),
   G("Kui ta oleks lepingu läbi lugenud, ___ ta seda allkirjastanud.", ["poleks", "ei oleks"], "Отрицание прошедшего условного: poleks / ei oleks + -nud."),
   G("Me oleksime puhkusele sõitnud, kui meil oleks raha ___.", ["olnud"], "oleks + -nud форма от olema: olnud.", "olema"),
   M("«Если бы ты спросил меня, я бы помог.»", ["Kui sa küsisid minult, ma aitasin.", "Kui sa küsiksid minult, aitaksin.", "Kui sa oleksid minult küsinud, oleksin ma aidanud."], 2,
     "Нереальное ПРОШЛОЕ → oleksid küsinud … oleksin aidanud. Второй вариант — условное настоящего времени (если бы спросил сейчас)."),
   M("Milline vorm on tingiva kõneviisi minevik?", ["olime ostnud", "oleksime ostnud", "oleme ostnud"], 1,
     "oleksime + -nud — условное прошедшее. olime ostnud — предпрошедшее, oleme ostnud — перфект."),
  ], minutes=6),
  {"type": "phrases", "minutes": 5, "title": "Sõbrale kirjutatud kirja väljendid",
   "instruction_ru": "Формулы неофициального письма: впишите или выберите — ответ проверится автоматически. Потом используйте их в письме.",
   "phrases": ["Aitäh kirja eest! (Спасибо за письмо!)", "Mul on hea meel, et … (Я рад(а), что …)", "Soovitan sul … (Советую тебе …)", "Kas sa oled mõelnud, et …? (Ты не думал, что …?)", "Anna teada, … (Дай знать …)", "Kallistades / Parimate soovidega (Обнимаю / С наилучшими пожеланиями)"],
   "tasks": [
    G("Aitäh ___ eest!", ["kirja"], "Aitäh + родительный + eest: kirja eest."),
    G("___ sul enne lepingu sõlmimist hinnad läbi vaadata.", ["Soovitan", "soovitan"], "Soovitan sul + da-инфинитив (vaadata) — советую тебе …"),
    G("Kas sa oled ___, et võiksid paar kuud säästa?", ["mõelnud"], "Kas sa oled mõelnud …? — мягко предлагаем другой вариант.", "mõtlema"),
    M("Milline lõpetus sobib sõbrale kirjutatud kirja?", ["Lugupidamisega", "Kallistades", "Austusega"], 1,
      "Kallistades — «обнимаю», для друга. Lugupidamisega и Austusega — официальные письма."),
   ]},
  {"type": "writing", "minutes": 16, "title": "Kirjutamine: kiri sõbrale",
   "prompt_et": "Teie sõber Marko kirjutab, et tahab osta uue telefoni järelmaksuga, sest tal pole praegu piisavalt raha. Kirjutage talle vastuskiri. Kirjutage:\n• oma (või tuttava) kogemusest järelmaksu või laenuga;\n• millele peaks enne lepingu sõlmimist tähelepanu pöörama;\n• millise muu lahenduse te pakute.",
   "prompt_ru": "Неофициальное письмо — на «ты», тон дружеский, но без сленга. Около 140 слов, все три пункта задания. Используйте хотя бы одну форму oleksin + -nud, рассказывая о своём опыте.",
   "words": {"min": 120, "max": 160},
   "checklist": [
    "Обращение к другу: Tere, Marko! / Hei, Marko!",
    "Благодарность за письмо или реакция на его новость",
    "Рассказ о собственном опыте в прошедшем времени",
    "Хотя бы один совет, что проверить в договоре (krediidi kulukuse määr, lisatasud)",
    "Альтернативное решение (säästa, osta kasutatud …)",
    "Хотя бы одна форма oleksin + -nud",
    "Неофициальное прощание и подпись, 120–160 слов"
   ],
   "phrases": ["Aitäh kirja eest!", "Sain aru, et …", "Paar aastat tagasi …", "Kui ma oleksin …, oleksin …", "Soovitan sul …", "Kas sa oled mõelnud, et …?", "Anna teada, mida otsustasid!"],
   "model": "Tere, Marko!\n\n"
    "Aitäh kirja eest! Sain aru, et sul on plaanis osta uus telefon järelmaksuga. Luba mul jagada oma kogemust.\n\n"
    "Paar aastat tagasi ostsin samamoodi sülearvuti. Igakuine makse tundus väike, aga lõpuks maksin arvuti eest peaaegu kolmandiku rohkem, kui see poes maksis. Kui ma oleksin lepingu hoolikamalt läbi lugenud, oleksin selle vea vältinud.\n\n"
    "Seepärast soovitan sul enne allkirjastamist vaadata krediidi kulukuse määra, mitte ainult kuumakset. Kontrolli ka, kas lepingutasu ja muud lisakulud on hinna sees.\n\n"
    "Kas sa oled mõelnud, et võiksid paar kuud säästa ja osta telefoni hiljem? Teine võimalus on osta korralik kasutatud telefon, millel on garantii. See on palju odavam.\n\n"
    "Anna teada, mida otsustasid!\n\n"
    "Kallistades\n"
    "Liisa"},
  review("Итог урока. Сравните письмо с образцом по чек-листу. В неофициальном письме обращаемся на «ты» (soovitan SUL, kontrolli), но пишем полными предложениями. "
         "Конструкция «Kui ma oleksin …, oleksin …» показывает экзаменатору уровень B2 — используйте её, когда пишете о своём опыте. "
         "Финансовые слова недели: järelmaks, krediidi kulukuse määr, sissemakse, impulssost."),
 ]})

# ---------------------------------------------------------------- d027 sport ja liikumine (новая тема)
L.append({
 "id": "d027", "day": 27, "version": 1, "skill": "lugemine",
 "title": "Jooksubuum: mood või tervis?", "title_ru": "Беговой бум: мода или здоровье?", "topic": "sport ja liikumine",
 "goal_ru": "Чтение статьи о любительском спорте с мнениями двух экспертов. Грамматика — отрицание: ei, mitte, ega и слова на -gi/-ki (keegi, midagi, kunagi).",
 "blocks": [
  vocab([
   ("harrastussport", "любительский спорт", "Harrastussport on viimastel aastatel muutunud väga populaarseks."),
   ("vastupidavus", "выносливость", "Pikk jooksmine arendab vastupidavust."),
   ("vigastus", "травма", "Liiga kiire koormuse tõstmine võib põhjustada vigastuse."),
   ("koormus", "нагрузка", "Treeningkoormust tuleb tõsta järk-järgult."),
   ("osavõtutasu", "стартовый взнос", "Maratoni osavõtutasu on sel aastal kõrgem."),
   ("istuv eluviis", "сидячий образ жизни", "Istuv eluviis suurendab südamehaiguste riski."),
   ("kohanema", "приспосабливаться", "Keha vajab aega, et uue koormusega kohaneda."),
   ("ühel meelel olema", "быть единодушными", "Eksperdid on ühel meelel, et liikumine on kasulik."),
   ("järk-järgult", "постепенно", "Tõsta distantsi järk-järgult."),
  ]),
  short(
   "Mees: Kas sa oled kevadjooksuks juba registreerunud?\n"
   "Naine: Ei ole veel. Kümme kilomeetrit tundub mulle praegu liiga pikk.\n"
   "Mees: Siis vali viie kilomeetri distants. Kui registreerud enne märtsi lõppu, on osavõtutasu poole väiksem.\n"
   "Naine: See on hea mõte. Aga ma ei ole talvel peaaegu üldse jooksnud.\n"
   "Mees: Meil on kolmapäeviti pargis jooksutrenn algajatele. Tule kaasa, koos on lihtsam alustada.", [
   M("Miks ei ole naine veel registreerunud?", ["Osavõtutasu on liiga kõrge.", "Kümme kilomeetrit tundub talle liiga pikk.", "Tal ei ole kevadel aega."], 1,
     "«Kümme kilomeetrit tundub mulle praegu liiga pikk»."),
   M("Mis juhtub, kui registreeruda enne märtsi lõppu?", ["Saab tasuta särgi.", "Osavõtutasu on poole väiksem.", "Saab valida stardiaja."], 1,
     "«Kui registreerud enne märtsi lõppu, on osavõtutasu poole väiksem»."),
   M("Mida mees naisele pakub?", ["tulla kolmapäeviti algajate jooksutrenni", "osta uued jooksujalanõud", "joosta koos kümme kilomeetrit"], 0,
     "«Meil on kolmapäeviti pargis jooksutrenn algajatele. Tule kaasa»."),
  ]),
  {"type": "reading", "minutes": 16, "title": "Lugemine",
   "instruction_et": "Lugege artiklit ja vastake küsimustele.",
   "instruction_ru": "В статье два эксперта — социолог и врач. При чтении отмечайте, кто что говорит: в вопросах часто проверяют именно это.",
   "text": "Jooksubuum: mood või tervis?\n\n"
    "Veel paarkümmend aastat tagasi oli maratonijooksja haruldane nähtus, keda vaadati imestusega. Täna osaleb suurtel rahvajooksudel kümneid tuhandeid inimesi ning populaarseimad võistlused on täis juba mõni päev pärast registreerimise algust. Mis on selle buumi taga?\n\n"
    "Spordisotsioloog Tõnu Raud näeb mitut põhjust. «Kõigepealt on jooksmine odav ja paindlik. Pole vaja ei kallist varustust ega kindlat treeninguaega: jooksma saab minna kas või enne tööd,» selgitab ta. Teiseks pakuvad nutikellad ja rakendused võimalust oma arengut mõõta ning tulemusi teistega jagada. «Paljude jaoks on just see motivatsiooni allikas. Sõbrad näevad, et sa käisid jooksmas, ja see paneb järgmisel päeval uuesti minema.»\n\n"
    "Kolmas põhjus on sotsiaalne. Linnades on tekkinud jooksuklubid, kus ühine trenn lõpeb sageli kohvi ja jutuajamisega. Mitme küsitluse järgi ei ole harrastajate jaoks kõige olulisem mitte tulemus, vaid kogukonnatunne ja hea enesetunne.\n\n"
    "Arstid on jooksubuumi üle rõõmsad, kuid hoiatavad ka liialduste eest. Sporditraumatoloog Eva Sild märgib, et tema vastuvõtule satub üha rohkem algajaid, kes on liiga kiiresti liiga suure koormuse võtnud. «Inimene, kes pole kümme aastat sporti teinud, registreerib end jaanuaris maratonile ja hakkab kohe pikki distantse jooksma. Põlved ega kõõlused ei jõua sellega kohaneda,» ütleb ta. Sild soovitab tõsta nädalast koormust järk-järgult ning kombineerida jooksmist jõutreeninguga.\n\n"
    "Kriitikud juhivad tähelepanu ka sellele, et rahvajooksud on muutunud kalliks. Suurte võistluste osavõtutasu võib ulatuda saja euroni, lisaks kulub raha varustusele ja reisidele. Raud tunnistab, et seetõttu ei ole jooksubuum jõudnud kõigi ühiskonnarühmadeni. «Kõige rohkem liiguvad need, kes on niigi haritud ja hea sissetulekuga. Suurim väljakutse on jõuda inimesteni, kelle eluviis on istuv ja kellel puudub harjumus liikuda.»\n\n"
    "Sellegipoolest on mõlemad eksperdid ühel meelel: iga liigutus on parem kui mitte midagi. Ja kui maraton tundub liiga hirmutav, võib alustada kiirest jalutuskäigust.",
   "tasks": [
    M("Kuidas suhtuti maratonijooksjatesse paarkümmend aastat tagasi?", ["Neid peeti kangelasteks.", "Neid vaadati imestusega.", "Neid ei märgatud üldse."], 1,
      "«maratonijooksja haruldane nähtus, keda vaadati imestusega» — imestus = удивление."),
    M("Miks on jooksmine Tõnu Raua sõnul populaarne?", ["See on odav ja paindlik.", "Riik maksab treeningute eest.", "See on moes ainult noorte seas."], 0,
      "«Kõigepealt on jooksmine odav ja paindlik»."),
    T("Raua sõnul on nutikellad ja rakendused paljudele motivatsiooniallikaks.", True,
      "«Paljude jaoks on just see motivatsiooni allikas» — возможность измерять прогресс и делиться им."),
    M("Mis on küsitluste järgi harrastajatele kõige olulisem?", ["hea tulemus", "auhinnad", "kogukonnatunne ja hea enesetunne"], 2,
      "«ei ole … kõige olulisem mitte tulemus, vaid kogukonnatunne ja hea enesetunne»."),
    M("Miks satuvad paljud algajad arsti vastuvõtule?", ["Nad võtavad liiga kiiresti liiga suure koormuse.", "Nad jooksevad halbades jalanõudes.", "Nad ei söö piisavalt."], 0,
      "«algajaid, kes on liiga kiiresti liiga suure koormuse võtnud»."),
    M("Mida soovitab Eva Sild?", ["joosta ainult suvel", "tõsta koormust järk-järgult ja teha ka jõutreeningut", "loobuda maratonist"], 1,
      "«Sild soovitab tõsta nädalast koormust järk-järgult ning kombineerida jooksmist jõutreeninguga»."),
    T("Suurte võistluste osavõtutasu on enamasti alla kümne euro.", False,
      "«Suurte võistluste osavõtutasu võib ulatuda saja euroni» — до ста евро."),
    M("Keda jooksubuum Raua sõnul kõige vähem puudutab?", ["haritud ja hea sissetulekuga inimesi", "jooksuklubide liikmeid", "istuva eluviisiga inimesi, kellel puudub liikumisharjumus"], 2,
      "«Suurim väljakutse on jõuda inimesteni, kelle eluviis on istuv ja kellel puudub harjumus liikuda» — образованные и обеспеченные, наоборот, двигаются больше всех."),
    T("Eksperdid arvavad, et kui maraton tundub liiga raske, ei tasu üldse liikuma hakata.", False,
      "«iga liigutus on parem kui mitte midagi … võib alustada kiirest jalutuskäigust»."),
   ]},
  grammar("Eitus: ei, mitte, ega, -gi/-ki",
   "ei + основа глагола — отрицание сказуемого: ei jookse; в прошедшем ei + -nud: ei jooksnud. "
   "mitte — отрицание отдельного слова: mitte tulemus, vaid enesetunne (не результат, а …). "
   "ei … ega … — «ни … ни …»: Pole vaja ei varustust ega treenerit. "
   "Местоимения с -gi/-ki в отрицании: keegi (никто), midagi (ничего), kunagi (никогда), kuskil (нигде). Ma ei näinud kedagi. После глухих согласных (k, p, t, s, h, f, š) частица пишется -ki: üks → ükski (ни один): Ükski ei tulnud.", [
   G("Eile ma ___ jooksmas, sest oli liiga külm.", ["ei käinud"], "Отрицание прошедшего: ei + -nud форма: ei käinud.", "käima"),
   G("Oluline ei ole tulemus, ___ hea enesetunne.", ["vaid"], "ei ole …, vaid … — «не …, а …»."),
   G("Pole vaja ___ kallist varustust ega kindlat treeninguaega.", ["ei"], "ei … ega … — «ни … ни …»."),
   M("Ma ei tunne jooksuklubis veel ___.", ["keegi", "kedagi", "kellegi"], 1,
     "tundma требует партитива; в отрицании объект всегда в партитиве → kedagi."),
   M("Ta ei ole ___ maratoni jooksnud.", ["alati", "iga kord", "kunagi"], 2,
     "В отрицании «никогда» = kunagi (ei ole kunagi …)."),
  ]),
  review("Итог урока. В статье два голоса: социолог (почему бегают: дёшево, гаджеты, сообщество; кто НЕ бегает) и врач (травмы, постепенная нагрузка). "
         "На экзамене вопросы часто проверяют, КТО что сказал, — подчёркивайте имена и их глаголы (selgitab, märgib, tunnistab). "
         "Отрицание: ei + основа / -nud, mitte — для одного слова, ei … ega — «ни … ни», в отрицании объект в партитиве (kedagi, midagi)."),
 ]})

# ---------------------------------------------------------------- d028 keel ja identiteet (мини-пробный экзамен)
L.append({
 "id": "d028", "day": 28, "version": 1, "skill": "proovieksam",
 "title": "Väike proovieksam: keel ja identiteet", "title_ru": "Мини-пробный экзамен: язык и идентичность", "topic": "keel ja identiteet",
 "goal_ru": "Письмо, аудирование и чтение в сжатом виде по таймеру, тема — изучение языка и многоязычие. Итог четвёртой недели и повторение грамматики недели.",
 "blocks": [
  {"type": "intro", "minutes": 1, "title": "Reeglid",
   "text": "Работайте без словаря и подсказок, как на экзамене. Не открывайте расшифровку и образцы до конца урока. Порядок частей как на настоящем экзамене: письмо → аудирование → чтение. Аудиотекст звучит только один раз."},
  vocab([
   ("emakeel", "родной язык", "Tema emakeel on vene keel, aga tööl räägib ta eesti keelt."),
   ("mitmekeelne", "многоязычный", "Mitmekeelses peres räägitakse kodus mitut keelt."),
   ("keelekümblus", "языковое погружение", "Keelekümblusklassis toimub suurem osa õppest eesti keeles."),
   ("aktsent", "акцент", "Kerge aktsent ei sega suhtlemist."),
   ("lõimumine", "интеграция", "Keeleoskus on lõimumise üks alustalasid."),
   ("omandama", "усваивать, овладевать", "Lapsed omandavad hääldust kergemini kui täiskasvanud."),
   ("eakaaslane", "сверстник", "Ta hakkas rääkima veidi hiljem kui eakaaslased."),
  ], minutes=4),
  {"type": "writing", "minutes": 11, "title": "1. Kirjutamine (lühike)",
   "prompt_et": "Te osalesite eile esimest korda keelekohvikus, kus eesti keele õppijad vestlevad eestlastega. Kirjutage korraldajale Kristile lühike kiri:\n• tänage ja kirjutage, mis teile meeldis;\n• tehke üks ettepanek;\n• küsige järgmise kohtumise kohta.",
   "words": {"min": 60, "max": 90},
   "checklist": ["Обращение: Tere, Kristi!", "Благодарность и что именно понравилось", "Предложение в условном наклонении (võiksime …)", "Вопрос о следующей встрече", "Прощание и подпись"],
   "phrases": ["Suur tänu … eest!", "Mulle meeldis väga, et …", "Mul on üks ettepanek: …", "Kas oskate öelda, millal …?", "Parimate soovidega"],
   "model": "Tere, Kristi!\n\nSuur tänu eilse keelekohviku eest! Mulle meeldis väga, et saime rääkida väikestes rühmades ja igaüks sai sõna. Eriti huvitav oli arutelu eesti kommete üle.\n\nMul on üks ettepanek: võiksime iga kord eelnevalt teema valida, et saaksime kodus sõnavara ette valmistada.\n\nKas oskate öelda, millal toimub järgmine kohtumine ja kas sinna võib kaasa võtta ka sõbra?\n\nParimate soovidega\nNimi"},
  {"type": "listening", "minutes": 7, "title": "2. Kuulamine", "plays": 1,
   "instruction_ru": "Как первое задание на экзамене — текст звучит только ОДИН раз. Сначала прочитайте вопросы (1 минута).",
   "transcript":
    "Tere tulemast saatesse «Keelesild»! Täna räägime sellest, kuidas täiskasvanuna uut keelt õppida.\n"
    "Paljud arvavad, et täiskasvanud õpivad keeli halvemini kui lapsed. Uuringud näitavad aga, et see on vaid osaliselt tõsi. Lapsed omandavad küll hääldust kergemini, kuid täiskasvanud õpivad grammatikat ja sõnavara sageli kiiremini, sest nad oskavad kasutada õppimisstrateegiaid ja võrrelda uut keelt oma emakeelega.\n"
    "Mis siis takistab? Kõige sagedamini nimetavad õppijad hirmu teha vigu. Paljud lähevad üle inglise keelele kohe, kui vestluskaaslane nende aktsenti märkab. Keeleõpetaja Tiina Lepp soovitab sellistel juhtudel paluda, et vestluskaaslane jätkaks eesti keeles. Tema sõnul on enamik eestlasi rõõmsad, kui keegi püüab nende keeles rääkida.\n"
    "Teine nõuanne: õppige korrapäraselt. Kakskümmend minutit iga päev annab rohkem kui kolm tundi korraga kord nädalas. Hea on siduda keel oma huvidega. Kui teile meeldib süüa teha, vaadake eestikeelseid toiduvideoid. Kui armastate sporti, lugege spordiuudiseid.\n"
    "Ja lõpetuseks: ärge võrrelge end teistega. Igaühel on oma tempo.",
   "tasks": [
    M("Milles on lapsed täiskasvanutest paremad?", ["grammatikas", "häälduse omandamises", "sõnavara õppimises"], 1,
      "«Lapsed omandavad küll hääldust kergemini, kuid täiskasvanud õpivad grammatikat ja sõnavara sageli kiiremini»."),
    M("Miks õpivad täiskasvanud grammatikat sageli kiiremini?", ["Neil on rohkem vaba aega.", "Neil on paremad õpikud.", "Nad oskavad kasutada õpistrateegiaid ja võrrelda keelt emakeelega."], 2,
      "«sest nad oskavad kasutada õppimisstrateegiaid ja võrrelda uut keelt oma emakeelega»."),
    M("Mis takistab õppijaid kõige sagedamini?", ["hirm teha vigu", "raha puudus", "keeruline grammatika"], 0,
      "«Kõige sagedamini nimetavad õppijad hirmu teha vigu»."),
    T("Tiina Lepp soovitab aktsendi märkamisel üle minna inglise keelele.", False,
      "Наоборот: она советует попросить собеседника продолжать по-эстонски (paluda, et vestluskaaslane jätkaks eesti keeles)."),
    M("Kumb on saate järgi tõhusam?", ["kolm tundi korraga kord nädalas", "kakskümmend minutit iga päev", "mõlemad on võrdsed"], 1,
      "«Kakskümmend minutit iga päev annab rohkem kui kolm tundi korraga kord nädalas»."),
    M("Mida soovitatakse teha oma huvidega?", ["siduda keeleõpe oma huvidega", "loobuda neist õppimise ajaks", "rääkida neist ainult emakeeles"], 0,
      "«Hea on siduda keel oma huvidega» — например, эстонские кулинарные видео или спортивные новости."),
   ]},
  {"type": "reading", "minutes": 10, "title": "3. Lugemine",
   "instruction_ru": "Прочитайте текст и ответьте на вопросы. Время — 10 минут.",
   "text": "Kodus kaks keelt\n\n"
    "Tallinlanna Anna kasvas üles venekeelses peres, tema abikaasa Jaan on eestlane. Kui nende tütar Mia sündis, tekkis küsimus, mis keeles lapsega rääkida. «Sugulased andsid väga erinevaid nõuandeid. Vanaema kartis, et kaks keelt ajavad lapse segadusse ja ta hakkab hiljem rääkima,» meenutab Anna.\n\n"
    "Pere otsustas järgida põhimõtet «üks vanem — üks keel»: Anna räägib tütrega vene, Jaan eesti keeles. Omavahel räägivad vanemad peamiselt eesti keelt. Nüüd on Mia kuueaastane ja räägib mõlemat keelt vabalt. Esimesed sõnad tulid tal küll paar kuud hiljem kui eakaaslastel, kuid logopeedi sõnul on see kakskeelsetel lastel tavaline ega tähenda arengu mahajäämust.\n\n"
    "Keeleteadlaste hinnangul on mitmekeelsusest lapsele pigem kasu. Kakskeelsed lapsed oskavad sageli paremini tähelepanu ühelt asjalt teisele viia ja mõistavad varem, et samal asjal võib olla mitu nimetust. Oluline on siiski, et laps kuuleks mõlemat keelt piisavalt palju ja et keeled oleksid seotud positiivsete kogemustega.\n\n"
    "Kõik ei ole aga olnud lihtne. Lasteaias hakkas Mia mõnda aega vastama emale ainult eesti keeles. «Olin alguses kurb, aga siis hakkasime koos vaatama venekeelseid multifilme ja lugema raamatuid. Nüüd räägib ta jälle meelsasti mõlemat keelt,» ütleb Anna.",
   "tasks": [
    M("Mida kartis Mia vanaema?", ["et laps ei õpi kunagi eesti keelt", "et kaks keelt ajavad lapse segadusse ja ta hakkab hiljem rääkima", "et laps unustab vene keele"], 1,
      "«Vanaema kartis, et kaks keelt ajavad lapse segadusse ja ta hakkab hiljem rääkima»."),
    M("Mis keeles räägivad vanemad omavahel?", ["peamiselt eesti keeles", "peamiselt vene keeles", "inglise keeles"], 0,
      "«Omavahel räägivad vanemad peamiselt eesti keelt»."),
    T("Mia hakkas rääkima hiljem kui eakaaslased ja see näitab arengu mahajäämust.", False,
      "«logopeedi sõnul on see kakskeelsetel lastel tavaline ega tähenda arengu mahajäämust» — не означает отставания."),
    M("Millist kasu toob keeleteadlaste sõnul kakskeelsus?", ["Lapsed hakkavad varem lugema.", "Lapsed oskavad paremini tähelepanu vahetada.", "Lapsed saavad koolis paremaid hindeid."], 1,
      "«oskavad sageli paremini tähelepanu ühelt asjalt teisele viia» = переключать внимание."),
    M("Mida tegi Anna, kui Mia hakkas talle vastama ainult eesti keeles?", ["Ta pani Mia venekeelsesse lasteaeda.", "Ta hakkas ka ise eesti keelt rääkima.", "Nad hakkasid koos vaatama venekeelseid multifilme ja lugema raamatuid."], 2,
      "«siis hakkasime koos vaatama venekeelseid multifilme ja lugema raamatuid»."),
   ]},
  grammar("Kordamine: 4. nädala grammatika",
   "Повторение тем недели: причастия -v/-tav, существительные на -mine, глаголы с частицей, прошедшие времена, условное прошедшее (oleksin + -nud), отрицание.", [
   G("Esimesel korral ma keelekohvikus ___ kedagi.", ["ei tundnud"], "Отрицание прошедшего: ei + -nud: ei tundnud. В отрицании объект в партитиве — kedagi.", "tundma"),
   G("Kui ma ___ varem alustanud, räägiksin juba vabalt.", ["oleksin"], "Нереальное прошлое «если бы я раньше начал» → oleksin + -nud."),
   G("Keele ___ nõuab aega ja julgust.", ["õppimine"], "Процесс как подлежащее → -mine: õppima → õppimine.", "õppima"),
   M("Õpetaja viis õppijate seas ___ küsitluse.", ["välja", "läbi", "ette"], 1,
     "läbi viima — проводить (опрос, исследование)."),
   M("Eesti keelt praegu ___ inimeste arv kasvab.", ["õppivate", "õpitavate", "õppinud"], 0,
     "Люди, которые САМИ изучают сейчас → действительное -v: õppiv, мн. ч. родит. õppivate. õpitav — «изучаемый»."),
   M("Kui me kohale jõudsime, ___ kohtumine juba alanud.", ["on", "olevat", "oli"], 2,
     "Встреча началась ДО того, как мы пришли → enneminevik: oli alanud."),
  ], minutes=4),
  review("Теперь откройте образцы и расшифровку. Проходной балл экзамена — 60% от общей суммы, и ни одна часть не может быть 0. "
         "Отметьте, в какой части результат ниже 60%: в следующем круге уделите ей больше внимания. "
         "Четвёртая неделя пройдена: природа, экология, наука, культура и история, деньги, спорт, язык. Новые уроки приходят автоматически с обновлениями базы.",
         title="Tulemus"),
 ]})
