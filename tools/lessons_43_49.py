# -*- coding: utf-8 -*-
# Уроки 43–49 (неделя 7, 27.12.2026): Евросоюз, архитектура и городская среда, кино и театр,
# погода и стихийные явления, праздники и обычаи, книги и чтение, космос.
# Все тексты учебные, имена, названия и большинство цифр вымышлены.
from lessons_15_21 import M, T, G, ABC, vocab, short, grammar, review

L = []

# ---------------------------------------------------------------- d043 Euroopa Liit
L.append({
 "id": "d043", "day": 43, "version": 1, "skill": "lugemine",
 "title": "Mida on Euroopa Liit meile andnud?", "title_ru": "Что нам дал Евросоюз", "topic": "Euroopa Liit ja rahvusvaheline koostöö",
 "goal_ru": "Чтение статьи о Евросоюзе в повседневной жизни: свобода передвижения, поддержка, критика, программы обмена. Грамматика — даты и порядковые числительные: 2004. aastal, 1. mail, 15. märtsini.",
 "blocks": [
  vocab([
   ("liikmesriik", "государство-член (союза)", "Euroopa Liidus on kakskümmend seitse liikmesriiki."),
   ("ühinema (millega?)", "присоединяться (к чему-то)", "Eesti ühines Euroopa Liiduga 2004. aastal."),
   ("liitlane", "союзник", "Väike riik vajab läbirääkimistel liitlasi."),
   ("läbirääkimised", "переговоры", "Läbirääkimised kestsid hiliste öötundideni."),
   ("iseenesestmõistetav", "само собой разумеющийся", "Noortele on vaba reisimine iseenesestmõistetav."),
   ("vahetusprogramm", "программа обмена", "Vahetusprogrammi kaudu saab õppida semestri välismaal."),
   ("välispoliitika", "внешняя политика", "Välispoliitikas otsitakse sageli kompromisse."),
   ("esindaja", "представитель", "Igal riigil on nõukogus oma esindaja."),
   ("loobuma (millest?)", "отказываться (от чего-то)", "Ettevõtja loobus taotlusest, sest pabereid oli liiga palju."),
  ]),
  short(
   "Naine: Kuulsin, et sa kandideerid vahetusprogrammi. Kuhu sa minna tahad?\n"
   "Mees: Esimene valik on Portugal, teine Iirimaa. Vastus tuleb märtsi lõpus.\n"
   "Naine: Kas stipendiumist elamiseks piisab?\n"
   "Mees: Üüri katab see ära, aga toidu jaoks pean ise raha koguma. Sellepärast töötangi praegu õhtuti kohvikus.\n"
   "Naine: Ja mis keeles seal õpetatakse?\n"
   "Mees: Loengud on inglise keeles, aga enne semestri algust on kahenädalane portugali keele kursus.", [
   M("Millal saab mees teada, kas ta valiti programmi?", ["semestri alguses", "märtsi lõpus", "kahe nädala pärast"], 1,
     "«Vastus tuleb märtsi lõpus». Две недели — это длительность языкового курса."),
   M("Milleks mees praegu õhtuti töötab?", ["et koguda raha toidu jaoks", "et maksta keelekursuse eest", "et katta välismaal üür"], 0,
     "«toidu jaoks pean ise raha koguma. Sellepärast töötangi praegu õhtuti kohvikus». Аренду покроет стипендия."),
   M("Mis toimub enne semestri algust?", ["inglise keele eksam", "tutvumisreis Iirimaale", "portugali keele kursus"], 2,
     "«enne semestri algust on kahenädalane portugali keele kursus»."),
  ]),
  {"type": "reading", "minutes": 16, "title": "Lugemine",
   "instruction_et": "Lugege artiklit ja vastake küsimustele.",
   "instruction_ru": "Сначала прочитайте текст целиком, затем отвечайте. Ответы идут в порядке текста. Следите, кому принадлежит мнение: политологу, предпринимателю или студенту.",
   "text": "Mida on Euroopa Liit meile andnud?\n\n"
    "Eesti ühines Euroopa Liiduga 2004. aasta 1. mail koos üheksa teise riigiga. Tänased gümnaasiumiõpilased ei oska enam ette kujutada aega, mil piiril tuli seista järjekorras ja enne reisi raha vahetada. Politoloog Marten Raua sõnul on see liidu suurim edu, kuid samal ajal ka nõrkus: mida iseenesestmõistetavam miski tundub, seda vähem osatakse seda hinnata.\n\n"
    "Kõige paremini märgatakse seda, mis on silmaga nähtav. Eurotoetuste abil on ehitatud teid, renoveeritud koolimaju ja puhastatud järvi. Vähem räägitakse sellest, et liikmesriigi kodanik võib teises liikmesriigis õppida, töötada või ettevõtte asutada ilma eraldi loata. Ka telefoniarve ei kasva reisil enam ootamatult suureks, sest liidu sees saab üldjuhul helistada koduse hinnaga.\n\n"
    "Samas kuuleb sageli nurinat, et «Brüssel otsustab kõik meie eest». Raua arvates on see ekslik arusaam. Seadusi arutavad otse valitud Euroopa Parlament ja liikmesriikide ministrid, seega osalevad otsustamises ka Eesti esindajad. «Väikese riigi hääl ei ole tugev siis, kui ta räägib kõige valjemini, vaid siis, kui ta leiab õigel ajal liitlased,» selgitab ta.\n\n"
    "Kriitikaks on siiski ka põhjust. Kahekümne seitsme riigi vahel kokkuleppele jõudmine võtab aega ja mõnes küsimuses, näiteks välispoliitikas, peavad kõik olema ühel meelel. Üksainus vastuhääl võib otsuse peatada. Ettevõtjad kurdavad omakorda, et toetuse taotlemine nõuab liiga palju pabereid. Võrumaa puidutöökoja omanik Eve Kallas loobus taotlusest poole peal: «Selle ajaga, mis kulus vormide täitmisele, oleksin valmis teinud kümme lauda.»\n\n"
    "Noorte seas on toetus liidule kõige suurem. Üks põhjus on vahetusprogrammid. Tudeng Kaur Mets, kes õppis ühe semestri Portugalis, ütleb, et loengud ei olnudki kõige tähtsamad. «Õppisin seal eelkõige seda, kuidas teha koostööd inimestega, kes mõtlevad teisiti kui mina.»",
   "tasks": [
    T("Eesti oli ainus riik, mis 2004. aasta mais Euroopa Liiduga ühines.", False,
      "«ühines Euroopa Liiduga 2004. aasta 1. mail koos üheksa teise riigiga» — вместе с девятью другими странами."),
    M("Miks nimetab Marten Raud liidu edu ka selle nõrkuseks?", ["Muutused on toimunud liiga kiiresti.", "Harjumuspäraseid asju ei osata enam hinnata.", "Noored ei taha enam reisida."], 1,
      "«mida iseenesestmõistetavam miski tundub, seda vähem osatakse seda hinnata» — mida …, seda … = чем …, тем …."),
    M("Millest räägitakse autori sõnul vähem?", ["renoveeritud koolidest", "uutest teedest", "õigusest töötada teises liikmesriigis"], 2,
      "«Vähem räägitakse sellest, et liikmesriigi kodanik võib teises liikmesriigis õppida, töötada või ettevõtte asutada». Дороги и школы — это то, что заметно всем."),
    M("Mida arvab Raud väitest, et Brüssel otsustab kõik meie eest?", ["See on vale, sest otsustamises osalevad ka Eesti esindajad.", "See on õige, sest Eesti on väike riik.", "See oli õige ainult esimestel aastatel."], 0,
      "«Raua arvates on see ekslik arusaam … osalevad otsustamises ka Eesti esindajad» — ekslik = ошибочный."),
    M("Millal on väikese riigi hääl Raua sõnul tugev?", ["kui ta räägib teistest valjemini", "kui ta leiab õigel ajal toetajad", "kui ta hääletab alati vastu"], 1,
      "«ei ole tugev siis, kui ta räägib kõige valjemini, vaid siis, kui ta leiab õigel ajal liitlased» — конструкция ei …, vaid …."),
    T("Mõnes küsimuses piisab otsuse peatamiseks ühest vastuhäälest.", True,
      "«Üksainus vastuhääl võib otsuse peatada» — например, во внешней политике, где нужно согласие всех."),
    M("Miks Eve Kallas toetusest loobus?", ["Toetus oli liiga väike.", "Tema töökoda läks pankrotti.", "Vormide täitmine võttis liiga palju aega."], 2,
      "«Selle ajaga, mis kulus vormide täitmisele, oleksin valmis teinud kümme lauda» — за время, ушедшее на анкеты, она сделала бы десять столов."),
    M("Mida peab Kaur Mets vahetussemestri juures kõige väärtuslikumaks?", ["koostööoskust teistsuguste inimestega", "huvitavaid loenguid", "uut töökohta"], 0,
      "«loengud ei olnudki kõige tähtsamad. … Õppisin seal eelkõige seda, kuidas teha koostööd inimestega, kes mõtlevad teisiti kui mina» — eelkõige = прежде всего."),
   ]},
  grammar("Kuupäevad ja aastad: 1. mail 2004. aastal",
   "Точка после цифры означает порядковое числительное: 1. = esimene, 2004. = kahe tuhande neljas. "
   "Когда? — падеж на -l: 1. mail (esimesel mail), 2004. aastal (kahe tuhande neljandal aastal). "
   "До какого числа? — kuni 15. märtsini. С какого? — alates 15. märtsist. К какому сроку? — 15. märtsiks. "
   "Порядковое числительное согласуется с месяцем: üheksas mai → üheksandal mail, kahekümnes mai → kahekümnendal mail.", [
   G("Eesti võttis euro kasutusele 1. ___ 2011.", ["jaanuaril"], "Когда? → падеж на -l: 1. jaanuaril (esimesel jaanuaril).", "jaanuar"),
   G("Euroopa päeva tähistatakse ___ mail.", ["üheksandal"], "Порядковое числительное согласуется с месяцем: üheksas → üheksandal mail.", "üheksas"),
   M("Taotlusi saab esitada kuni ___.", ["15. märtsil", "15. märtsist", "15. märtsini"], 2,
     "kuni + падеж на -ni: kuni 15. märtsini (viieteistkümnenda märtsini) — до 15 марта включительно."),
   M("Euroopa üliõpilaste vahetusprogramm sai alguse ___.", ["1987. aastal", "1987. aastat", "1987. aastaks"], 0,
     "Когда? → 1987. aastal. aastaks означало бы «к 1987 году»."),
   G("Kohtumine toimub ___ oktoobril.", ["kahekümnendal"], "kahekümnes → kahekümnendal oktoobril: основа порядкового числительного на -nda- + -l.", "kahekümnes"),
  ], minutes=6),
  review("Итог урока. Структура статьи: выгоды стали привычными → что видно (дороги, школы) и о чём говорят меньше (право работать и учиться) → миф «Брюссель решает за нас» → обоснованная критика (долгие решения, бумаги) → взгляд молодёжи. "
         "Обратите внимание на конструкции: mida …, seda … (чем …, тем …) и ei …, vaid … (не …, а …). "
         "Даты: 1. mail, 2004. aastal, kuni 15. märtsini, alates 15. märtsist, 15. märtsiks."),
 ]})

