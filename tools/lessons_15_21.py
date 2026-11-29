# -*- coding: utf-8 -*-
# Уроки 15–21 (неделя 3, 29.11.2026): экономика, политика и государство, СМИ, общество,
# безопасность, семья и демография, путешествия. Все тексты учебные, имена и цифры вымышлены.

def M(q, options, answer, explain):
    return {"kind": "mc", "q": q, "options": options, "answer": answer, "explain_ru": explain}

def T(q, answer, explain):
    return {"kind": "tf", "q": q, "answer": answer, "explain_ru": explain}

def G(q, answer, explain, hint=None):
    d = {"kind": "gap", "q": q, "answer": answer if isinstance(answer, list) else [answer], "explain_ru": explain}
    if hint: d["hint"] = hint
    return d

VOCAB_RU = "Нажмите на слово, чтобы услышать его. Перевод скрыт: нажмите на него, чтобы открыть или снова скрыть."
ABC = ["A", "B", "C", "D", "E"]

def vocab(items, minutes=5):
    return {"type": "vocab", "minutes": minutes, "title": "Sõnavara", "instruction_ru": VOCAB_RU,
            "items": [{"et": a, "ru": b, "example": c} for a, b, c in items]}

def short(transcript, tasks, title="Lühidialoog"):
    return {"type": "listening", "minutes": 5, "title": title, "plays": 2,
            "instruction_ru": "Короткий диалог (30–40 секунд), как в первых заданиях экзамена. Сначала прочитайте вопросы, потом слушайте. Расшифровку откройте только после проверки.",
            "transcript": transcript, "tasks": tasks}

def grammar(title, rule, tasks, minutes=5):
    return {"type": "grammar", "minutes": minutes, "title": title, "rule_ru": rule,
            "instruction_ru": "Короткое напоминание правила — сразу переходите к упражнениям. Ответ проверяется автоматически.",
            "tasks": tasks}

def review(text, title="Kokkuvõte"):
    return {"type": "review", "minutes": 3, "title": title, "text": text}

L = []

# ---------------------------------------------------------------- d015 majandus
L.append({
 "id": "d015", "day": 15, "version": 1, "skill": "lugemine",
 "title": "Miks palgatõus ei tundu tõusuna?", "title_ru": "Почему рост зарплаты не ощущается", "topic": "majandus",
 "goal_ru": "Чтение экономической статьи: цены, зарплаты, кредиты. Грамматика — косвенное наклонение (-vat), которое постоянно встречается в новостях.",
 "blocks": [
  vocab([
   ("hinnatõus", "рост цен", "Toiduainete hinnatõus on viimastel kuudel aeglustunud."),
   ("ostujõud", "покупательная способность", "Kui palgad tõusevad hindadest aeglasemalt, väheneb inimeste ostujõud."),
   ("sissetulek", "доход", "Pere sissetulek ei ole viimasel aastal kasvanud."),
   ("kokku hoidma", "экономить", "Paljud pered hoiavad kokku meelelahutuse arvelt."),
   ("intressimäär", "процентная ставка", "Intressimäärade langus teeb laenu odavamaks."),
   ("majanduskasv", "экономический рост", "Ekspordi vähenemine pidurdas majanduskasvu."),
   ("toimetulek", "материальное положение, способность сводить концы с концами", "Pensionäride toimetulek on muutunud raskemaks."),
   ("konkurentsivõime", "конкурентоспособность", "Kõrged energiahinnad vähendavad ettevõtete konkurentsivõimet."),
   ("tagasihoidlik", "скромный, умеренный", "Palgatõus oli sel aastal tagasihoidlik."),
  ]),
  short(
   "Naine: Kas sa lugesid, et analüütikud ootavad järgmisel aastal hinnatõusu aeglustumist?\n"
   "Mees: Lugesin. Aga minu arved pole sellest küll väiksemaks jäänud. Kodulaen läks pool aastat tagasi kallimaks.\n"
   "Naine: Kas sa oled mõelnud pangaga uuesti läbi rääkida? Mina sain marginaali vähendada, kui viisin palga teise panka.\n"
   "Mees: Ei ole veel. Pean kõigepealt vaatama, kui palju lepingu muutmine maksab.\n"
   "Naine: Küsi pakkumist vähemalt kahest pangast. Võrdlemine on ju tasuta.", [
   M("Mis juhtus mehe kodulaenuga?", ["See läks kallimaks.", "See sai makstud.", "See jäi samaks."], 0,
     "«Kodulaen läks pool aastat tagasi kallimaks» — кредит подорожал полгода назад."),
   M("Kuidas sai naine marginaali vähendada?", ["Ta maksis osa laenust ette.", "Ta viis oma palga teise panka.", "Ta võttis uue laenu."], 1,
     "«Mina sain marginaali vähendada, kui viisin palga teise panka»."),
   M("Mida naine mehele soovitab?", ["Oodata järgmise aastani.", "Küsida pakkumist vähemalt kahest pangast.", "Lepingut mitte muuta."], 1,
     "«Küsi pakkumist vähemalt kahest pangast» — сравнить предложения хотя бы двух банков."),
  ]),
  {"type": "reading", "minutes": 16, "title": "Lugemine",
   "instruction_et": "Lugege artiklit ja vastake küsimustele.",
   "instruction_ru": "Сначала прочитайте текст целиком, затем отвечайте. Ответы идут в порядке текста. В вопросах — синонимы, а не те же слова, что в тексте.",
   "text": "Miks palgatõus ei tundu tõusuna?\n\n"
    "Statistika järgi on keskmine palk viimase viie aastaga tõusnud ligi kolmandiku võrra. Ometi ütleb iga teine küsitlusele vastanu, et tema elu ei ole sellest paremaks läinud. Majandusteadlaste sõnul pole selles midagi imelikku: oluline ei ole palga suurus, vaid see, mida selle eest osta saab.\n\n"
    "Kui hinnad tõusevad sama kiiresti kui palgad, jääb inimeste ostujõud samaks. Kui aga hinnad kasvavad kiiremini, muutub elu tegelikult kallimaks, kuigi palgalehel on suurem summa. Just nii juhtus mõni aasta tagasi, kui energia- ja toiduhinnad järsult tõusid. «Paljud pered tundsid, et peavad iga kuu rohkem kokku hoidma, ja see mälestus on püsinud,» selgitab majandusanalüütik Kristi Mets.\n\n"
    "Teine põhjus on see, et keskmine palk ei räägi kõigist ühtemoodi. Kõige rohkem on palgad tõusnud info- ja kommunikatsioonitehnoloogia ning finantssektoris. Teeninduses, kaubanduses ja kultuurivaldkonnas on tõus olnud tagasihoidlikum. Lisaks elavad paljud inimesed pensionist või toetustest, mis ei kasva alati samas tempos.\n\n"
    "Kolmandaks mõjutavad inimeste toimetulekut laenud. Kodulaenu intress sõltub Euroopa Keskpanga otsustest. Kui intressimäärad tõusevad, suureneb igakuine makse ka siis, kui sissetulek jääb samaks. «Laenumakse kasv võib ühe pere eelarvest ära süüa kogu palgatõusu,» märgib Mets.\n\n"
    "Analüütikud rõhutavad siiski, et olukord ei ole lootusetu. Viimasel aastal on hinnatõus aeglustunud ja palgad on kasvanud sellest kiiremini. Kui see suund jätkub, peaksid inimesed seda paari aasta jooksul ka oma rahakotis tundma. Seni soovitavad eksperdid pidada eelarvet ja regulaarselt teenuste hindu võrrelda, sest lepingute ülevaatamine aitab sageli säästa rohkem, kui arvatakse.",
   "tasks": [
    M("Mida näitas küsitlus?", ["Pooled vastanutest ei tunne, et nende elu oleks paranenud.", "Enamik vastanutest on oma palgaga rahul.", "Kolmandik vastanutest on palgatõusu saanud."], 0,
      "«iga teine küsitlusele vastanu» — каждый второй, то есть половина, говорит, что жизнь не стала лучше. «kolmandiku võrra» относится к росту зарплаты, а не к опросу."),
    M("Mis on majandusteadlaste arvates kõige olulisem?", ["palga suurus", "see, mida palga eest osta saab", "maksude suurus"], 1,
      "«oluline ei ole palga suurus, vaid see, mida selle eest osta saab» — конструкция ei ole …, vaid … («не …, а …»)."),
    T("Kui palgad ja hinnad tõusevad ühe kiirusega, väheneb ostujõud.", False,
      "«Kui hinnad tõusevad sama kiiresti kui palgad, jääb inimeste ostujõud samaks» — покупательная способность остаётся прежней, а не уменьшается."),
    M("Miks tunnevad paljud pered siiani, et elu on kallim?", ["Nad mäletavad aega, mil energia ja toit järsult kallinesid.", "Nende palgad on langenud.", "Nad on kaotanud töö."], 0,
      "«kui energia- ja toiduhinnad järsult tõusid … see mälestus on püsinud» — воспоминание о резком росте цен осталось."),
    M("Millises valdkonnas on palgad tõusnud kõige vähem?", ["IKT-sektoris", "finantssektoris", "kaubanduses"], 2,
      "«Teeninduses, kaubanduses ja kultuurivaldkonnas on tõus olnud tagasihoidlikum» — tagasihoidlik = скромный. ИКТ и финансы, наоборот, выросли больше всего."),
    T("Pensionid ja toetused kasvavad alati sama kiiresti kui palgad.", False,
      "«pensionist või toetustest, mis ei kasva alati samas tempos» — не всегда растут тем же темпом."),
    M("Miks võib pere tunda end vaesemana, kuigi sissetulek ei muutu?", ["Maksud on tõusnud.", "Laenumakse suureneb intressimäärade tõusu tõttu.", "Pank on lepingu lõpetanud."], 1,
      "«Kui intressimäärad tõusevad, suureneb igakuine makse ka siis, kui sissetulek jääb samaks»."),
    M("Mida eksperdid soovitavad?", ["pidada eelarvet ja võrrelda teenuste hindu", "võtta uus laen", "vahetada töökohta"], 0,
      "«soovitavad eksperdid pidada eelarvet ja regulaarselt teenuste hindu võrrelda»."),
   ]},
  grammar("Kaudne kõneviis (-vat)",
   "Косвенное наклонение передаёт чужие слова, за которые говорящий не ручается (очень часто в новостях: «по словам…, говорят, что…»). "
   "Образуется от основы ma-инфинитива + -vat: tõusma → tõusvat, olema → olevat, tulema → tulevat, teadma → teadvat. "
   "Лицо и число не меняются: ma/ta/nad olevat. Прошедшее время: olevat + -nud (olevat tõusnud). Отрицание: ei olevat, ei tõusvat.", [
   G("Analüütikute sõnul ___ hinnatõus aeglustunud.", ["olevat"], "Прошедшее в косвенном наклонении: olevat + -nud форма (aeglustunud).", "olema"),
   G("Ajalehe teatel ___ elektri hind järgmisel kuul.", ["tõusvat"], "tõusma → основа tõus- + -vat = tõusvat.", "tõusma"),
   G("Kristi Metsa sõnul ___ pered rohkem kokku hoidma.", ["pidavat"], "pidama → pida- + -vat = pidavat; лицо (pered) форму не меняет.", "pidama"),
   M("Ta ütles, et ta ei tea sellest midagi. → Ta ___ sellest midagi.", ["ei teadvat", "ei teavat", "ei teaks"], 0,
     "teadma → tead- + -vat = teadvat. «ei teaks» — условное наклонение (не знал бы)."),
   M("Milline lause on kaudses kõneviisis?", ["Palgad olevat tõusnud.", "Palgad oleksid tõusnud.", "Palgad on tõusnud."], 0,
     "-vat — признак косвенного наклонения. -ksid — условное наклонение, «on tõusnud» — обычное изъявительное."),
  ], minutes=6),
  review("Итог урока. Главное в экономических текстах: разница между ростом зарплаты и ростом покупательной способности (ostujõud), конструкция «ei ole …, vaid …» и сравнения (kiiremini, tagasihoidlikum). "
         "В новостях часто встречается косвенное наклонение: «Hinnad olevat tõusnud» = говорят, что цены выросли. "
         "Если в чтении были ошибки, найдите в тексте предложение-доказательство к каждому вопросу и подчеркните синоним (tagasihoidlik ≈ väike)."),
 ]})

# ---------------------------------------------------------------- d016 poliitika ja riik (длинный текст)
L.append({
 "id": "d016", "day": 16, "version": 1, "skill": "kuulamine",
 "title": "Kuidas sünnib seadus?", "title_ru": "Как рождается закон", "topic": "poliitika ja riik",
 "goal_ru": "Длинное аудирование (около 6 минут), как в последних заданиях экзамена: радиоинтервью о том, как в Эстонии принимают законы. Грамматика — падежи saav (-ks) и olev (-na).",
 "blocks": [
  vocab([
   ("eelnõu", "законопроект", "Valitsus saatis eelnõu Riigikogule."),
   ("algatama", "инициировать, вносить (законопроект)", "Seaduse muutmise algatas sotsiaalkomisjon."),
   ("kooskõlastama", "согласовывать", "Ministeerium kooskõlastab eelnõu teiste ministeeriumidega."),
   ("huvirühm", "группа интересов", "Eelnõu arutati läbi ka huvirühmade esindajatega."),
   ("muudatusettepanek", "поправка", "Opositsioon esitas eelnõule kakskümmend muudatusettepanekut."),
   ("vastu võtma (seadust)", "принимать (закон)", "Riigikogu võttis seaduse vastu 58 poolthäälega."),
   ("välja kuulutama", "провозглашать, подписывать (закон — о президенте)", "President keeldus seadust välja kuulutamast."),
   ("jõustuma", "вступать в силу", "Uus seadus jõustub järgmise aasta 1. jaanuaril."),
   ("pöördumine", "обращение", "Pöördumisele andis allkirja üle kolme tuhande inimese."),
  ]),
  {"type": "listening", "minutes": 22, "title": "Raadiointervjuu: kuidas sünnib seadus", "plays": 2,
   "instruction_et": "Kuulake intervjuud kaks korda ja vastake küsimustele.",
   "instruction_ru": "Длинный текст (около 6 минут): сначала 1–2 минуты на чтение вопросов. Во время первого прослушивания отмечайте ответы, во время второго — проверяйте. Вопросы идут в порядке текста.",
   "transcript":
    "Saatejuht: Tere, head kuulajad! Saates «Riik ja meie» räägime täna sellest, kuidas Eestis sünnib seadus. Stuudios on politoloog Mari Kask. Tere tulemast!\n"
    "Mari: Tere! Mul on hea meel, et see teema lõpuks põhjalikumalt jutuks tuleb.\n"
    "Saatejuht: Paljud arvavad, et seaduse kirjutab mõni ametnik ühe päevaga valmis ja Riigikogu vajutab lihtsalt nuppu. Kui palju selles tõtt on?\n"
    "Mari: Väga vähe. Tavaliselt kulub idee tekkimisest seaduse jõustumiseni vähemalt pool aastat, keerulisemate seaduste puhul isegi mitu aastat. Enamiku eelnõudest valmistavad küll ette ministeeriumid, aga see on alles algus. Kõigepealt tuleb selgitada, milline probleem on vaja lahendada ja kas selleks on üldse uut seadust vaja. Mõnikord selgub, et piisab olemasoleva seaduse paremast rakendamisest.\n"
    "Saatejuht: Kes võivad eelnõu Riigikogule esitada?\n"
    "Mari: Seadust saavad algatada valitsus, Riigikogu liikmed, fraktsioonid ja komisjonid. Põhiseaduse muutmist võib algatada ka president. Kõige rohkem eelnõusid tuleb siiski valitsuselt.\n"
    "Saatejuht: Ja enne kui eelnõu Toompeale jõuab, saavad sellest teada ka teised?\n"
    "Mari: Jah, ja see on minu meelest kogu protsessi üks tähtsamaid osi. Ministeerium saadab eelnõu kooskõlastamiseks teistele ministeeriumidele ja arvamuse avaldamiseks huvirühmadele, näiteks ettevõtjate liitudele, ametiühingutele või omavalitsustele. Eelnõud on avalikult kättesaadavad ka eelnõude infosüsteemis, nii et iga kodanik võib neid lugeda ja oma ettepanekud saata.\n"
    "Saatejuht: Aga kas keegi neid ettepanekuid ka loeb?\n"
    "Mari: Loeb küll. Ministeerium peab koostama tabeli, kus on kirjas, milliste ettepanekutega arvestati ja miks mõned tagasi lükati. Muidugi ei tähenda see, et iga soov täidetakse. Aga põhjendama peab.\n"
    "Saatejuht: Kas see ei tähenda, et suurtel ja jõukatel huvirühmadel on liiga palju mõju?\n"
    "Mari: See oht on olemas. Suurtel ettevõtjate liitudel on oma juristid, kes oskavad eelnõusid põhjalikult kommenteerida, samal ajal kui väikesel külaseltsil sellist võimalust ei ole. Seepärast on oluline, et kaasamine oleks läbipaistev: avalikult peab olema näha, kes milliseid ettepanekuid tegi ja mida nendega tehti. Ajakirjanikud ja kodanikuühendused jälgivad seda üsna tähelepanelikult.\n"
    "Saatejuht: Räägime nüüd Riigikogust. Mis seal eelnõuga juhtub?\n"
    "Mari: Esmalt määratakse eelnõule juhtivkomisjon, näiteks majanduskomisjon või sotsiaalkomisjon. Komisjon on koht, kus tehakse kõige rohkem sisulist tööd. Seejärel toimub esimene lugemine. Seal tutvustatakse eelnõu ja saadikud saavad esitada küsimusi. Pärast esimest lugemist on aega muudatusettepanekute tegemiseks. Tavaliselt on see kümme tööpäeva, aga suuremate eelnõude puhul võidakse tähtaega pikendada.\n"
    "Saatejuht: Ja teine lugemine?\n"
    "Mari: Teiseks lugemiseks on komisjon ettepanekud läbi arutanud ja kutsunud sageli kohale ka eksperte ning huvirühmade esindajaid. Täiskogu istungil võib hääletusele panna ka need muudatusettepanekud, mida komisjon ei toetanud. Kolmandal lugemisel toimub lõpphääletus. Enamiku seaduste vastuvõtmiseks piisab sellest, kui poolthääli on rohkem kui vastuhääli. Mõne väga olulise seaduse, näiteks valimisseaduste, muutmiseks on aga vaja vähemalt viitkümmend üht poolthäält.\n"
    "Saatejuht: Kas eelnõu võib menetluse käigus ka kaduma minna?\n"
    "Mari: Võib küll. Kui mõni fraktsioon või komisjon teeb esimesel lugemisel ettepaneku eelnõu tagasi lükata ja see saab piisavalt toetust, langeb eelnõu menetlusest välja. Samuti langevad välja eelnõud, mida Riigikogu ei jõua enne oma volituste lõppu vastu võtta. Uus koosseis peab need siis uuesti algatama.\n"
    "Saatejuht: Kas pärast hääletust hakkab seadus kohe kehtima?\n"
    "Mari: Ei hakka. Vastuvõetud seaduse peab välja kuulutama Vabariigi President. Kui president leiab, et seadus on vastuolus põhiseadusega, võib ta jätta selle välja kuulutamata ja saata Riigikogule tagasi. Kui Riigikogu võtab seaduse muutmata kujul uuesti vastu, saab president pöörduda Riigikohtu poole. Seda juhtub küll harva, aga see näitab, et süsteemis on mitu kaitsemehhanismi.\n"
    "Saatejuht: Ja millal seadus lõpuks jõustub?\n"
    "Mari: Pärast väljakuulutamist avaldatakse seadus Riigi Teatajas. Üldjuhul jõustub see kümnendal päeval pärast avaldamist, kui seaduses endas ei ole kirjas mõnda teist kuupäeva. Suuremate muudatuste puhul jäetakse inimestele ja ettevõtetele sageli pikem aeg kohanemiseks.\n"
    "Saatejuht: Lõpetuseks: kas tavalisel inimesel on võimalik seaduste tegemist mõjutada ka väljaspool valimisi?\n"
    "Mari: Kindlasti. Lisaks eelnõudele arvamuse avaldamisele saab kirjutada oma valimisringkonna saadikule või komisjonile. Kui ühise pöördumise allkirjastab vähemalt tuhat inimest, kes on kuueteistaastased või vanemad, peab Riigikogu selle läbi arutama. Nii on mitu ideed jõudnud ka seaduseks. Minu soovitus on lihtne: ärge oodake, kuni seadus on juba vastu võetud. Kõige rohkem saab mõjutada siis, kui eelnõu alles valmib.\n"
    "Saatejuht: Suur tänu, Mari Kask!\n"
    "Mari: Aitäh kutsumast!",
   "tasks": [
    M("Kui kaua kulub tavaliselt idee tekkimisest seaduse jõustumiseni?", ["mõni nädal", "vähemalt pool aastat", "alati mitu aastat"], 1,
      "«Tavaliselt kulub idee tekkimisest seaduse jõustumiseni vähemalt pool aastat» — несколько лет только для сложных законов («keerulisemate seaduste puhul»)."),
    M("Mida tuleb Mari Kase sõnul teha kõigepealt?", ["selgitada, milline probleem vajab lahendamist", "koguda allkirju", "kirjutada seaduse tekst"], 0,
      "«Kõigepealt tuleb selgitada, milline probleem on vaja lahendada ja kas selleks on üldse uut seadust vaja»."),
    T("Põhiseaduse muutmist võib algatada ka president.", True,
      "«Põhiseaduse muutmist võib algatada ka president»."),
    M("Kellelt tuleb kõige rohkem eelnõusid?", ["fraktsioonidelt", "valitsuselt", "presidendilt"], 1,
      "«Kõige rohkem eelnõusid tuleb siiski valitsuselt»."),
    M("Mida peab ministeerium tegema saadud ettepanekutega?", ["kõik ettepanekud täitma", "koostama tabeli ja põhjendama, miks mõni ettepanek tagasi lükati", "avaldama need Riigi Teatajas"], 1,
      "«Ministeerium peab koostama tabeli, kus on kirjas, milliste ettepanekutega arvestati ja miks mõned tagasi lükati … ei tähenda, et iga soov täidetakse»."),
    M("Mida on Mari Kase sõnul vaja, et suured huvirühmad ei saaks liiga palju mõju?", ["Väikesed seltsid ei tohi ettepanekuid teha.", "Kaasamine peab olema läbipaistev.", "Ettepanekuid tohivad teha ainult juristid."], 1,
      "«on oluline, et kaasamine oleks läbipaistev: avalikult peab olema näha, kes milliseid ettepanekuid tegi»."),
    M("Kus tehakse Mari Kase sõnul kõige rohkem sisulist tööd?", ["täiskogu istungil", "juhtivkomisjonis", "presidendi kantseleis"], 1,
      "«Komisjon on koht, kus tehakse kõige rohkem sisulist tööd» — речь о ведущей комиссии (juhtivkomisjon)."),
    M("Mis toimub kolmandal lugemisel?", ["Eelnõu tutvustatakse esimest korda.", "Toimub lõpphääletus.", "Tehakse muudatusettepanekuid."], 1,
      "«Kolmandal lugemisel toimub lõpphääletus». Представление законопроекта — на первом чтении, поправки — после первого."),
    T("Iga seaduse vastuvõtmiseks on vaja vähemalt 51 poolthäält.", False,
      "«Enamiku seaduste vastuvõtmiseks piisab sellest, kui poolthääli on rohkem kui vastuhääli». 51 голос нужен только для некоторых важных законов (например, о выборах)."),
    T("Kui Riigikogu volitused lõpevad, jätkab uus koosseis kõigi pooleli jäänud eelnõude menetlemist automaatselt.", False,
      "«langevad välja eelnõud, mida Riigikogu ei jõua enne oma volituste lõppu vastu võtta. Uus koosseis peab need siis uuesti algatama» — автоматически не продолжаются."),
    M("Mida saab president teha, kui Riigikogu võtab seaduse muutmata kujul uuesti vastu?", ["pöörduda Riigikohtu poole", "korraldada rahvahääletuse", "seaduse ise ümber kirjutada"], 0,
      "«Kui Riigikogu võtab seaduse muutmata kujul uuesti vastu, saab president pöörduda Riigikohtu poole»."),
    M("Millal seadus üldjuhul jõustub?", ["hääletuse päeval", "kümnendal päeval pärast Riigi Teatajas avaldamist", "järgmise aasta alguses"], 1,
      "«Üldjuhul jõustub see kümnendal päeval pärast avaldamist» — если в самом законе не указана другая дата."),
    M("Mida soovitab Mari Kask kuulajatele?", ["oodata järgmisi valimisi", "mõjutada eelnõu siis, kui see alles valmib", "kirjutada presidendile"], 1,
      "«ärge oodake, kuni seadus on juba vastu võetud. Kõige rohkem saab mõjutada siis, kui eelnõu alles valmib»."),
   ]},
  grammar("Saav ja olev kääne: -ks ja -na",
   "Saav (транслатив, -ks) — кем/чем СТАНОВЯТСЯ, во что превращается: Ta valiti esimeheks. Eelnõu muutus seaduseks. Также срок «к какому времени»: järgmiseks kuuks. "
   "Olev (эссив, -na) — в качестве кого/чего, кем являются (временно): Ta töötab nõunikuna. Lapsena elasin Tartus. "
   "Оба окончания присоединяются к основе родительного падежа: esimees → esimehe → esimeheks / esimehena.", [
   G("Mari Kask valiti komisjoni ___.", ["esimeheks"], "valima KELLEKS → транслатив. esimees → родит. esimehe → esimeheks.", "esimees"),
   G("Enne poliitikasse tulekut töötas ta ___.", ["õpetajana"], "töötama KELLENA → эссив -na: õpetajana.", "õpetaja"),
   G("Eelnõu muutus ___ alles kahe aasta pärast.", ["seaduseks"], "muutuma MILLEKS → транслатив: seadus → seaduse → seaduseks.", "seadus"),
   M("Ta on Riigikogus töötanud ___ juba kaheksa aastat.", ["saadikuna", "saadikuks", "saadikut"], 0,
     "В качестве кого работает → эссив -na: saadikuna."),
   M("Eelnõu peab olema valmis ___.", ["järgmiseks kuuks", "järgmisena kuuna", "järgmise kuuga"], 0,
     "Срок «к какому времени» → транслатив: järgmiseks kuuks (к следующему месяцу)."),
  ]),
  review("Итог урока. Путь закона: идея → министерство → согласование и мнения групп интересов → Riigikogu (ведущая комиссия, три чтения) → президент провозглашает → Riigi Teataja → вступление в силу. "
         "В длинном тексте ответы идут по порядку: если пропустили один ответ, не задерживайтесь — переходите к следующему вопросу. "
         "Ловушки этого текста: «enamik» (большинство) против «iga» (каждый), «tavaliselt» против «alati». Откройте расшифровку и найдите эти места."),
 ]})