# ---------------------------------------------------------------- d044 arhitektuur ja linnaruum
L.append({
 "id": "d044", "day": 44, "version": 1, "skill": "kirjutamine",
 "title": "Kas säilitada või lammutada?", "title_ru": "Сохранить или снести?", "topic": "arhitektuur ja linnaruum",
 "goal_ru": "Письмо-рассуждение (около 180 слов): что делать со старыми зданиями в городе — сохранять или строить новые. Короткий диалог о новой площади. Грамматика — падежи во множественном числе: majades, akende, peredele.",
 "blocks": [
  vocab([
   ("linnaruum", "городское пространство, городская среда", "Hea linnaruum kutsub inimesi jalutama."),
   ("lammutama", "сносить (здание)", "Vana tehas otsustati lammutada."),
   ("säilitama", "сохранять", "Ajaloolise hoone fassaad tuleb säilitada."),
   ("hoonestus", "застройка", "Puidust hoonestus annab linnaosale oma näo."),
   ("detailplaneering", "детальная планировка", "Detailplaneeringu avalik arutelu toimub raekojas."),
   ("haljasala", "зелёная зона", "Elanikud soovivad parkla asemele haljasala."),
   ("kõrghoone", "высотное здание", "Kõrghoone varjab naabermajade eest päikese."),
   ("tühjalt seisma", "пустовать", "Hoone on kümme aastat tühjalt seisnud."),
   ("sobituma (millega?)", "вписываться, сочетаться (с чем-то)", "Uus maja sobitub hästi ümbritsevate hoonetega."),
  ]),
  short(
   "Mees: Kas sa oled uuel keskväljakul juba käinud?\n"
   "Naine: Käisin pühapäeval lastega. Purskkaev meeldis neile väga, aga varju pole seal üldse.\n"
   "Mees: Puud on ju istutatud.\n"
   "Naine: On küll, aga need on alles väikesed. Läheb kümme aastat, enne kui nende all istuda saab.\n"
   "Mees: Mind häirib rohkem see, et parkimiskohti jäi poole vähemaks.\n"
   "Naine: Minu meelest on see just hea. Väljak peab olema inimeste, mitte autode jaoks.", [
   M("Millest tunneb naine väljakul puudust?", ["mänguväljakust", "varjust", "purskkaevust"], 1,
     "«Purskkaev meeldis neile väga, aga varju pole seal üldse» — vari = тень."),
   M("Mida ütleb naine puude kohta?", ["Need on veel väikesed.", "Neid ei ole istutatud.", "Need tuleks maha võtta."], 0,
     "«aga need on alles väikesed. Läheb kümme aastat, enne kui nende all istuda saab»."),
   M("Mille poolest nende arvamused lahknevad?", ["Mees peab väljakut liiga kalliks.", "Naine ei taha väljakul lapsi näha.", "Mees kurdab parkimiskohtade üle, naise meelest on see muutus hea."], 2,
     "Мужчина: «parkimiskohti jäi poole vähemaks». Женщина: «Minu meelest on see just hea»."),
  ]),
  grammar("Mitmuse käänded: majades, akende, peredele",
   "Падежи множественного числа строятся от генитива мн. ч. (на -de или -te): majade → majades, majadest, majadele, majadega. "
   "Полезные основы: aken → akende, hoone → hoonete, inimene → inimeste, tänav → tänavate, pere → perede, linnaelanik → linnaelanike. "
   "Прилагательное согласуется: vanades majades, noortele peredele. Но с -ga, -ta, -ni, -na прилагательное остаётся в генитиве: vanade majadega.", [
   G("Nendes vanades ___ on elanud mitu põlvkonda.", ["majades", "majus"], "Где? majade → majades, как и nendes vanades.", "maja"),
   G("Uus haljasala meeldib eelkõige noortele ___.", ["peredele"], "Кому нравится? noortele → peredele (perede + -le).", "pere"),
   G("Suurte ___ ees on talvel külm istuda.", ["akende"], "Послелог ees требует генитива: suurte akende ees.", "aken"),
   M("Arhitekt tutvustas oma ideed ___ ees.", ["linnaelanikud", "linnaelanike", "linnaelanikke"], 1,
     "ees + генитив множественного числа: linnaelanike ees."),
   M("Uus maja peaks sobituma ___.", ["vanade hoonetega", "vanadega hoonetega", "vanad hooned"], 0,
     "sobituma + -ga; прилагательное перед -ga остаётся в генитиве: vanade hoonetega."),
  ], minutes=6),
  {"type": "writing", "minutes": 17, "title": "Kirjutamine: arvamuskirjutis",
   "prompt_et": "Teie linna keskel seisab tühjalt vana tehasehoone. Osa elanikke tahab selle säilitada, teised eelistaksid uut kaubanduskeskust. Kirjutage kohalikule ajalehele arvamuskirjutis (umbes 180 sõna):\n• miks on vanad hooned linnale olulised;\n• milliseid probleeme nende säilitamine tekitab;\n• mida peaks linn Teie arvates tehasega tegema ja miks.",
   "prompt_ru": "Второй текст письменной части (около 180 слов). Структура: ситуация → зачем нужны старые здания → честно о проблемах → ваше предложение с обоснованием → вывод. Хорошее рассуждение признаёт аргументы другой стороны (Tõsi on see, et …), а потом отвечает на них (Siiski …).",
   "words": {"min": 160, "max": 200},
   "checklist": [
    "Есть заголовок и вступление, где понятно, о каком здании речь",
    "Минимум две причины, почему старые здания важны",
    "Названы проблемы сохранения (цена, состояние, безопасность)",
    "Признан аргумент другой стороны и дан ответ на него (Tõsi on see, et … Siiski …)",
    "Конкретное предложение, что сделать с фабрикой",
    "Последний абзац — вывод (Kokkuvõttes …)",
    "160–200 слов"
   ],
   "phrases": ["Vanad hooned annavad linnale …", "Tõsi on see, et …", "Siiski …", "Minu arvates tuleks …", "Nii saaks …", "Ühest küljest …, teisest küljest …", "Kokkuvõttes leian, et …"],
   "model": "Andkem vanale tehasele uus elu\n\n"
    "Meie linna keskel on juba kümme aastat tühjalt seisnud vana tehas. Nüüd arutatakse, kas hoone lammutada ja ehitada selle asemele kaubanduskeskus. Mina olen selle vastu.\n\n"
    "Vanad hooned annavad linnale oma näo. Kaubanduskeskused on igal pool ühesugused, aga meie punastest tellistest tehast ei ole mitte kusagil mujal. Pealegi on see osa kohalike perede ajaloost, sest seal töötasid paljude linnaelanike vanavanemad.\n\n"
    "Tõsi on see, et säilitamine ei ole lihtne. Katus laseb vett läbi, aknad on katki ja remont maksab palju. Praegusel kujul on hoone lastele isegi ohtlik. Siiski ei tähenda see, et ainus lahendus on lammutamine.\n\n"
    "Minu arvates tuleks tehas samm-sammult korda teha. Alumisele korrusele sobiksid kohvik ja väikesed poed, ülemistele korrustele aga töötoad ja korterid. Nii saaks linn üüritulu ja noored ettevõtjad leiaksid soodsad ruumid. Osa rahast võiks tulla erainvestoritelt, kellele linn seab selged tingimused.\n\n"
    "Kokkuvõttes leian, et vana ja uus ei pea olema vastandid. Lammutatud maja ei saa enam tagasi tuua, kuid korda tehtud hoone võib linna teenida veel sada aastat."},
  review("Итог урока. Сравните текст с образцом по чек-листу. Сильное место образца — абзац «Tõsi on see, et … Siiski …»: автор признаёт проблемы и только потом защищает своё мнение. "
         "Грамматика: majades, akende ees, noortele peredele, но vanade hoonetega (перед -ga прилагательное в генитиве). "
         "Если чек-лист выполнен меньше чем на 80%, перепишите абзац с предложением: что сделать, кто заплатит, кому это полезно."),
 ]})