# ---------------------------------------------------------------- d017 meedia
L.append({
 "id": "d017", "day": 17, "version": 1, "skill": "kirjutamine",
 "title": "Kas sotsiaalmeediast saab usaldusväärseid uudiseid?", "title_ru": "Можно ли доверять новостям из соцсетей", "topic": "meedia",
 "goal_ru": "Письмо-рассуждение (arvamuskirjutis) о СМИ, около 180 слов, как второе задание письменной части экзамена. Связки «с одной стороны — с другой стороны», придаточные с mis/kes.",
 "blocks": [
  vocab([
   ("väärinfo", "ложная информация", "Kriisi ajal levib sotsiaalmeedias palju väärinfot."),
   ("usaldusväärne", "надёжный, заслуживающий доверия", "Usaldusväärne uudis viitab alati oma allikatele."),
   ("allikakriitika", "критическая оценка источников", "Allikakriitikat õpetatakse juba põhikoolis."),
   ("kallutatud", "предвзятый", "Artikkel oli kallutatud, sest seal esitati ainult ühe poole arvamus."),
   ("faktikontroll", "проверка фактов", "Toimetus tegi enne avaldamist põhjaliku faktikontrolli."),
   ("klikimagnet", "кликбейт", "Pealkiri oli tüüpiline klikimagnet: põnev, aga eksitav."),
   ("levitama", "распространять", "Valeuudiseid levitatakse sageli teadlikult."),
   ("meediapädevus", "медиаграмотность", "Meediapädevus aitab eristada reklaami ajakirjandusest."),
   ("väljaanne", "издание", "Uudist kinnitasid ka teised väljaanded."),
  ]),
  short(
   "Naine: Kas sa nägid seda postitust, et alates märtsist kaotatakse linnas tasuta ühistransport?\n"
   "Mees: Nägin küll, seda jagati eile sadu kordi. Aga ma kontrollisin linnavalitsuse kodulehte ja seal pole sellest sõnagi.\n"
   "Naine: Tõesti? Mina jagasin seda juba oma perele.\n"
   "Mees: Siis tasuks neile kirjutada, et see on väärinfo. Täna hommikul ilmus uudisteportaalis ka linnapea kommentaar: tasuta sõit jääb alles vähemalt aasta lõpuni.\n"
   "Naine: Hea teada. Edaspidi vaatan enne jagamist allika üle.", [
   M("Mida väideti postituses?", ["Piletid lähevad kallimaks.", "Tasuta ühistransport kaotatakse märtsist.", "Mõned bussiliinid suletakse."], 1,
     "«alates märtsist kaotatakse linnas tasuta ühistransport» — kaotama = отменять."),
   M("Kuidas mees infot kontrollis?", ["Ta vaatas linnavalitsuse kodulehte.", "Ta helistas linnapeale.", "Ta küsis kolleegidelt."], 0,
     "«ma kontrollisin linnavalitsuse kodulehte ja seal pole sellest sõnagi»."),
   M("Mida naine edaspidi teeb?", ["Ta ei kasuta enam sotsiaalmeediat.", "Ta kontrollib enne jagamist allikat.", "Ta kirjutab linnapeale."], 1,
     "«Edaspidi vaatan enne jagamist allika üle» — üle vaatama = проверить."),
  ]),
  {"type": "phrases", "minutes": 5, "title": "Arutluse seostajad",
   "instruction_ru": "Связки для рассуждения: впишите подходящую — ответ проверится автоматически. Потом используйте не меньше трёх из них в своём тексте.",
   "phrases": ["Ühelt poolt …, teiselt poolt … (с одной стороны …, с другой …)", "seevastu (напротив, зато)", "kuigi (хотя)", "siiski / sellegipoolest (всё же / тем не менее)", "pole kahtlust, et … (нет сомнения, что …)", "kokkuvõtteks (в заключение)"],
   "tasks": [
    G("___ poolt on sotsiaalmeedia kiire, teiselt poolt levib seal palju väärinfot.", ["Ühelt", "ühelt"],
      "Пара «Ühelt poolt …, teiselt poolt …» — с одной стороны …, с другой стороны …"),
    G("Ajalehed kontrollivad fakte. Sotsiaalmeedias ___ võib igaüks avaldada mida tahes.", ["seevastu"],
      "seevastu — «напротив, зато»: противопоставляет газеты и соцсети."),
    G("___ uudisteportaalid on tasulised, loen neid iga päev.", ["Kuigi", "kuigi"],
      "kuigi — «хотя»: уступка (платные, но всё равно читаю)."),
    G("Allikas tundus usaldusväärne. ___ tasub infot alati kontrollida.", ["Siiski", "Sellegipoolest", "siiski", "sellegipoolest"],
      "Siiski / Sellegipoolest — «всё же, тем не менее». После связки на первом месте глагол идёт вторым: Siiski tasub …"),
    M("Milline väljend sobib arvamuskirjutise viimasesse lõiku?", ["Kokkuvõtteks võib öelda, et …", "Esiteks …", "Näiteks …"], 0,
      "Kokkuvõtteks — «в заключение»: начинает последний абзац. Esiteks и Näiteks — для основной части."),
   ]},
  {"type": "writing", "minutes": 17, "title": "Kirjutamine: arvamuskirjutis",
   "prompt_et": "Üha rohkem inimesi loeb uudiseid ainult sotsiaalmeediast. Kirjutage arvamuskirjutis teemal «Kas sotsiaalmeediast saab usaldusväärseid uudiseid?». Kirjutage:\n• miks inimesed eelistavad uudiseid lugeda sotsiaalmeediast;\n• millised ohud sellega kaasnevad;\n• kuidas eristada usaldusväärset infot väärinfost.",
   "prompt_ru": "На экзамене это второй текст письменной части (около 180 слов). Структура: вступление → 2–3 абзаца с аргументами и примерами → вывод. Оставьте 3 минуты на проверку окончаний и порядка слов.",
   "words": {"min": 160, "max": 200},
   "checklist": [
    "Есть заголовок и вступление, где понятна тема",
    "Раскрыты все три пункта задания, каждый — в отдельном абзаце",
    "Собственное мнение выражено ясно (minu arvates, olen veendunud, et …)",
    "Минимум три связки: ühelt poolt / teiselt poolt, seevastu, kuigi, siiski",
    "Хотя бы один конкретный пример",
    "Последний абзац — вывод (Kokkuvõtteks …)",
    "160–200 слов"
   ],
   "phrases": ["Pole kahtlust, et …", "Ühelt poolt …, teiselt poolt …", "Minu arvates …", "Lisaks sellele …", "Seevastu …", "Esiteks …, teiseks …", "Kokkuvõtteks võib öelda, et …"],
   "model": "Kas sotsiaalmeediast saab usaldusväärseid uudiseid?\n\n"
    "Tänapäeval loeb suur osa inimestest uudiseid eelkõige sotsiaalmeediast. Pole kahtlust, et see on mugav: info jõuab meieni kiiresti ja tasuta ning sõbrad jagavad just neid teemasid, mis meile huvi pakuvad. Paljud noored ei ava enam üldse uudisteportaale, vaid saavad kogu info oma telefonist.\n\n"
    "Teiselt poolt kaasneb sellega mitu ohtu. Sotsiaalmeedias võib igaüks avaldada mida tahes ja keegi ei kontrolli, kas see vastab tõele. Lisaks näitavad algoritmid meile peamiselt seda, millega oleme juba nõus, mistõttu jääb maailmapilt ühekülgseks. Kõige ohtlikum on aga teadlikult levitatav väärinfo, mis võib kriisi ajal tekitada paanikat.\n\n"
    "Minu arvates ei pea sotsiaalmeediat siiski täielikult vältima. Oluline on õppida eristama usaldusväärset infot väärinfost. Esiteks tasub vaadata, kes on postituse autor ja kas sama uudist kajastavad ka teised väljaanded. Teiseks peaks olema ettevaatlik liiga emotsionaalsete pealkirjadega, sest need on sageli klikimagnetid. Kahtluse korral tasub uudist otsida mõnest tunnustatud väljaandest.\n\n"
    "Kokkuvõtteks võib öelda, et sotsiaalmeedia võib olla hea lisaallikas, kuid see ei asenda professionaalset ajakirjandust. Enne jagamist tasub alati mõelda, kas oleme info üle kontrollinud. Iga lugeja vastutab ju selle eest, mida ta edasi saadab."},
  grammar("Relatiivlaused: mis, kes ja nende vormid",
   "В придаточном предложении mis/kes ставится в тот падеж, которого требует глагол ПРИДАТОЧНОГО: "
   "artikkel, MILLEST kõik räägivad (rääkima millest); ajakirjanik, KELLELE andsin intervjuu (andma kellele); allikad, MIDA võib usaldada (usaldama mida — партитив); sõnum, MILLE saatsin (полный объект → родительный). "
   "Принадлежность: portaal, MILLE uudiseid loen — «чьи новости».", [
   G("See on artikkel, ___ kõik räägivad.", ["millest"], "rääkima + MILLEST (элатив) → millest."),
   G("Ajakirjanik, ___ ma intervjuu andsin, helistas uuesti.", ["kellele"], "andma + KELLELE (аллатив) → kellele."),
   G("Portaal, ___ uudiseid ma iga päev loen, muutus tasuliseks.", ["mille"], "«чьи новости» → родительный: mille uudiseid."),
   M("Need on allikad, ___ võib usaldada.", ["mida", "mis", "millele"], 0,
     "usaldama требует партитива (usaldan allikat) → mida."),
   M("Sõnum, ___ ma eile saatsin, ei jõudnud kohale.", ["mille", "mida", "mis"], 0,
     "Ma saatsin sõnumi — законченное действие, полный объект → родительный: mille."),
  ]),
  review("Итог урока. Сравните свой текст с образцом по чек-листу. Частые ошибки в рассуждении: нет собственного мнения, все пункты в одном абзаце, нет вывода. "
         "Проверьте порядок слов после связок в начале предложения (Siiski TASUB …, Seevastu VÕIB …) и падеж mis/kes в придаточных. "
         "Если чек-лист выполнен меньше чем на 80%, перепишите один абзац ещё раз завтра утром."),
 ]})

# ---------------------------------------------------------------- d018 ühiskond
L.append({
 "id": "d018", "day": 18, "version": 1, "skill": "kuulamine",
 "title": "Naabrid aitavad naabreid", "title_ru": "Соседи помогают соседям", "topic": "ühiskond",
 "goal_ru": "Аудирование: радиорепортаж о добровольцах и два коротких диалога (партиципаторный бюджет, языковое кафе). Грамматика — «без»: -ta и -mata.",
 "blocks": [
  vocab([
   ("vabatahtlik", "доброволец; добровольный", "Vabatahtlikud aitasid eakatel lund rookida."),
   ("kogukond", "сообщество, община", "Küla kogukond korraldab igal suvel ühise peo."),
   ("abivajaja", "нуждающийся в помощи", "Toidupank jagab toiduaineid abivajajatele."),
   ("eakas", "пожилой человек", "Paljud eakad elavad üksi."),
   ("talgud", "толока, совместная работа на общее благо", "Laupäeval toimuvad pargis talgud."),
   ("kodanikualgatus", "гражданская инициатива", "Pargi korrastamine sai alguse kodanikualgatusest."),
   ("kaasav eelarve", "партиципаторный бюджет (жители решают, на что потратить часть денег)", "Kaasava eelarve kaudu otsustavad elanikud, millist projekti linn rahastab."),
   ("üksildus", "одиночество", "Üksildus on eakate seas sagedane probleem."),
   ("sidus", "сплочённый", "Sidusas ühiskonnas tunnevad inimesed, et neid kuulatakse."),
  ]),
  {"type": "listening", "minutes": 12, "title": "Raadiolugu: naabrusabi", "plays": 2,
   "instruction_et": "Kuulake raadiolugu kaks korda ja vastake küsimustele.",
   "instruction_ru": "Радиорепортаж (около 3 минут) с тремя голосами: журналист, основатель группы и доброволец. Следите, КТО говорит: вопросы иногда спрашивают о мнении конкретного человека.",
   "transcript":
    "Ajakirjanik: Tartu Annelinnas on juba kolm aastat tegutsenud naabrusabi rühm, kuhu kuulub praegu üle saja vabatahtliku. Rühma üks asutajaid on Andres Saar.\n"
    "Andres: Kõik algas tegelikult ühest teatest trepikojas. Meie majas elas eakas proua, kes ei saanud pärast operatsiooni ise poes käia. Panin seinale kuulutuse, et otsin inimesi, kes oleksid valmis teda aitama. Juba järgmisel päeval helistas mulle viis naabrit.\n"
    "Ajakirjanik: Millega te praegu tegelete?\n"
    "Andres: Toome eakatele poest toitu ja apteegist ravimeid, aitame lumetöödel ja korraldame kord kuus kogukonnaõhtu. Viimasel ajal on palju küsitud ka abi digiasjadega: kuidas kasutada internetipanka või panna end arsti vastuvõtule kirja.\n"
    "Ajakirjanik: Rühma liikmete seas on igas vanuses inimesi. Olga Ivanova liitus vabatahtlikega eelmisel sügisel.\n"
    "Olga: Kolisin Tartusse tööle ega tundnud siin peaaegu kedagi. Vabatahtlikuna sain kiiresti uusi tuttavaid ja ka mu eesti keel on paranenud, sest räägime omavahel ainult eesti keeles. Tihti tundub mulle, et saan ise rohkem, kui annan.\n"
    "Ajakirjanik: Kas vabatahtlikke on alati piisavalt?\n"
    "Andres: Kahjuks mitte. Talvel on abivajajaid rohkem, aga paljud vabatahtlikud on siis ise haiged või väsinud. Seepärast otsime praegu eriti neid, kes saaksid aidata nädala sees päeval. Ka linn on meid toetanud: saame tasuta kasutada linnaosakeskuse ruume.\n"
    "Ajakirjanik: Mida soovitate neile, kes tahaksid midagi sarnast alustada?\n"
    "Andres: Alustage väikselt. Ei pea kohe looma ühingut ega kirjutama projekte. Piisab, kui panete oma majas üles ühe kuulutuse ja vaatate, kes vastab.",
   "tasks": [
    M("Kui kaua on naabrusabi rühm tegutsenud?", ["üks aasta", "kolm aastat", "viis aastat"], 1,
      "«on juba kolm aastat tegutsenud naabrusabi rühm»."),
    M("Kuidas rühm alguse sai?", ["Linn kutsus elanikke vabatahtlikuks.", "Andres pani trepikotta kuulutuse.", "Eakas proua helistas Andresele."], 1,
      "«Kõik algas tegelikult ühest teatest trepikojas … Panin seinale kuulutuse»."),
    T("Andres sai juba järgmisel päeval viis vastust.", True,
      "«Juba järgmisel päeval helistas mulle viis naabrit»."),
    M("Millist abi on viimasel ajal eriti palju küsitud?", ["abi lumetöödel", "abi digiasjadega", "abi kolimisel"], 1,
      "«Viimasel ajal on palju küsitud ka abi digiasjadega: … internetipanka …»."),
    M("Mida on Olga vabatahtlikuna tegutsedes saanud?", ["uusi tuttavaid ja parema eesti keele", "töökoha linnavalitsuses", "tasu oma töö eest"], 0,
      "«sain kiiresti uusi tuttavaid ja ka mu eesti keel on paranenud»."),
    M("Keda rühm praegu eriti otsib?", ["autojuhte", "neid, kes saavad aidata tööpäevadel päeval", "noori"], 1,
      "«otsime praegu eriti neid, kes saaksid aidata nädala sees päeval» — nädala sees = в будни."),
    T("Linn maksab vabatahtlikele töötasu.", False,
      "О деньгах речи нет: «saame tasuta kasutada linnaosakeskuse ruume» — город даёт бесплатно помещения."),
    M("Mida soovitab Andres neile, kes tahavad midagi sarnast alustada?", ["luua kohe ühing", "alustada väikselt", "kirjutada kõigepealt projekt"], 1,
      "«Alustage väikselt. Ei pea kohe looma ühingut ega kirjutama projekte»."),
   ]},
  short(
   "Naine: Kas sa oled kaasava eelarve hääletusel juba osalenud?\n"
   "Mees: Ei ole. Mis seal sel aastal valida on?\n"
   "Naine: Viis ideed. Mina toetan pargi uut mänguväljakut, aga ka matkarada jõe ääres on tore mõte.\n"
   "Mees: Kui kaua saab hääletada?\n"
   "Naine: Pühapäevani. Hääletada saavad kõik vähemalt kuueteistaastased, kelle elukoht on registreeritud meie linnas.\n"
   "Mees: Siis teen seda täna õhtul. Mulle meeldib, et elanikud saavad ise otsustada, kuhu osa linna rahast läheb.", [
   M("Mitu ideed on sel aastal valida?", ["kolm", "viis", "seitse"], 1, "«Viis ideed»."),
   M("Kes saavad hääletada?", ["ainult täisealised", "vähemalt 16-aastased linna elanikud", "kõik, kes linnas töötavad"], 1,
     "«kõik vähemalt kuueteistaastased, kelle elukoht on registreeritud meie linnas»."),
   M("Mis mehele kaasava eelarve juures meeldib?", ["Elanikud otsustavad ise osa linna raha kasutamise üle.", "Hääletada saab terve aasta.", "Kõik ideed saavad raha."], 0,
     "«elanikud saavad ise otsustada, kuhu osa linna rahast läheb»."),
  ], title="Lühidialoog 1"),
  short(
   "Mari: Andres, kas sa tuled neljapäeval keelekohvikusse appi?\n"
   "Andres: Võiksin küll, aga mida ma seal tegema pean?\n"
   "Mari: Mitte midagi keerulist. Istud ühe laua taga ja vestled eesti keeles nendega, kes keelt õpivad. Igal korral on teema ette antud, seekord räägime tööotsimisest.\n"
   "Andres: Mul pole ju õpetaja haridust.\n"
   "Mari: Seda polegi vaja. Oluline on, et räägid rahulikult ega paranda iga viga. Algus on kell kuus, aga vabatahtlikud saavad kokku pool tundi varem.", [
   M("Mis on seekordne teema?", ["tööotsimine", "eesti grammatika", "vaba aeg"], 0, "«seekord räägime tööotsimisest»."),
   M("Mida peab Andres Mari sõnul tegema?", ["õpetama grammatikat", "rääkima rahulikult ja mitte iga viga parandama", "valmistama ette teema"], 1,
     "«Oluline on, et räägid rahulikult ega paranda iga viga»."),
   M("Mis kell peavad vabatahtlikud kohal olema?", ["17.30", "18.00", "18.30"], 0,
     "«Algus on kell kuus, aga vabatahtlikud saavad kokku pool tundi varem» → 18.00 − 30 минут = 17.30."),
  ], title="Lühidialoog 2"),
  grammar("Ilma: -ta ja -mata",
   "«Без чего» — абессив -ta (к основе родительного): tasu → tasuta, abi → abita, kaart → kaardita. Часто вместе с ilma: ilma rahata. "
   "«Не сделав / без того чтобы» — форма -mata от ma-инфинитива: lugema → lugemata, sööma → söömata. "
   "jääma + -mata = «не состояться, остаться несделанным»: Koosolek jäi toimumata. Ta jäi küsimusele vastamata.", [
   G("Vabatahtlikud töötavad ___.", ["tasuta"], "Без оплаты → абессив: tasu → tasuta.", "tasu"),
   G("Ära kirjuta lepingule alla seda ___!", ["lugemata"], "Не прочитав → -mata: lugema → lugemata.", "lugema"),
   G("Koosolek jäi kahjuks ___.", ["toimumata"], "jääma + -mata: toimuma → toimumata (не состоялось).", "toimuma"),
   M("Ta läks tööle hommikust ___.", ["söömata", "sööta", "süües"], 0,
     "söömata = не позавтракав. «süües» — des-форма: во время еды."),
   M("Milline lause on õige?", ["Ta jäi küsimusele vastamata.", "Ta jäi küsimusele vastamatu.", "Ta jäi küsimusele vastata."], 0,
     "jääma + -mata: vastama → vastamata."),
  ]),
  review("Итог урока. В репортаже с несколькими голосами важно, КТО что говорит: мнение Ольги и предложения Андреса — разные вопросы. "
         "Ловушки: «nädala sees» = в будни; «tasuta ruumid» — бесплатные помещения, а не зарплата. "
         "Если в диалогах были ошибки со временем, повторите: pool tundi varem/hiljem, veerand, kolmveerand."),
 ]})