# ---------------------------------------------------------------- d045 film ja teater
L.append({
 "id": "d045", "day": 45, "version": 1, "skill": "kuulamine",
 "title": "Teater tuleb külla", "title_ru": "Театр приезжает в гости", "topic": "film ja teater",
 "goal_ru": "Аудирование: короткий диалог о кино и интервью (около 2 минут) с руководительницей маленького передвижного театра. Грамматика — косвенная речь: ütles, et …; küsis, kas …; palus + da-инфинитив.",
 "blocks": [
  vocab([
   ("lavastaja", "режиссёр (в театре)", "Lavastaja muutis näidendi lõppu."),
   ("näidend", "пьеса", "Näidend räägib kolmest õest."),
   ("peaosa", "главная роль", "Peaosa mängib noor näitleja Viljandist."),
   ("publik", "публика, зрители", "Publik plaksutas püsti seistes."),
   ("rändteater", "передвижной театр", "Rändteater annab etendusi väikestes külades."),
   ("linastuma", "выходить на экраны, демонстрироваться", "Film linastub kinodes jaanuaris."),
   ("arvustus", "рецензия", "Ajalehes ilmus filmi kohta terav arvustus."),
   ("stsenaarium", "сценарий", "Stsenaarium põhineb tõsielul."),
   ("kaasa elama (kellele?)", "сопереживать (кому-то)", "Vaatajad elasid peategelasele kaasa."),
  ]),
  short(
   "Naine: Noh, kuidas film meeldis?\n"
   "Mees: Näitlejad olid suurepärased, aga lugu ise venis. Kaks ja pool tundi on liiga palju.\n"
   "Naine: Mina ei pannud aega tähelegi. Lõpus oli mul lausa pisar silmas.\n"
   "Mees: Raamatus on lõpp hoopis teistsugune. Seal jääb isa ellu.\n"
   "Naine: Tõesti? Siis pean raamatu ka läbi lugema. Kas sul on see olemas?\n"
   "Mees: Praegu on see õe käes, aga ma küsin nädalavahetusel tagasi.", [
   M("Mis mehele filmi juures ei meeldinud?", ["näitlejate mäng", "filmi pikkus", "muusika"], 1,
     "«lugu ise venis. Kaks ja pool tundi on liiga palju» — venima = тянуться. Актёры ему понравились."),
   M("Mille poolest erineb raamat filmist?", ["Raamatul on teistsugune lõpp.", "Raamatus ei ole isa.", "Raamat on kurvem."], 0,
     "«Raamatus on lõpp hoopis teistsugune. Seal jääb isa ellu»."),
   M("Kus on raamat praegu?", ["raamatukogus", "mehe kodus", "mehe õe juures"], 2,
     "«Praegu on see õe käes» — книга сейчас у сестры."),
  ]),
  {"type": "listening", "minutes": 14, "title": "Intervjuu: rändteater", "plays": 2,
   "instruction_et": "Kuulake intervjuud kaks korda ja vastake küsimustele.",
   "instruction_ru": "Текст около 2 минут. Сначала прочитайте вопросы, при первом прослушивании отмечайте ответы, при втором — проверяйте. Вопросы идут в порядке текста.",
   "transcript":
    "Ajakirjanik: Olga Saar, teie juhite väikest rändteatrit, mis mängib külamajades, koolides ja isegi küünides. Kuidas see idee sündis?\n"
    "Olga: Töötasin viisteist aastat suures teatris. Ühel õhtul tuli minu juurde eakas naine ja ütles, et ta sõitis etendusele kolm tundi bussiga ja peab nüüd linnas ööbima, sest tagasi enam bussi ei lähe. Siis mõtlesin, et võib-olla peaks hoopis teater tema juurde sõitma.\n"
    "Ajakirjanik: Mis on väikeses kohas mängides teistmoodi?\n"
    "Olga: Kõik on lähemal. Suurel laval ma publiku nägusid ei näe, külamajas aga istub esimene rida meetri kaugusel. Kui inimestel on igav, saan sellest kohe aru. Alguses see hirmutas mind, nüüd peaksin suures saalis mängimist juba imelikuks.\n"
    "Ajakirjanik: Kas dekoratsioonid mahuvad autosse?\n"
    "Olga: Peavad mahtuma! Meil on üks kaubik, neli näitlejat ja kaks kohvrit. Näitlejad panevad ise lava üles ja teevad ise ka valgust. Piirangud sunnivad meid leidlikumaks: ühest redelist võib saada nii laev kui ka kirikutorn.\n"
    "Ajakirjanik: Kuidas te rahaliselt hakkama saate?\n"
    "Olga: Piletitulu katab umbes kolmandiku kuludest. Ülejäänu tuleb kultuurkapitalilt ja valdadelt. Kõige raskem on see, et toetust antakse ainult üheks aastaks korraga. Pikemaid plaane on nii võimatu teha.\n"
    "Ajakirjanik: Räägitakse, et noored eelistavad teatrile voogedastust. Kas teie kogemus kinnitab seda?\n"
    "Olga: Ei kinnita. Noored tulevad küll sageli kooliga ja näevad alguses üsna tüdinud välja. Aga pärast etendust jäävad just nemad meiega kõige kauemaks rääkima. Ekraanilt tulev lugu on alati ühesugune, meie etendus on iga kord natuke erinev.\n"
    "Ajakirjanik: Mida te järgmisena lavale toote?\n"
    "Olga: Loo külapoest, mis suletakse. Kogusime selleks kevadel inimestelt mälestusi ja kasutame etenduses nende endi sõnu. Esietendus on augustis ühes päris vanas poes.",
   "tasks": [
    M("Mis andis Olgale idee rändteater luua?", ["kohtumine eaka vaatajaga", "tüli suure teatri juhiga", "reis välismaale"], 0,
      "К ней подошла пожилая женщина: «ta sõitis etendusele kolm tundi bussiga … võib-olla peaks hoopis teater tema juurde sõitma»."),
    M("Mida tunneb Olga praegu väikeses saalis mängides?", ["Ta kardab publikut endiselt.", "Ta igatseb suurt lava.", "Ta on publiku lähedusega harjunud."], 2,
      "«Alguses see hirmutas mind, nüüd peaksin suures saalis mängimist juba imelikuks» — сначала пугало, теперь странным казался бы большой зал."),
    T("Lava ülespanekuga tegelevad teatris eraldi töötajad.", False,
      "«Näitlejad panevad ise lava üles ja teevad ise ka valgust»."),
    M("Miks räägib Olga redelist?", ["Redel kukkus etenduse ajal ümber.", "Ta toob näite, kuidas vähestest vahenditest palju teha.", "Redel ei mahtunud autosse."], 1,
      "«Piirangud sunnivad meid leidlikumaks: ühest redelist võib saada nii laev kui ka kirikutorn» — ограничения развивают изобретательность."),
    T("Suurem osa teatri rahast tuleb piletite müügist.", False,
      "«Piletitulu katab umbes kolmandiku kuludest» — только около трети."),
    M("Mis on rahastamise juures kõige raskem?", ["Vallad ei toeta teatrit üldse.", "Piletid on liiga kallid.", "Toetust saab ainult üheks aastaks korraga."], 2,
      "«toetust antakse ainult üheks aastaks korraga. Pikemaid plaane on nii võimatu teha»."),
    M("Mida ütleb Olga noorte kohta?", ["Nad lahkuvad sageli enne lõppu.", "Pärast etendust jäävad nad kõige kauemaks vestlema.", "Nad ei käi teatris peaaegu kunagi."], 1,
      "«pärast etendust jäävad just nemad meiega kõige kauemaks rääkima»."),
    M("Millel põhineb uus etendus?", ["inimeste mälestustel", "vanal näidendil", "tuntud filmil"], 0,
      "«Kogusime selleks kevadel inimestelt mälestusi ja kasutame etenduses nende endi sõnu»."),
   ]},
  grammar("Kaudne kõne: ütles, et …; küsis, kas …; palus teha",
   "Пересказ чужих слов. Утверждение: «Olen väsinud.» → Ta ütles, et ta on väsinud (меняется лицо, время обычно остаётся). "
   "Вопрос да/нет: → küsis, kas …; вопрос с вопросительным словом: küsis, millal / miks / kus …. "
   "Просьба и приказ: palus / käskis / soovitas + da-инфинитив (Ta palus meil oodata) или palus, et + условное наклонение (Ta palus, et me ootaksime).", [
   M("Näitleja ütles: «Olen väsinud.» → Näitleja ütles, ___.", ["kas ta on väsinud", "et olen väsinud", "et ta on väsinud"], 2,
     "Утверждение → et; лицо меняется: olen → ta on."),
   G("«Kas piletiraha tagastatakse?» → Vaataja küsis, ___ piletiraha tagastatakse.", ["kas"], "Вопрос с ответом «да/нет» в косвенной речи сохраняет kas."),
   G("Lavastaja palus näitlejatel valjemini ___.", ["rääkida"], "palus (kellel?) + da-инфинитив: palus rääkida.", "rääkima"),
   M("Enne etendust kästi meil telefonid välja ___.", ["lülitama", "lülitada", "lülitanud"], 1,
     "käskima + da-инфинитив: kästi välja lülitada."),
   G("«Tulge varem!» → Olga palus, et me ___ varem.", ["tuleksime"], "palus, et + условное наклонение: me tuleksime.", "tulema"),
  ], minutes=6),
  review("Итог урока. Главное из интервью: идея родилась после разговора со зрительницей; близость публики сначала пугала; актёры всё делают сами; билеты покрывают около трети расходов, а поддержка только на год; молодёжь остаётся поговорить; новая постановка — о закрывающемся магазине. "
         "Вопросы часто проверяют перемену: Alguses … , nüüd …. "
         "Косвенная речь: ütles, et …; küsis, kas …; palus / käskis + da-инфинитив; palus, et me tuleksime."),
 ]})

# ---------------------------------------------------------------- d046 ilm ja ilmastikuohud (длинный текст)
L.append({
 "id": "d046", "day": 46, "version": 1, "skill": "kuulamine",
 "title": "Kui torm tuleb", "title_ru": "Когда приходит шторм", "topic": "ilm ja ilmastikuohud",
 "goal_ru": "Длинное аудирование (около 6 минут): радиоинтервью с синоптиком — как делают прогнозы, предупреждения, шторм, гроза, гололёд, жара. Грамматика — наречия и их степени сравнения: tugevasti, tugevamini, kõige tugevamini.",
 "blocks": [
  vocab([
   ("sünoptik", "синоптик", "Sünoptik ennustab nädalavahetuseks lund."),
   ("ilmaennustus", "прогноз погоды", "Kolme päeva ilmaennustus on üsna täpne."),
   ("hoiatus", "предупреждение", "Rannikule anti tormi tõttu punane hoiatus."),
   ("äike", "гроза", "Äikese ajal ei tohi järves ujuda."),
   ("üleujutus", "наводнение", "Üleujutus kahjustas rannaäärseid maju."),
   ("tuuleiil", "порыв ветра", "Tugev tuuleiil murdis puu pooleks."),
   ("kuumalaine", "волна жары", "Kuumalaine kestis kaks nädalat."),
   ("sademed", "осадки", "Lähipäevil on oodata sademeid."),
   ("kiilasjää", "голый лёд, гололедица", "Hommikul katab kõnniteid kiilasjää."),
  ]),
  {"type": "listening", "minutes": 22, "title": "Raadiointervjuu: sünoptiku töö", "plays": 2,
   "instruction_et": "Kuulake intervjuud kaks korda ja vastake küsimustele.",
   "instruction_ru": "Длинный текст (около 6 минут). Сначала 1–2 минуты на чтение вопросов. Во время первого прослушивания отмечайте ответы, во время второго — проверяйте. Вопросы идут в порядке текста; ключевые слова: täpsus, hoiatus, torm, äike, libedus, kuumus.",
   "transcript":
    "Saatejuht: Tere, head kuulajad! Ilmast räägivad kõik, aga vähesed teavad, kuidas ilmaennustus tegelikult sünnib. Täna on meil külas sünoptik Andres Kuusk, kes on seda tööd teinud üle viieteistkümne aasta. Tere tulemast!\n"
    "Andres: Tere! Rõõm siin olla.\n"
    "Saatejuht: Kuidas teie tööpäev välja näeb?\n"
    "Andres: Töötame vahetustega, sest ilm ei maga. Minu vahetus algab tavaliselt kell seitse õhtul ja lõpeb hommikul. Kõigepealt räägin kolleegiga, kes enne mind tööl oli, siis vaatan satelliidipilte, radarit ja vaatlusjaamade andmeid. Alles pärast seda avan arvutimudelid.\n"
    "Saatejuht: Kas arvuti ei tee siis kogu tööd ära?\n"
    "Andres: Arvuti teeb väga suure osa. Aga mudeleid on mitu ja sageli annavad need erineva vastuse. Üks lubab lund, teine vihma. Sünoptik peab teadma, milline mudel konkreetses olukorras paremini töötab. Näiteks mere lähedal eksivad mudelid sügisel sagedamini, sest vesi on siis õhust palju soojem.\n"
    "Saatejuht: Kui täpne on ilmaennustus tänapäeval?\n"
    "Andres: Homse ilma kohta eksime harva. Kuni viie päeva ennustus on samuti üsna usaldusväärne. Kui vaatame rohkem kui kümme päeva ette, saab rääkida ainult üldisest suunast, näiteks kas tuleb tavalisest soojem või külmem nädal. Kui keegi lubab teile juba mais täpselt öelda, kas jaanipäeval sajab, siis ärge teda uskuge.\n"
    "Saatejuht: Inimesed kurdavad ikka, et ilmajaam valetas.\n"
    "Andres: Seda kuulen isegi oma emalt. Tihti on asi selles, et inimene vaatab telefonist ainult väikest pilti. Kui seal on pilv ja vihmapiisk, arvab ta, et sajab terve päeva. Tegelikult võib see tähendada, et pärastlõunal tuleb üks lühike hoog ja sedagi mitte igal pool. Soovitan alati lugeda ka teksti, mitte ainult vaadata pilti.\n"
    "Saatejuht: Räägime ohtlikust ilmast. Millal te hoiatuse välja annate?\n"
    "Andres: Meil on kolm taset: kollane, oranž ja punane. Kollane tähendab: ole tähelepanelik. Oranž ütleb, et ilm on ohtlik ja plaanid tuleks üle vaadata. Punast kasutame harva, siis on oht juba inimeste elule. Hoiatuse andmine on raske otsus. Kui hoiatame liiga sageli, ei pööra inimesed sellele enam tähelepanu. Kui jätame hoiatamata, võib juhtuda õnnetus.\n"
    "Saatejuht: Millist tormi te ise kõige paremini mäletate?\n"
    "Andres: Kahe tuhande viienda aasta jaanuaritormi. Olin siis alles tudeng. Pärnus tõusis meri ligi kolm meetrit üle tavalise taseme ja vesi jõudis kesklinna tänavatele. Inimesi viidi kodudest ära paatidega. Just siis otsustasin, et tahan saada sünoptikuks.\n"
    "Saatejuht: Mida peaks inimene tegema, kui on oodata tormi?\n"
    "Andres: Lihtsaid asju, aga õigel ajal. Tooge õuest tuppa kõik, mis võib lendu minna: aiatoolid, batuudi, lillepotid. Ärge parkige autot puude alla. Laadige telefon täis, sest elekter võib mitmeks tunniks ära minna. Ja kõige tähtsam: ärge minge randa laineid pildistama. Igal aastal on keegi, kes tahab ilusat fotot ja satub ohtu.\n"
    "Saatejuht: Aga suvine äike?\n"
    "Andres: Äike on Eestis salakavalam kui torm, sest see tekib kiiresti. Lugege sekundeid välgu ja müristamise vahel. Kui jõuate lugeda vähem kui kolmkümmend, on äike nii lähedal, et tuleb minna majja või autosse. Üksiku puu alla varjuda ei tohi. Ja tuppa tuleks jääda veel pooleks tunniks pärast viimast müristamist.\n"
    "Saatejuht: Mis on teie arvates kõige alahinnatum ilmaoht?\n"
    "Andres: Kindlasti libedus. Torm jõuab uudistesse, kiilasjää mitte. Aga ühel libedal hommikul satub traumapunkti rohkem inimesi kui suure tormi ajal. Teine alahinnatud oht on kuumus. Kui öösel ei lähe jahedamaks, ei saa keha puhata ning eriti raske on see eakatele ja südamehaigetele.\n"
    "Saatejuht: Kas ilm on teie karjääri jooksul muutunud?\n"
    "Andres: Ilm on alati muutlik, aga kliima muutub samuti. Kuumalaineid on rohkem ja lumi püsib lühemat aega. Kõige selgemini näeb seda vihmasadude puhul: enne sadas mitu päeva tasapisi, nüüd tuleb sageli kuu sademete hulk vähem kui paari tunniga. Linnade torud ei ole selleks ehitatud.\n"
    "Saatejuht: Viimane küsimus. Kas te vaatate vabal päeval ilmaennustust?\n"
    "Andres: Ei vaata, ma vaatan aknast välja. Abikaasa ütleb, et ma olen ainus inimene meie peres, kes unustab alati vihmavarju koju.\n"
    "Saatejuht: Aitäh, Andres Kuusk!\n"
    "Andres: Aitäh teile!",
   "tasks": [
    M("Mida teeb Andres vahetuse alguses kõige esimesena?", ["Ta avab arvutimudelid.", "Ta räägib kolleegiga.", "Ta helistab vaatlusjaamadesse."], 1,
      "«Kõigepealt räägin kolleegiga, kes enne mind tööl oli … Alles pärast seda avan arvutimudelid»."),
    M("Miks on arvutimudelite kõrval vaja sünoptikut?", ["Mudelid annavad sageli erineva vastuse.", "Mudelid töötavad ainult päeval.", "Mudelid ei arvesta lund."], 0,
      "«mudeleid on mitu ja sageli annavad need erineva vastuse» — специалист решает, какой модели верить."),
    M("Mida saab öelda ilma kohta rohkem kui kümme päeva ette?", ["täpset temperatuuri", "seda, kas mingil päeval sajab", "ainult üldist suunda"], 2,
      "«Kui vaatame rohkem kui kümme päeva ette, saab rääkida ainult üldisest suunast»."),
    M("Miks arvavad inimesed Andrese sõnul tihti, et ennustus oli vale?", ["Nad vaatavad ainult pilti ega loe teksti.", "Nad kuulavad vana ennustust.", "Nende telefonid on aeglased."], 0,
      "«inimene vaatab telefonist ainult väikest pilti … Soovitan alati lugeda ka teksti, mitte ainult vaadata pilti»."),
    M("Mida tähendab oranž hoiatus?", ["Tuleb olla lihtsalt tähelepanelik.", "Ilm on ohtlik ja plaanid tuleks üle vaadata.", "Inimesed viiakse kodudest ära."], 1,
      "«Oranž ütleb, et ilm on ohtlik ja plaanid tuleks üle vaadata». «Будь внимателен» — это жёлтый уровень."),
    M("Miks ei saa hoiatusi anda liiga sageli?", ["See on liiga kallis.", "Seadus ei luba seda.", "Inimesed ei pööraks neile enam tähelepanu."], 2,
      "«Kui hoiatame liiga sageli, ei pööra inimesed sellele enam tähelepanu»."),
    T("2005. aasta jaanuaritormi ajal töötas Andres juba sünoptikuna.", False,
      "«Olin siis alles tudeng … Just siis otsustasin, et tahan saada sünoptikuks»."),
    M("Mida peab Andres tormi puhul kõige tähtsamaks?", ["laadida telefon täis", "parkida auto garaaži", "mitte minna randa pildistama"], 2,
      "«Ja kõige tähtsam: ärge minge randa laineid pildistama»."),
    T("Tuppa tuleb minna siis, kui välgu ja müristamise vahele jääb alla kolmekümne sekundi.", True,
      "«Kui jõuate lugeda vähem kui kolmkümmend, on äike nii lähedal, et tuleb minna majja või autosse»."),
    M("Miks on libedus Andrese arvates alahinnatud oht?", ["Sellest räägitakse uudistes vähe, kuid vigastatuid on palju.", "Seda esineb Eestis väga harva.", "Seda ei ole võimalik ennustada."], 0,
      "«Torm jõuab uudistesse, kiilasjää mitte. Aga ühel libedal hommikul satub traumapunkti rohkem inimesi kui suure tormi ajal»."),
    M("Millal on kuumus Andrese sõnul eriti raske?", ["kui sajab vihma", "kui ka öösel ei lähe jahedamaks", "kui tuul on tugev"], 1,
      "«Kui öösel ei lähe jahedamaks, ei saa keha puhata»."),
    M("Kuidas on vihmasadu muutunud?", ["Vihma sajab harva ja vähe.", "Vihma sajab mitu päeva tasapisi.", "Sageli sajab lühikese ajaga väga palju."], 2,
      "«enne sadas mitu päeva tasapisi, nüüd tuleb sageli kuu sademete hulk vähem kui paari tunniga» — «enne … nüüd …», второй вариант описывает прошлое."),
    T("Vabal päeval jälgib Andres ilmaennustust eriti hoolikalt.", False,
      "«Ei vaata, ma vaatan aknast välja» — и поэтому сам забывает зонт."),
   ]},
  grammar("Määrsõnad ja võrdlus: tugevasti, tugevamini, kõige tugevamini",
   "Наречие отвечает на вопрос «как?» и часто оканчивается на -lt или -sti: selge → selgelt / selgesti, ootamatu → ootamatult, kiire → kiiresti. "
   "Сравнительная степень — -mini: kiiremini, tugevamini, täpsemini; превосходная — kõige + -mini: kõige kiiremini. "
   "Особые формы: hästi → paremini, palju → rohkem (enam), halvasti → halvemini. "
   "Не путайте с прилагательным: tugev tuul (какой?), но tuul puhub tugevasti (как?).", [
   G("Eile puhus tuul palju ___ kui täna.", ["tugevamini", "tugevamalt"], "Как дул? + сравнение с kui → tugevamini (возможно и tugevamalt).", "tugev"),
   G("Vihm algas nii ___, et keegi ei jõudnud varju minna.", ["ootamatult"], "Как начался? ootamatu → ootamatult (неожиданно).", "ootamatu"),
   M("Äikese ajal tuleb käituda ___.", ["mõistlik", "mõistlikult", "mõistlikku"], 1,
     "käituma как? → наречие mõistlikult (разумно)."),
   M("Kõige ___ sadas eile Lõuna-Eestis.", ["palju", "paljum", "rohkem"], 2,
     "palju → rohkem → kõige rohkem (больше всего)."),
   G("Kolme päeva ilma oskavad sünoptikud ennustada ___ kui kümne päeva oma.", ["paremini"], "hästi → paremini: особая форма сравнительной степени.", "hästi"),
  ], minutes=6),
  review("Итог урока. Главное из интервью: модели расходятся, поэтому нужен синоптик; надёжно — до пяти дней; три уровня предупреждений; перед штормом убрать вещи и не ходить фотографировать волны; гроза — меньше 30 секунд между молнией и громом; недооценённые опасности — гололёд и жара; дожди стали короче и сильнее. "
         "В длинном тексте ловите маркеры порядка и важности: kõigepealt, alles pärast seda, kõige tähtsam. "
         "Наречия: selgelt, ootamatult, tugevamini, paremini, kõige rohkem."),
 ]})