# ---------------------------------------------------------------- d019 turvalisus ja riigikaitse
L.append({
 "id": "d019", "day": 19, "version": 1, "skill": "lugemine",
 "title": "Kas teie kodu on kriisiks valmis?", "title_ru": "Готов ли ваш дом к кризису", "topic": "turvalisus ja riigikaitse",
 "goal_ru": "Чтение в формате экзамена: соотнести утверждения с абзацами A–E и «верно/неверно». Тема — готовность к кризисам. Грамматика — партитив множественного числа.",
 "blocks": [
  vocab([
   ("valmisolek", "готовность", "Elanike valmisolek kriisideks on viimastel aastatel paranenud."),
   ("elektrikatkestus", "отключение электричества", "Torm põhjustas mitmes maakonnas elektrikatkestusi."),
   ("varu", "запас", "Hoia kodus vähemalt nädala toidu- ja veevaru."),
   ("säilivusaeg", "срок годности", "Konservide säilivusaeg on mitu aastat."),
   ("küberrünnak", "кибератака", "Küberrünnaku tõttu ei töötanud panga koduleht mitu tundi."),
   ("evakueerima", "эвакуировать", "Tulekahju tõttu evakueeriti kogu maja elanikud."),
   ("riigikaitse", "оборона государства", "Riigikaitse ei ole ainult sõjaväe ülesanne."),
   ("ajateenistus", "срочная служба", "Ajateenistus kestab Eestis kaheksa või üksteist kuud."),
   ("hädaolukord", "чрезвычайная ситуация", "Hädaolukorras helista numbril 112."),
  ]),
  short(
   "Mees: Kas teil oli eile õhtul ka elekter ära?\n"
   "Naine: Oli küll, umbes neli tundi. Õnneks olid meil küünlad ja taskulamp olemas.\n"
   "Mees: Meil polnud midagi. Istusime telefoni valgel, kuni aku tühjaks sai. Sügavkülmik hakkas ka juba sulama.\n"
   "Naine: Mina ostsin pärast eelmist tormi patareidega raadio. Sealt kuulsime, et rike parandatakse südaööks.\n"
   "Mees: Hea mõte. Lähen täna poodi ja ostan endale samasuguse.", [
   M("Kui kaua elektrit ei olnud?", ["umbes kaks tundi", "umbes neli tundi", "terve öö"], 1, "«Oli küll, umbes neli tundi»."),
   M("Kust sai naine infot rikke kohta?", ["raadiost", "telefonist", "naabrilt"], 0,
     "«ostsin … patareidega raadio. Sealt kuulsime, et rike parandatakse südaööks»."),
   M("Mida mees kavatseb teha?", ["osta küünlaid", "osta patareidega raadio", "osta uue külmkapi"], 1,
     "«ostan endale samasuguse» — такое же, как у соседки: радио на батарейках."),
  ]),
  {"type": "reading", "minutes": 18, "title": "Lugemine",
   "instruction_et": "Lugege teksti. Millises lõigus (A–E) on juttu järgmisest? Seejärel otsustage, kas väited on õiged või valed.",
   "instruction_ru": "Как на экзамене: сначала прочитайте утверждения, затем текст. Для каждого утверждения найдите абзац A–E. Один абзац — одно утверждение. Потом — задания «верно/неверно».",
   "text": "Kas teie kodu on kriisiks valmis?\n\n"
    "A. Pikaajaline elektrikatkestus, torm või küberrünnak võib igapäevaelu ootamatult halvata. Sel juhul ei pruugi pood, pangaautomaat ega mobiilside mõnda aega töötada. Kriisiekspertide sõnul peaks iga pere suutma ise hakkama saada vähemalt nädal. «Abi tuleb kindlasti, aga see ei jõua kõigini esimese tunniga,» selgitab ohutusnõustaja Karin Luik.\n\n"
    "B. Kõige olulisem on joogivesi. Inimene vajab päevas vähemalt kaks liitrit vett joomiseks ning lisaks vett toidu valmistamiseks ja hügieeniks. Toiduvaru võiks koosneda toodetest, mis säilivad kaua ja mida saab süüa ka soojendamata: konservid, pähklid, kuivikud, müslibatoonid. Unustada ei tohi ka ravimeid, mida pereliikmed regulaarselt vajavad.\n\n"
    "C. Elektrikatkestuse ajal on info saamine raskem, kui arvata võiks. Telefoni aku saab tühjaks juba päevaga ja internet ei pruugi töötada. Seetõttu soovitavad eksperdid hoida kodus patareidega raadiot, laetud akupanka ja taskulampi. Samuti tasub perega kokku leppida, kus kohtutakse, kui side puudub.\n\n"
    "D. Paljud arvavad, et kriisiks valmistumine on kallis. Tegelikult ei pea kõike korraga ostma. Luik soovitab panna igal poeskäigul ostukorvi üks-kaks pikalt säilivat toodet. Varu tuleb aga regulaarselt üle vaadata: tooted, mille säilivusaeg hakkab lõppema, tuleb ära kasutada ja uutega asendada. Hea meeldetuletus on näiteks kellakeeramine kevadel ja sügisel.\n\n"
    "E. Valmisolek ei tähenda ainult asju. Sama tähtis on teada, kuidas naabreid aidata. Kriisi ajal on kõige raskem eakatel, puudega inimestel ja väikeste lastega peredel. «Kui tead, kes sinu trepikojas võib abi vajada, oled juba palju ära teinud,» ütleb Luik. Paljudes omavalitsustes on kavandatud ka kogunemiskohad, kus saab kriisi ajal sooja, laadida telefoni ja saada infot.",
   "tasks": [
    M("Millises lõigus selgitatakse, kuidas varu järk-järgult ja odavalt koguda?", ABC, 3,
      "D: «ei pea kõike korraga ostma … panna igal poeskäigul ostukorvi üks-kaks pikalt säilivat toodet» — постепенно, без больших трат."),
    M("Millises lõigus räägitakse sellest, kuidas saada infot ja perega ühendust hoida?", ABC, 2,
      "C: «info saamine raskem … patareidega raadiot … kokku leppida, kus kohtutakse, kui side puudub»."),
    M("Millises lõigus on juttu inimestest, kes vajavad kriisi ajal kõige rohkem abi?", ABC, 4,
      "E: «Kriisi ajal on kõige raskem eakatel, puudega inimestel ja väikeste lastega peredel»."),
    M("Millises lõigus öeldakse, kui kaua peaks pere iseseisvalt hakkama saama?", ABC, 0,
      "A: «peaks iga pere suutma ise hakkama saada vähemalt nädal»."),
    M("Millises lõigus kirjeldatakse, millist toitu ja jooki varuda?", ABC, 1,
      "B: «joogivesi … konservid, pähklid, kuivikud, müslibatoonid»."),
    T("Varutud toitu peaks saama süüa ka ilma soojendamata.", True,
      "B: «mida saab süüa ka soojendamata» — soojendamata = ilma soojendamata."),
    T("Eksperdi sõnul tuleks kogu varu osta korraga.", False,
      "D: «Tegelikult ei pea kõike korraga ostma»."),
    T("Telefoni aku peab elektrikatkestuse ajal tavaliselt mitu päeva vastu.", False,
      "C: «Telefoni aku saab tühjaks juba päevaga» — разряжается уже за день."),
   ]},
  grammar("Mitmuse osastav",
   "Партитив множественного числа нужен после palju, vähe, hulk, rohkem (с исчисляемыми: palju inimesi) и для частичного объекта во множественном числе (ostsin konserve). "
   "Основные окончания: -id (aasta → aastaid, toode → tooteid, küünal → küünlaid), -sid (pere → peresid), -si (inimene → inimesi), гласная (riik → riike, konserv → konserve). "
   "Внимание: после числительных — партитив ЕДИНСТВЕННОГО числа: kaks maakonda, viis inimest.", [
   G("Poes oli palju ___.", ["inimesi"], "palju + мн. партитив: inimene → inimesi.", "inimene"),
   G("Ostsin varuks ___ ja kuivikuid.", ["konserve"], "Частичный объект во мн. ч.: konserv → konserve.", "konserv"),
   G("Selles kapis hoiame ___ ja tikke.", ["küünlaid"], "küünal → основа küünla- → küünlaid.", "küünal"),
   M("Kaupluses oli palju pikalt säilivaid ___.", ["tooteid", "tooted", "toodet"], 0,
     "palju → мн. партитив: toode → tooteid (и прилагательное тоже: säilivaid)."),
   M("Elektrita jäi kaks ___.", ["maakonda", "maakondi", "maakonnad"], 0,
     "После числительного — партитив ЕДИНСТВЕННОГО числа: kaks maakonda."),
  ], minutes=6),
  review("Итог урока. В задании на соотнесение ищите не одинаковые слова, а СМЫСЛ абзаца: «järk-järgult ja odavalt» ≈ «ei pea kõike korraga ostma». "
         "Сначала решайте самые очевидные пары, последние оставшиеся абзацы проверьте отдельно. "
         "Грамматика: после числительных — единственное число (kaks maakonda), после palju — множественное (palju inimesi)."),
 ]})