# ---------------------------------------------------------------- d047 pühad ja kombed
L.append({
 "id": "d047", "day": 47, "version": 1, "skill": "kirjutamine",
 "title": "Tule meile jaanipäevaks!", "title_ru": "Приезжай к нам на Янов день!", "topic": "pühad ja kombed",
 "goal_ru": "Неофициальное письмо другу (около 140 слов): рассказать об эстонском Яновом дне и пригласить в гости. Короткий диалог о рождественских подарках. Грамматика — пожелания: olgu, toogu, elagu, las.",
 "blocks": [
  vocab([
   ("komme", "обычай", "Vana komme on hüpata üle jaanitule."),
   ("tähistama", "праздновать, отмечать", "Jaanipäeva tähistatakse enamasti maal."),
   ("jaanilõke", "костёр на Янов день", "Jaanilõke süüdatakse õhtul kella üheksa paiku."),
   ("ebausk", "суеверие", "Vanaema peab seda tarkuseks, mina ebausuks."),
   ("rahvakalender", "народный календарь", "Rahvakalendris on igal kuul oma tähtpäevad."),
   ("tähtpäev", "памятная дата, праздник", "Mardipäev on sügisene tähtpäev."),
   ("sant (mardi-, kadrisant)", "ряженый (на Мартинов или Катеринин день)", "Mardisandid laulavad ja soovivad perele head õnne."),
   ("sugulane", "родственник", "Jõulude ajal külastame sugulasi."),
   ("pidulik", "праздничный, торжественный", "Aastavahetuseks kaetakse pidulik laud."),
  ]),
  short(
   "Naine: Kuidas te sel aastal jõulukinkidega teete?\n"
   "Mees: Me loosime. Igaüks tõmbab ühe nime ja teeb kingituse ainult sellele inimesele.\n"
   "Naine: Hea mõte! Meil ostavad kõik kõigile ja jaanuaris on rahakott tühi.\n"
   "Mees: Meil oli varem samamoodi. Nüüd on hinnapiir kolmkümmend eurot ja lapsed saavad kingitusi ka vanavanematelt.\n"
   "Naine: Ja kes jõulutoidu teeb?\n"
   "Mees: Igaüks toob midagi kaasa. Mina hautan kapsaid, ema küpsetab piparkooke.", [
   M("Mitmele inimesele teeb kingituse iga pereliige mehe peres?", ["kõigile", "ühele", "kolmele"], 1,
     "«Igaüks tõmbab ühe nime ja teeb kingituse ainult sellele inimesele»."),
   M("Mille üle naine kurdab?", ["Ta ei oska kinke valida.", "Tema lapsed saavad liiga vähe kinke.", "Pärast jõule ei ole tal enam raha."], 2,
     "«Meil ostavad kõik kõigile ja jaanuaris on rahakott tühi»."),
   M("Mida teeb mees jõululauale?", ["kapsaid", "piparkooke", "praadi"], 0,
     "«Mina hautan kapsaid, ema küpsetab piparkooke» — hautama = тушить. Пипаркооки печёт мама."),
  ]),
  grammar("Soovid: olgu, toogu, elagu, las",
   "Пожелания и разрешения для третьего лица — форма на -gu / -ku: olema → olgu, tooma → toogu, saama → saagu, tulema → tulgu, elama → elagu, jätma → jätku. "
   "Olgu uus aasta rahulik! — Пусть новый год будет спокойным! "
   "Отрицание — ärgu: Keegi ärgu muretsegu. "
   "В разговорной речи — las + обычная форма: Las lapsed mängivad (пусть дети играют).", [
   G("___ uus aasta teile palju rõõmu!", ["toogu"], "Пожелание для 3-го лица: tooma → toogu (пусть принесёт).", "tooma"),
   G("Kes tahab sauna tulla, see ___ kohe!", ["tulgu"], "tulema → tulgu: пусть идёт сразу.", "tulema"),
   M("___ lapsed mängivad veel natuke!", ["Ärgu", "Olgu", "Las"], 2,
     "Дальше обычная форма mängivad → las. После ärgu была бы форма mängigu."),
   M("Keegi ___ jätku lõket valveta!", ["ärgu", "ära", "ei"], 0,
     "Запрет для 3-го лица: ärgu + форма на -gu/-ku: ärgu jätku."),
   G("Pere ja sõprade terviseks! ___ sõprus!", ["elagu"], "elama → elagu: «Да здравствует!»", "elama"),
  ], minutes=6),
  {"type": "writing", "minutes": 16, "title": "Kirjutamine: kiri sõbrale",
   "prompt_et": "Teie sõber Jonas elab Saksamaal ja õpib eesti keelt. Ta küsis, kuidas Eestis jaanipäeva tähistatakse. Kirjutage talle kiri (umbes 140 sõna):\n• kirjeldage, mida jaaniõhtul tehakse;\n• selgitage ühte vana kommet;\n• kutsuge ta jaanipäevaks külla ja andke nõu, mida kaasa võtta.",
   "prompt_ru": "Первый текст письменной части — письмо (около 140 слов), здесь неофициальное. Обращение на «sina» (sa, sind, sulle), живой тон, но полные предложения. Все три пункта обязательны: за пропущенный пункт снимают баллы.",
   "words": {"min": 120, "max": 160},
   "checklist": [
    "Дружеское обращение: Tere, Jonas! / Hei, Jonas!",
    "Первое предложение связано с его вопросом (Küsisid, kuidas …)",
    "Описано, что делают вечером 23 июня (костёр, еда, песни, танцы)",
    "Объяснён один старый обычай и его смысл",
    "Приглашение с датой и планом",
    "Совет, что взять с собой (Võta kindlasti kaasa …)",
    "Прощание (Ootan su vastust! / Kallistan) и имя; 120–160 слов"
   ],
   "phrases": ["Küsisid, kuidas …", "Kõige tähtsam on …", "Vanasti usuti, et …", "Tahaksin sind külla kutsuda.", "Võta kindlasti kaasa …", "Anna teada, kas …"],
   "model": "Tere, Jonas!\n\n"
    "Aitäh kirja eest! Küsisid, kuidas meil jaanipäeva tähistatakse. See on suve kõige oodatum püha ja linnad jäävad siis peaaegu tühjaks, sest kõik sõidavad maale.\n\n"
    "Pidu algab juba 23. juuni õhtul. Inimesed grillivad liha, laulavad, tantsivad ja istuvad varahommikuni lõkke ääres. Pimedaks ei lähegi, sest ööd on sel ajal väga lühikesed.\n\n"
    "Vanasti usuti, et jaanituli kaitseb inimesi ja põlde õnnetuste eest. Seepärast hüpatakse veel tänapäevalgi üle lõkke, et aasta oleks õnnelik. Ära karda, hüpatakse alles siis, kui tuli on väikeseks jäänud!\n\n"
    "Tahaksin sind sel aastal külla kutsuda. Sõidame 22. juunil koos minu vanaema juurde Võrumaale ja jääme sinna kolmeks päevaks. Võta kindlasti kaasa soe kampsun, kummikud ja sääsetõrjevahend, sest öösel on jahe ja sääski on palju.\n\n"
    "Anna teada, kas saad tulla!\n\n"
    "Kallistan\n"
    "Anna"},
  review("Итог урока. Сравните письмо с образцом по чек-листу: в дружеском письме важны личное обращение, ответ на вопрос друга и все три пункта задания. "
         "Для обычаев удобна безличная форма: tähistatakse, hüpatakse, vanasti usuti, et …. "
         "Пожелания: Olgu …!, Toogu …!, Elagu …!, запрет — ärgu jätku, в разговоре — las lapsed mängivad. "
         "Если чек-лист выполнен меньше чем на 80%, перепишите абзац про обычай: что делают и что это значило раньше."),
 ]})

# ---------------------------------------------------------------- d048 raamatud ja lugemine
L.append({
 "id": "d048", "day": 48, "version": 1, "skill": "lugemine",
 "title": "Kas raamat jääb ellu?", "title_ru": "Выживет ли книга?", "topic": "raamatud ja lugemine",
 "goal_ru": "Чтение в формате экзамена: соотнести утверждения с абзацами A–E и ответить на вопросы. Тема — как меняется чтение: аудиокниги, библиотеки, книжные клубы, дети. Грамматика — неопределённые местоимения: keegi, miski, mõni, mingi, ükski.",
 "blocks": [
  vocab([
   ("ilukirjandus", "художественная литература", "Talvel loen peamiselt ilukirjandust."),
   ("audioraamat", "аудиокнига", "Audioraamatut saab kuulata ka autoroolis."),
   ("laenutama", "брать (выдавать) на время в библиотеке", "Raamatukogust saab laenutada ka lauamänge."),
   ("kirjastus", "издательство", "Kirjastus annab aastas välja nelikümmend raamatut."),
   ("trükiarv", "тираж", "Luulekogu trükiarv oli ainult kolmsada."),
   ("süvenema (millesse?)", "углубляться, вникать (во что-то)", "Telefoni kõrval on raske raamatusse süveneda."),
   ("sõnavara", "словарный запас", "Lugemine rikastab lapse sõnavara."),
   ("tõlkija", "переводчик", "Tõlkija töötas romaani kallal kaks aastat."),
   ("lugemisklubi", "книжный клуб", "Lugemisklubi koguneb iga kuu esimesel teisipäeval."),
  ]),
  short(
   "Naine: Tere! Ma sooviksin selle raamatu laenutust pikendada.\n"
   "Mees: Kahjuks seda pikendada ei saa. Raamatule on järjekord, kuus inimest ootab.\n"
   "Naine: Oi, mul on veel sada lehekülge lugeda. Millal ma pean selle tagasi tooma?\n"
   "Mees: Tähtaeg on reedel. Aga e-raamatuna on see praegu vaba.\n"
   "Naine: Telefonist ma lugeda ei viitsi, silmad väsivad ära.\n"
   "Mees: Meilt saab laenutada ka e-lugeri. Selle ekraan silmi ei väsita.", [
   M("Miks ei saa laenutust pikendada?", ["Raamat on katki.", "Teised lugejad ootavad seda raamatut.", "Naisel on tasumata viivis."], 1,
     "«Raamatule on järjekord, kuus inimest ootab» — на книгу очередь."),
   M("Miks ei taha naine telefonist lugeda?", ["Silmad väsivad.", "Telefon on vana.", "E-raamat on kallis."], 0,
     "«Telefonist ma lugeda ei viitsi, silmad väsivad ära»."),
   M("Mida mees lõpuks pakub?", ["tuua raamat järgmisel nädalal", "osta raamat poest", "laenutada e-luger"], 2,
     "«Meilt saab laenutada ka e-lugeri» — e-luger = электронная книга (устройство)."),
  ]),
  {"type": "reading", "minutes": 16, "title": "Lugemine",
   "instruction_et": "Lugege teksti. Millises lõigus (A–E) räägitakse järgmisest? Seejärel vastake küsimustele.",
   "instruction_ru": "Задание как на экзамене: сначала быстро прочитайте все абзацы и дайте каждому короткий «ярлык». Затем соотносите утверждения. Последние вопросы идут не по порядку абзацев.",
   "text": "Kas raamat jääb ellu?\n\n"
    "A. Raamatu surma on ennustatud juba palju kordi: siis, kui tuli raadio, siis, kui tuli televiisor, ja muidugi siis, kui tuli internet. Ometi ilmub Eestis igal aastal tuhandeid uusi raamatuid, mida on nii väikese rahva kohta väga palju. Muutunud on hoopis trükiarvud. Kui nelikümmend aastat tagasi võis romaani trükkida kümneid tuhandeid eksemplare, siis nüüd peab kirjastus tuhandet müüdud raamatut juba heaks tulemuseks.\n\n"
    "B. Sotsiaaltöötaja Riina Oja ei olnud kümme aastat ühtegi romaani lõpuni lugenud. «Õhtul olin nii väsinud, et jäin teisel leheküljel magama,» tunnistab ta. Nüüd kuulab ta raamatuid tööle sõites ja nõusid pestes ning on aastaga läbi saanud kakskümmend teost. Mõni tuttav on talle öelnud, et kuulamine ei ole päris lugemine. Riinat see ei häiri: lugu jääb meelde ühtemoodi hästi.\n\n"
    "C. Ajuteadlased on kahe viisi erinevust uurinud. Lihtsa jutustuse puhul ei ole suurt vahet, kas inimene loeb või kuulab. Keerulise teabeteksti puhul saavad aga lugejad sisust paremini aru, sest nad võivad peatuda ja raske koha juurde tagasi minna. Samuti on leitud, et paberilt loetakse pikki tekste tähelepanelikumalt kui ekraanilt, kus pilk kipub ridadest üle libisema.\n\n"
    "D. Raamatukogud on ajaga kaasa läinud. Seal saab töötada, mängida lauamänge, laenutada matkavarustust või õmblusmasinat ja osaleda lugemisklubis. Mõni püsikunde nuriseb, et vaikust on jäänud vähemaks. Raamatukoguhoidjad vastavad, et maja, kuhu keegi ei tule, ei aita ka raamatut. Pealegi lahkub suur osa neist, kes tulid õmblusmasina järele, siiski ka raamatuga.\n\n"
    "E. Kõige rohkem tehakse muret laste pärast. Õpetajate sõnul on klassis üha rohkem õpilasi, kes ei suuda süveneda pikemasse teksti kui paar lehekülge. Keelamisest ja sundimisest on aga vähe kasu. Palju paremini mõjub see, kui lapsele loetakse ette ka siis, kui ta juba ise lugeda oskab, ning kui ta tohib raamatu ise valida. Pole midagi halba selles, kui valituks osutub koomiks.",
   "tasks": [
    M("Millises lõigus antakse nõu, kuidas lugemishuvi äratada?", ABC, 4,
      "E: «Palju paremini mõjub see, kui lapsele loetakse ette … ning kui ta tohib raamatu ise valida»."),
    M("Millises lõigus võrreldakse lugemist ja kuulamist uuringute põhjal?", ABC, 2,
      "C: «Ajuteadlased on kahe viisi erinevust uurinud». В B тоже говорится об аудиокнигах, но это личный опыт, а не исследование."),
    M("Millises lõigus on juttu sellest, et ühte raamatut trükitakse ja müüakse varasemast vähem?", ABC, 0,
      "A: «Muutunud on hoopis trükiarvud … nüüd peab kirjastus tuhandet müüdud raamatut juba heaks tulemuseks»."),
    M("Millises lõigus kirjeldab inimene, kuidas ta leidis tee tagasi raamatute juurde?", ABC, 1,
      "B: Риина десять лет не дочитывала романы, а теперь «on aastaga läbi saanud kakskümmend teost»."),
    M("Millises lõigus räägitakse asutusest, mille roll on laienenud?", ABC, 3,
      "D: «Raamatukogud on ajaga kaasa läinud. Seal saab töötada, mängida lauamänge, laenutada matkavarustust …»."),
    T("Eestis ilmub igal aastal üha vähem uusi raamatuid, praegu ainult mõnisada.", False,
      "A: «Ometi ilmub Eestis igal aastal tuhandeid uusi raamatuid». Уменьшились тиражи, а не число названий."),
    M("Miks saavad lugejad keerulisest tekstist paremini aru kui kuulajad?", ["Nad saavad peatuda ja tagasi minna.", "Nad loevad vaikses kohas.", "Neil on parem haridus."], 0,
      "C: «sest nad võivad peatuda ja raske koha juurde tagasi minna»."),
    M("Kuidas vastavad raamatukoguhoidjad kriitikale?", ["Nad lubavad vaikuse taastada.", "Nad soovitavad lugeda kodus.", "Nad ütlevad, et tühi raamatukogu ei aita ka raamatut."], 2,
      "D: «maja, kuhu keegi ei tule, ei aita ka raamatut»."),
    T("Autori arvates ei tohiks lapsed koomikseid lugeda.", False,
      "E: «Pole midagi halba selles, kui valituks osutub koomiks» — в комиксе нет ничего плохого."),
   ]},
  grammar("Keegi, miski, mõni, mingi, ükski",
   "keegi — кто-то, miski — что-то; с отрицанием — никто, ничто: Keegi ei tulnud. Частица -gi/-ki стоит после падежного окончания: kellegi, kedagi, kellelegi; millegi, midagi, millestki. "
   "mõni (мн. ч. mõned) — некоторый, иной. mingi — какой-то (неизвестно какой): mingi raamat, mingist raamatust. "
   "ükski — ни один, только с отрицанием; партитив ühtegi: Ma ei lugenud ühtegi raamatut.", [
   G("Kas ___ on minu raamatukogukaarti näinud?", ["keegi"], "Кто-нибудь (подлежащее) → keegi.", "кто-нибудь"),
   G("Lugemissaalis ei olnud ___, kellelt nõu küsida.", ["kedagi"], "Отрицание ei olnud + партитив: keegi → kedagi.", "keegi"),
   M("Ma ei ole lugenud ___ selle autori raamatut.", ["mõnda", "ühtegi", "kedagi"], 1,
     "«Ни одной книги» → отрицание + ühtegi. mõnda употребляется в утвердительных предложениях, kedagi — о людях."),
   M("___ lapsed loevad iga päev, teised peaaegu üldse mitte.", ["Mõned", "Keegi", "Ükski"], 0,
     "«Некоторые …, другие …» → mõned …, teised …."),
   G("Sõber rääkis vaimustusega ___ uuest romaanist, aga ma ei mäleta pealkirja.", ["mingist"], "rääkima millest? → mingi + -st: mingist uuest romaanist.", "mingi"),
  ], minutes=6),
  review("Итог урока. «Ярлыки» абзацев: A — тиражи, B — личный опыт с аудиокнигами, C — исследования, D — новая роль библиотек, E — дети. "
         "Ловушка этого задания: об аудиокнигах говорят и B, и C, но только в C есть исследования. Читайте формулировку до конца (uuringute põhjal). "
         "Местоимения: Keegi ei tulnud, ei olnud kedagi, ei lugenud ühtegi raamatut, mõned …, teised …, mingist romaanist."),
 ]})