# ---------------------------------------------------------------- d020 perekond ja demograafia
L.append({
 "id": "d020", "day": 20, "version": 1, "skill": "kirjutamine",
 "title": "Kiri vallavalitsusele: lasteaiakoht", "title_ru": "Письмо в волостную управу: место в детском саду", "topic": "perekond ja demograafia",
 "goal_ru": "Официальное письмо (около 140 слов), как первое задание письменной части: семья ищет место в детском саду. Грамматика — oma, enda, ise.",
 "blocks": [
  vocab([
   ("sündimus", "рождаемость", "Sündimus on Eestis viimastel aastatel langenud."),
   ("rahvastiku vananemine", "старение населения", "Rahvastiku vananemine suurendab koormust tervishoiule."),
   ("vanemahüvitis", "родительское пособие", "Vanemahüvitise suurus sõltub varasemast sissetulekust."),
   ("lasteaiakoht", "место в детском саду", "Mõnes vallas tuleb lasteaiakohta oodata üle aasta."),
   ("elukaaslane", "спутник жизни, партнёр (без брака)", "Ta elab koos elukaaslase ja kahe lapsega."),
   ("ühildama", "совмещать", "Paindlik tööaeg aitab ühildada töö- ja pereelu."),
   ("väljaränne", "эмиграция", "Noorte väljaränne on maapiirkondade jaoks suur mure."),
   ("suurpere", "многодетная семья", "Suurpered saavad riigilt lisatoetust."),
   ("lapsehoid", "присмотр за детьми (услуга)", "Lapsehoid on lasteaiast paindlikum lahendus."),
  ]),
  short(
   "Naine: Kuidas teil beebiga läheb? Kas sa oled juba tööle tagasi läinud?\n"
   "Mees: Ei ole. Olen juba kaks kuud lapsega kodus ja selle ajaga on mu naine saanud oma magistritöö lõpetada.\n"
   "Naine: Tubli! Mu vend ütles, et ta ei julgenud kaua kodus olla, sest kartis, et ülemus pole sellega rahul.\n"
   "Mees: Mul vedas: meie firmas on see täiesti tavaline. Juhataja ise oli eelmisel aastal kolm kuud lapsega kodus.\n"
   "Naine: Tore kuulda, et suhtumine muutub.", [
   M("Mida on mehe naine selle ajaga teinud?", ["käinud tööl", "lõpetanud oma magistritöö", "reisinud"], 1,
     "«selle ajaga on mu naine saanud oma magistritöö lõpetada»."),
   M("Miks naise vend kaua kodus ei olnud?", ["Tal oli vähe raha.", "Ta kartis, et ülemus ei ole rahul.", "Tema naine ei tahtnud."], 1,
     "«ei julgenud kaua kodus olla, sest kartis, et ülemus pole sellega rahul»."),
   M("Mis on mehe firmas tavaline?", ["et isad jäävad lapsega koju", "et kõik töötavad kodust", "et juhataja töötab öösiti"], 0,
     "«meie firmas on see täiesti tavaline. Juhataja ise oli … kolm kuud lapsega kodus»."),
  ]),
  grammar("Oma, enda ja ise",
   "oma — «свой»: владелец = подлежащее. Mari viis oma lapse lasteaeda (своего). Mari viis tema lapse lasteaeda — ЧУЖОГО ребёнка (другой женщины). "
   "enda — родительный падеж от ise; как «свой» часто взаимозаменяемо с oma: oma/enda lapsepõlvest. "
   "Формы ise: endale (себе), endast (о себе, из себя), endaga (с собой), enda vastu (по отношению к себе).", [
   M("Mari viis ___ lapse lasteaeda. (Mari enda lapse)", ["oma", "tema", "ise"], 0,
     "Ребёнок принадлежит подлежащему (Mari) → oma. «tema lapse» означало бы ребёнка другого человека."),
   G("Ta räägib tihti ___ lapsepõlvest.", ["oma", "enda"], "Свой → oma или enda: оба варианта правильные.", "ise"),
   G("Isa mõtleb rohkem lastele kui ___.", ["endale"], "mõtlema + KELLELE → аллатив от ise: endale.", "ise"),
   M("Andres ja Olga kolisid ___ vanemate juurde. (oma vanemate)", ["oma", "nende", "ise"], 0,
     "Владелец = подлежащее (Andres ja Olga) → oma. «nende» — родители других людей."),
   M("Ole ___ vastu aus.", ["enda", "endale", "endast"], 0,
     "Послелог vastu требует родительного: enda vastu (по отношению к себе)."),
  ], minutes=6),
  {"type": "phrases", "minutes": 5, "title": "Ametliku kirja väljendid",
   "instruction_ru": "Формулы официального письма: выберите или впишите — ответ проверится автоматически. Потом используйте их в письме.",
   "phrases": ["Lugupeetud … ! (Уважаемый/-ая …!)", "Pöördun teie poole seoses … (Обращаюсь к вам в связи с …)", "Sooviksin teada, … (Хотел(а) бы узнать …)", "Palun andke teada, … (Пожалуйста, сообщите …)", "Oleksin väga tänulik, kui … (Был(а) бы очень благодарен/-на, если …)", "Lugupidamisega (С уважением)"],
   "tasks": [
    M("Kuidas alustada ametlikku kirja vallavalitsusele?", ["Lugupeetud vallavalitsus!", "Hei, vald!", "Kallis vallavalitsus!"], 0,
      "В официальном письме — Lugupeetud …! «Kallis» — только для близких."),
    G("Pöördun teie ___ seoses lasteaiakohaga.", ["poole"], "Устойчивое выражение: pöörduma kellegi poole — обращаться к кому-либо."),
    G("Palun ___ teada, millal koht vabaneb.", ["andke"], "teada andma — сообщать; вежливая просьба на «вы»: Palun andke teada."),
    G("Oleksin väga ___, kui leiaksite meile ajutise lahenduse.", ["tänulik"], "Oleksin tänulik, kui … — «был(а) бы благодарен/-на, если …» (условное наклонение в обеих частях)."),
    M("Milline lõpetus sobib ametlikku kirja?", ["Lugupidamisega", "Kallistades", "Tsau!"], 0,
      "Lugupidamisega — «с уважением». Kallistades и Tsau — неформальные."),
   ]},
  {"type": "writing", "minutes": 16, "title": "Kirjutamine: ametlik kiri",
   "prompt_et": "Teie pere kolis hiljuti uude valda. Teie kolmeaastane laps ei saanud kohta kodu lähedal asuvasse lasteaeda. Kirjutage vallavalitsusele kiri. Kirjutage:\n• kes te olete ja milline on teie olukord;\n• miks on lasteaiakoht kodu lähedal teile oluline;\n• mida te vallavalitsuselt palute või ettepanekuks teete.",
   "prompt_ru": "На экзамене письмо — первое задание части «kirjutamine» (около 140 слов). Оставьте 20 минут на письмо и 3 минуты на проверку. Конкретные детали (даты, расстояние, возраст ребёнка) делают письмо убедительным.",
   "words": {"min": 120, "max": 160},
   "checklist": [
    "Официальное обращение: Lugupeetud vallavalitsus!",
    "Первое предложение называет повод письма (Pöördun teie poole seoses …)",
    "Раскрыты все три пункта задания",
    "Есть конкретные детали (дата заявления, возраст ребёнка, расстояние)",
    "Просьба в условном наклонении (Sooviksin …, Oleksin tänulik, kui …)",
    "Заключение и подпись: Lugupidamisega + имя",
    "Абзацы, 120–160 слов"
   ],
   "phrases": ["Pöördun teie poole seoses …", "Meie pere kolis … ", "Kahjuks selgus, et …", "Kuna …, ei ole meil võimalik …", "Sooviksin teada, …", "Oleksin väga tänulik, kui …", "Ootan teie vastust.", "Lugupidamisega"],
   "model": "Lugupeetud vallavalitsus!\n\n"
    "Pöördun teie poole seoses lasteaiakohaga. Meie pere kolis septembris Koidu valda ja oleme siin ka oma elukoha registreerinud. Meie poeg Mark on kolmeaastane ja käis meie eelmises elukohas juba aasta aega lasteaias.\n\n"
    "Esitasime lasteaiakoha taotluse juba augustis, kuid saime vastuse, et kodu lähedal asuvas Päikese lasteaias vabu kohti ei ole. Meile pakuti kohta lasteaias, mis asub meie kodust kahekümne kilomeetri kaugusel. Kuna meil on ainult üks auto ja abikaasa töötab vahetustega, ei ole meil võimalik last iga päev nii kaugele viia.\n\n"
    "Mõlemad vanemad käivad tööl ja lähedal ei ela ühtegi sugulast, kes saaks last hoida. Sooviksin seetõttu teada, millal võiks Päikese lasteaias koht vabaneda. Oleksin väga tänulik, kui leiaksite ajutise lahenduse, näiteks lapsehoiu või koha mõnes teises lähedal asuvas lasteaias.\n\n"
    "Ootan teie vastust.\n\n"
    "Lugupidamisega\n"
    "Nimi Perekonnanimi"},
  review("Итог урока. Сравните письмо с образцом по чек-листу. Проверьте три частые ошибки: «pöörduma kellegi POOLE» (не «kellegile»), запятая перед kuna/kuid/et, "
         "порядок слов после «Kuna …, » — главное предложение начинается с глагола (…, EI OLE meil võimalik …). "
         "И помните: oma — когда владелец = подлежащее."),
 ]})

# ---------------------------------------------------------------- d021 reisimine ja turism (мини-пробный экзамен)
L.append({
 "id": "d021", "day": 21, "version": 1, "skill": "proovieksam",
 "title": "Väike proovieksam: reisimine", "title_ru": "Мини-пробный экзамен: путешествия", "topic": "reisimine ja turism",
 "goal_ru": "Письмо, аудирование и чтение в сжатом виде по таймеру, тема — путешествия и туризм. Итог третьей недели и повторение грамматики недели.",
 "blocks": [
  {"type": "intro", "minutes": 1, "title": "Reeglid",
   "text": "Работайте без словаря и подсказок, как на экзамене. Не открывайте расшифровку и образцы до конца урока. Порядок частей как на настоящем экзамене: письмо → аудирование → чтение. Аудиотекст звучит только один раз."},
  vocab([
   ("sihtkoht", "пункт назначения", "Saaremaa on suviti populaarne sihtkoht."),
   ("majutus", "проживание, размещение", "Majutus ja hommikusöök on hinna sees."),
   ("broneering", "бронирование", "Broneeringu saab tasuta tühistada kuni kaks päeva ette."),
   ("väljalend", "вылет", "Väljalend hilineb ilmastikuolude tõttu."),
   ("ligipääsetav", "доступный (в т.ч. для людей с инвалидностью)", "Muuseum on ratastooliga liikujatele täielikult ligipääsetav."),
   ("laudtee", "дощатая тропа", "Raba laudtee on kevadel osaliselt vee all."),
   ("turismihooaeg", "туристический сезон", "Turismihooaeg kestab Pärnus maist septembrini."),
  ], minutes=4),
  {"type": "writing", "minutes": 11, "title": "1. Kirjutamine (lühike)",
   "prompt_et": "Broneerisite Pärnu hotellis toa kaheks ööks, 14.–16. juulini. Teie plaanid muutusid. Kirjutage hotellile lühike kiri:\n• paluge muuta broneeringu kuupäevi;\n• küsige, kas hotellis on parkla;\n• tänage ja lõpetage viisakalt.",
   "words": {"min": 60, "max": 90},
   "checklist": ["Обращение: Tere! / Lugupeetud …", "Номер или даты бронирования", "Новые даты и вежливая просьба (Kas oleks võimalik …?)", "Вопрос о парковке", "Благодарность и подпись"],
   "phrases": ["Broneerisin teie hotellis …", "Kahjuks muutusid minu plaanid.", "Kas oleks võimalik …?", "Sooviksin teada, kas …", "Tänan ette!"],
   "model": "Tere!\n\nBroneerisin teie hotellis kaheks ööks toa, 14.–16. juulini (broneeringu number 2087). Kahjuks muutusid minu plaanid. Kas oleks võimalik broneering nädala võrra edasi lükata, 21.–23. juulile?\n\nKui need kuupäevad ei sobi, palun pakkuge mõni muu aeg juulis.\n\nSaabume autoga, seega sooviksin ka teada, kas hotellis on parkla ja kas parkimine on tasuline.\n\nTänan ette ja ootan teie vastust!\n\nParimate soovidega\nNimi Perekonnanimi"},
  {"type": "listening", "minutes": 7, "title": "2. Kuulamine", "plays": 1,
   "instruction_ru": "Как первое задание на экзамене — текст звучит только ОДИН раз. Сначала прочитайте вопросы (1 минута).",
   "transcript":
    "Head kuulajad, järgnevad reisiuudised.\n"
    "Sel suvel puhkas Eestis rohkem välisturiste kui kahel eelmisel aastal. Kõige enam külastajaid tuli Soomest, Lätist ja Saksamaalt. Turismiettevõtjate sõnul on eriti kasvanud nende reisijate arv, kes eelistavad linnade asemel loodust: matkaradu, rabasid ja saari.\n"
    "Saarte parvlaevadel muutub alates esmaspäevast sõiduplaan. Talvel väljuvad laevad mandrisadamast kord tunnis ja viimane laev väljub kell kakskümmend kaks. Pileteid soovitatakse osta ette internetist, sest nädalavahetustel on laevad sageli täis.\n"
    "Lennujaamas lõpevad järgmisel nädalal turvakontrolli ala ehitustööd. Seni palutakse reisijatel tulla lennujaama vähemalt kaks tundi enne väljalendu.\n"
    "Ja lõpetuseks hea uudis matkajatele: Lõuna-Eestis avati uus kaheksa kilomeetri pikkune laudtee, mis on ratastooliga liikujatele osaliselt ligipääsetav. Raja alguses asuvas külastuskeskuses saab laenutada ka räätsasid.",
   "tasks": [
    M("Kust tuli suvel kõige rohkem turiste?", ["Soomest, Lätist ja Saksamaalt", "Rootsist, Soomest ja Leedust", "Lätist, Poolast ja Saksamaalt"], 0,
      "«Kõige enam külastajaid tuli Soomest, Lätist ja Saksamaalt»."),
    M("Mida eelistab üha rohkem reisijaid?", ["suurlinnu", "loodust", "spaahotelle"], 1,
      "«eelistavad linnade asemel loodust» — asemel = вместо."),
    M("Mis kell väljub talvel viimane laev?", ["kell 20.00", "kell 21.00", "kell 22.00"], 2,
      "«viimane laev väljub kell kakskümmend kaks» = 22.00."),
    T("Laevapileteid soovitatakse osta sadamast.", False,
      "«Pileteid soovitatakse osta ette internetist»."),
    M("Kui palju aega enne väljalendu tuleks praegu lennujaama tulla?", ["vähemalt tund", "vähemalt kaks tundi", "vähemalt kolm tundi"], 1,
      "«tulla lennujaama vähemalt kaks tundi enne väljalendu»."),
    M("Mida saab külastuskeskuses laenutada?", ["jalgrattaid", "räätsasid", "telke"], 1,
      "«külastuskeskuses saab laenutada ka räätsasid» — räätsad = снегоступы/болотоступы."),
   ]},
  {"type": "reading", "minutes": 10, "title": "3. Lugemine",
   "instruction_ru": "Прочитайте текст и ответьте на вопросы. Время — 10 минут.",
   "text": "Aeglane reisimine\n\n"
    "Veel kümme aastat tagasi tähendas puhkus paljude jaoks odavat lennupiletit ja nädalavahetust võõras suurlinnas. Nüüd räägitakse üha sagedamini aeglasest reisimisest. Selle mõte on lihtne: vähem sihtkohti, rohkem aega.\n\n"
    "Aeglane reisija ei püüa nädalaga läbida viit linna. Ta valib ühe piirkonna, elab seal kauem ja liigub võimalikult palju rongi, jalgratta või jalgsi. Nii jõuab ta rääkida kohalike inimestega, käia turul ja leida kohti, mida reisijuhtides ei mainita.\n\n"
    "Tartu reisiblogija Liis Mägi ütleb, et hakkas aeglaselt reisima kogemata. «Minu lend tühistati ja pidin Itaaliast koju sõitma rongiga. Teekond võttis neli päeva, aga see oli mu elu parim reis,» meenutab ta. Nüüd sõidab ta igal suvel kuuks ajaks mõnda väikesesse külla ja teeb sealt kaugtööd.\n\n"
    "Aeglase reisimise pooldajad rõhutavad, et see on keskkonnasõbralikum ja sageli ka odavam, sest pikemaks ajaks üüritud korter maksab ööpäeva kohta vähem kui hotell. Kriitikud vastavad, et kõigil ei ole võimalik kuuks ajaks töölt eemal olla ning rongipiletid võivad Euroopas olla lennupiletitest kallimad.\n\n"
    "Mägi tunnistab, et aeglane reisimine ei sobi igaühele. «Aga isegi nädalase puhkuse võib veeta ühes kohas,» lisab ta. «Oluline ei ole kilomeetrid, vaid see, mida sa näed ja koged.»",
   "tasks": [
    M("Mis on aeglase reisimise põhimõte?", ["võimalikult palju linnu lühikese ajaga", "vähem sihtkohti, rohkem aega", "reisida ainult lennukiga"], 1,
      "«Selle mõte on lihtne: vähem sihtkohti, rohkem aega»."),
    M("Kuidas jõudis Liis Mägi aeglase reisimiseni?", ["Ta luges sellest raamatust.", "Tema lend tühistati ja ta sõitis koju rongiga.", "Ta kaotas töö."], 1,
      "«Minu lend tühistati ja pidin Itaaliast koju sõitma rongiga»; kogemata = случайно."),
    T("Liis Mägi puhkab igal suvel kuu aega ega tööta sel ajal.", False,
      "«sõidab ta igal suvel kuuks ajaks mõnda väikesesse külla ja teeb sealt kaugtööd» — она работает удалённо."),
    M("Miks on aeglane reisimine pooldajate arvates odavam?", ["Rongipiletid on odavamad.", "Pikemaks ajaks üüritud korter on ööpäeva kohta odavam kui hotell.", "Toit on maal odavam."], 1,
      "«pikemaks ajaks üüritud korter maksab ööpäeva kohta vähem kui hotell». Про поезда как раз говорят критики — что они могут быть дороже."),
    T("Kriitikute sõnul on rongiga reisimine alati odavam kui lennukiga.", False,
      "«rongipiletid võivad Euroopas olla lennupiletitest kallimad» — наоборот, могут быть дороже."),
   ]},
  grammar("Kordamine: 3. nädala grammatika",
   "Повторение тем недели: косвенное наклонение (-vat), транслатив/эссив (-ks/-na), mis/kes в придаточных, -ta/-mata, партитив множественного числа.", [
   G("Hotelli teatel ___ kõik toad juba broneeritud.", ["olevat"], "Чужие слова (hotelli teatel) → косвенное наклонение: olevat.", "olema"),
   G("Ta töötas suvel ___.", ["giidina"], "В качестве кого → эссив -na: giid → giidi → giidina.", "giid"),
   G("Läksime matkale ___ ja eksisime ära.", ["kaardita"], "Без чего → абессив: kaart → kaardi → kaardita.", "kaart"),
   M("Need on saared, ___ ma tahaksin külastada.", ["mida", "mis", "millele"], 0,
     "külastama требует партитива (külastan saart) → mida."),
   M("Rannas oli palju ___.", ["turiste", "turistid", "turisti"], 0,
     "palju + партитив множественного числа: turist → turiste."),
  ], minutes=4),
  review("Теперь откройте образцы и расшифровку. Проходной балл экзамена — 60% от общей суммы, и ни одна часть не может быть 0. "
         "Отметьте, в какой части результат ниже 60%: в следующем круге уделите ей больше внимания. "
         "Третья неделя пройдена: экономика, политика, СМИ, общество, безопасность, семья, путешествия. Новые уроки приходят автоматически с обновлениями базы.",
         title="Tulemus"),
 ]})