# ---------------------------------------------------------------- d049 kosmos (мини-пробный экзамен)
L.append({
 "id": "d049", "day": 49, "version": 1, "skill": "proovieksam",
 "title": "Väike proovieksam: kosmos", "title_ru": "Мини-пробный экзамен: космос", "topic": "kosmos ja tulevikutehnoloogia",
 "goal_ru": "Письмо, аудирование и чтение в сжатом виде по таймеру, тема — космос и технологии будущего. Итог седьмой недели и повторение грамматики недели.",
 "blocks": [
  {"type": "intro", "minutes": 1, "title": "Reeglid",
   "text": "Работайте без словаря и подсказок, как на экзамене. Не открывайте расшифровку и образцы до конца урока. Порядок частей как на настоящем экзамене: письмо → аудирование → чтение. Аудиотекст звучит только один раз."},
  vocab([
   ("orbiit", "орбита", "Satelliit jõudis edukalt orbiidile."),
   ("tiirlema", "вращаться, обращаться (вокруг)", "Kuu tiirleb ümber Maa."),
   ("kosmoseprügi", "космический мусор", "Kosmoseprügi ohustab töötavaid satelliite."),
   ("kokkupõrge", "столкновение", "Kokkupõrge purustas mõlemad satelliidid."),
   ("teadlaskond", "научное сообщество", "Teadlaskond on selles küsimuses üksmeelne."),
   ("katsetama", "испытывать, пробовать", "Tudengid katsetavad uut kaamerat."),
   ("kaugseire", "дистанционное зондирование", "Kaugseire näitab, kus mets on haige."),
  ], minutes=4),
  {"type": "writing", "minutes": 11, "title": "1. Kirjutamine (lühike)",
   "prompt_et": "Teie linna teaduskeskuses avatakse kosmosenäitus. Soovite sinna minna kursusekaaslastega. Kirjutage keskuse töötajale lühike kiri:\n• tutvustage oma rühma ja öelge, millal soovite tulla;\n• küsige giidi ja hinna kohta;\n• küsige, kas näitusel tohib pildistada.",
   "words": {"min": 60, "max": 90},
   "checklist": ["Официальное обращение: Lugupeetud … / Tere!", "Кто вы, сколько вас и когда хотите прийти", "Вопросы об экскурсоводе и цене", "Вопрос о фотосъёмке", "Прощание, имя и контакт"],
   "phrases": ["Sooviksime külastada …", "Meie rühmas on … inimest.", "Kas oleks võimalik tellida …?", "Kui palju maksab …?", "Kas näitusel tohib …?", "Ette tänades"],
   "model": "Tere!\n\nÕpin täiskasvanute gümnaasiumis ja sooviksin koos kursusekaaslastega külastada Teie uut kosmosenäitust. Meie rühmas on kaksteist inimest ja meile sobiks kõige paremini reede, 12. veebruar, pärast kella viit.\n\nKas oleks võimalik tellida eestikeelne giid? Palun teatage ka, kui palju maksab ekskursioon ja kas rühmale on piletid soodsamad.\n\nLisaks sooviksin teada, kas näitusel tohib pildistada, sest teeme sellest kursuse lehele loo.\n\nEtte tänades\nOleg Ivanov\ntel 5123 4567"},
  {"type": "listening", "minutes": 7, "title": "2. Kuulamine", "plays": 1,
   "instruction_ru": "Как первое задание на экзамене — текст звучит только ОДИН раз. Сначала прочитайте вопросы (1 минута).",
   "transcript":
    "Tere! Saates «Teadusminutid» räägime täna sellest, mida on kosmosest kasu inimesel, kes elab maa peal. Paljud peavad kosmoseuuringuid kalliks lõbuks, kuid tegelikult kasutame nende tulemusi iga päev. Ilma satelliitideta ei töötaks telefoni kaardirakendus ega oleks ilmaennustus nii täpne.\n"
    "Eestis kasutatakse satelliidipilte näiteks põllumajanduses. Varem sõitis ametnik ise kohale, et kontrollida, kas heinamaa on niidetud. Nüüd on see enamasti satelliidipildilt näha ja kohale minnakse ainult siis, kui pilt jääb ebaselgeks. Nii hoitakse kokku nii aega kui ka kütust.\n"
    "Metsateadlased jälgivad piltide abil, kus puud on kuivamas. Haige mets paistab kosmosest teist värvi juba enne, kui inimene seda metsas märkab. Satelliidil on siiski üks nõrk koht: tavaline kaamera ei näe läbi pilvede. Eesti sügises on see tõsine mure, seepärast kasutatakse lisaks ka radarit.\n"
    "Kosmosetehnoloogiaga tegelevad ka tudengid. Tartus ehitasid nad satelliidi, mis kaalus umbes ühe kilogrammi. Juhendajate sõnul ei olnud kõige väärtuslikum mitte satelliit ise, vaid inimesed, kes seda ehitades õppisid. Mitu endist tudengit on hiljem asutanud oma ettevõtte.",
   "tasks": [
    M("Mida arvavad paljud inimesed kosmoseuuringutest?", ["Need on ohtlikud.", "Need on kallis lõbu.", "Need on igapäevaelus vajalikud."], 1,
      "«Paljud peavad kosmoseuuringuid kalliks lõbuks, kuid tegelikult …» — после kuid идёт уже мнение автора."),
    M("Millal sõidab ametnik nüüd ise heinamaad vaatama?", ["kui satelliidipilt on ebaselge", "igal kevadel", "kui talunik seda palub"], 0,
      "«kohale minnakse ainult siis, kui pilt jääb ebaselgeks»."),
    T("Metsas kõndiv inimene märkab haigeid puid varem kui satelliit.", False,
      "«Haige mets paistab kosmosest teist värvi juba enne, kui inimene seda metsas märkab» — наоборот, со спутника видно раньше."),
    M("Miks kasutatakse lisaks kaamerale radarit?", ["Radar on odavam.", "Radar kaalub vähem.", "Kaamera ei näe läbi pilvede."], 2,
      "«tavaline kaamera ei näe läbi pilvede … seepärast kasutatakse lisaks ka radarit»."),
    M("Mis oli juhendajate arvates tudengite satelliidi juures kõige väärtuslikum?", ["satelliidi väike kaal", "inimesed, kes ehitades õppisid", "satelliidi tehtud pildid"], 1,
      "«kõige väärtuslikum mitte satelliit ise, vaid inimesed, kes seda ehitades õppisid»."),
   ]},
  {"type": "reading", "minutes": 10, "title": "3. Lugemine",
   "instruction_ru": "Прочитайте текст и ответьте на вопросы. Время — 10 минут.",
   "text": "Kes koristab kosmose ära?\n\n"
    "Kui räägitakse prügist, mõtleme tavaliselt metsa alla visatud kilekottidele. Prügi on aga ka meie peade kohal. Ümber Maa tiirleb kümneid tuhandeid suuremaid esemeid, millest ei ole enam kellelegi kasu: vanad satelliidid, raketiosad ja kokkupõrgetes tekkinud tükid. Väiksemaid osakesi on miljoneid.\n\n"
    "Esmapilgul tundub, et kosmoses on ruumi piisavalt. Häda on aga kiiruses. Orbiidil liiguvad esemed nii kiiresti, et isegi sentimeetrine metallitükk võib satelliidi rikkuda. Iga kokkupõrge tekitab omakorda uusi tükke, mis suurendavad järgmise kokkupõrke ohtu. Teadlased kardavad, et ühel hetkel ei saa mõnda orbiiti enam üldse kasutada.\n\n"
    "Lahendusi otsitakse kahes suunas. Esiteks püütakse uut prügi vältida: satelliit peab pärast töö lõppu alla tulema ja atmosfääris ära põlema. Teiseks katsetatakse seadmeid, mis püüaksid vanad esemed kinni võrgu, magneti või robotkäe abil. Tehniliselt on see võimalik, kuid väga kallis.\n\n"
    "Veel keerulisem on küsimus, kes peaks maksma. «Igaüks tahab kosmost kasutada, aga keegi ei taha seda koristada,» ütleb kosmoseõiguse ekspert Piret Lill. Pealegi kuulub vana satelliit endiselt riigile, kes selle üles saatis, ja teised ei tohi seda ilma loata puutuda. Lille arvates aitaks sama põhimõte, mis kehtib pudelite puhul: kes saadab midagi üles, maksab tagatisraha ja saab selle tagasi siis, kui on enda järelt koristanud.",
   "tasks": [
    M("Miks on ka väike metallitükk orbiidil ohtlik?", ["See liigub väga kiiresti.", "See on väga kuum.", "See kukub maa peale."], 0,
      "«Orbiidil liiguvad esemed nii kiiresti, et isegi sentimeetrine metallitükk võib satelliidi rikkuda»."),
    M("Mida teadlased kardavad?", ["et prügi langeb linnadele", "et satelliidid lähevad kallimaks", "et mõni orbiit muutub kasutuskõlbmatuks"], 2,
      "«ühel hetkel ei saa mõnda orbiiti enam üldse kasutada» — kasutuskõlbmatu = непригодный."),
    T("Vanade esemete kinnipüüdmine on tehniliselt võimatu.", False,
      "«Tehniliselt on see võimalik, kuid väga kallis»."),
    M("Miks ei tohi vana satelliiti lihtsalt ära koristada?", ["See võib plahvatada.", "See kuulub endiselt riigile, kes selle üles saatis.", "Keegi ei tea, kus see asub."], 1,
      "«kuulub vana satelliit endiselt riigile, kes selle üles saatis, ja teised ei tohi seda ilma loata puutuda»."),
    M("Millise lahenduse pakub Piret Lill?", ["keelata uute satelliitide saatmine", "anda kogu töö ühele riigile", "küsida tagatisraha nagu pudelite puhul"], 2,
      "«sama põhimõte, mis kehtib pudelite puhul: kes saadab midagi üles, maksab tagatisraha» — tagatisraha = залог."),
   ]},
  grammar("Kordamine: 7. nädala grammatika",
   "Повторение тем недели: даты, падежи множественного числа, косвенная речь, наречия, пожелания на -gu, неопределённые местоимения.", [
   G("Tartu tudengite satelliit saadeti orbiidile 7. ___ 2013.", ["mail"], "Когда? → 7. mail (seitsmendal mail).", "mai"),
   G("Vanade ___ osad tiirlevad endiselt ümber Maa.", ["satelliitide"], "Чьи части? → генитив мн. ч.: vanade satelliitide osad.", "satelliit"),
   M("Õpilane küsis giidilt, ___ Marsil on vett.", ["et", "kuna", "kas"], 2,
     "Вопрос «да/нет» в косвенной речи → kas."),
   G("Uus kaamera pildistab palju ___ kui vana.", ["täpsemini", "täpsemalt"], "Как? + сравнение: täpselt → täpsemini (или täpsemalt).", "täpne"),
   G("___ see lend teile palju uusi teadmisi!", ["toogu"], "Пожелание для 3-го лица: tooma → toogu.", "tooma"),
   M("Praegu ei ela Marsil mitte ___.", ["keegi", "mõni", "igaüks"], 0,
     "«Никто» → отрицание + (mitte) keegi."),
  ], minutes=4),
  review("Теперь откройте образцы и расшифровку. Проходной балл экзамена — 60% от общей суммы, и ни одна часть не может быть 0. "
         "Отметьте, в какой части результат ниже 60%: в следующем круге уделите ей больше внимания. "
         "Седьмая неделя пройдена: Евросоюз, архитектура, кино и театр, погода, праздники, книги, космос. Новые уроки приходят автоматически с обновлениями базы.",
         title="Tulemus"),
 ]})
