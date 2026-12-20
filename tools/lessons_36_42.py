# -*- coding: utf-8 -*-
# Уроки 36–42 (неделя 6, 20.12.2026): волонтёрство, старение и соцпомощь, психическое здоровье,
# благополучие животных, музыка и народные традиции, море и острова, искусственный интеллект.
# Все тексты учебные, имена, названия и цифры вымышлены.
from lessons_15_21 import M, T, G, ABC, vocab, short, grammar, review

L = []

# ---------------------------------------------------------------- d036 vabatahtlikkus ja kodanikuühiskond
L.append({
 "id": "d036", "day": 36, "version": 1, "skill": "lugemine",
 "title": "Tasuta, aga mitte väärtusetu", "title_ru": "Бесплатно, но не бесценно", "topic": "vabatahtlikkus ja kodanikuühiskond",
 "goal_ru": "Чтение статьи о волонтёрстве и гражданском обществе: толоки, продовольственный банк, «микроволонтёрство». Грамматика — формы ma-инфинитива: -mas, -mast, -ma, -mata.",
 "blocks": [
  vocab([
   ("vabatahtlik", "волонтёр; добровольный", "Vabatahtlikud aitasid kevadel rannast prügi koristada."),
   ("talgud", "толока, коллективная безвозмездная работа", "Külaselts kutsub kõiki laupäeval talgutele."),
   ("mittetulundusühing (MTÜ)", "некоммерческое объединение", "Varjupaika peab väike mittetulundusühing."),
   ("annetus", "пожертвование", "Toidupank elab peamiselt annetustest."),
   ("kodanikuühiskond", "гражданское общество", "Tugev kodanikuühiskond ei oota, et riik kõik ise lahendaks."),
   ("heategevus", "благотворительность", "Kontserdi tulu läheb heategevuseks."),
   ("panustama", "вносить вклад, вкладываться", "Igaüks saab panustada nii palju, kui tal aega on."),
   ("eestvedaja", "руководитель, инициатор", "Ühingu eestvedaja on ise ka vabatahtlik."),
   ("kohustus", "обязанность, обязательство", "Paljud ei taha võtta pikaajalist kohustust."),
  ]),
  short(
   "Mees: Kas sa tuled laupäeval rannatalgutele?\n"
   "Naine: Millal need algavad?\n"
   "Mees: Kell kümme parkla juures. Prügikotid ja kindad saab kohapeal, aga kummikud võta ise kaasa.\n"
   "Naine: Hommikul ma ei jõua, mul on lapsega ujumistrenn. Kas võin keskpäeval tulla?\n"
   "Mees: Muidugi. Töö kestab kella kolmeni ja lõpus on ühine supisöök.", [
   M("Mida peab naine ise kaasa võtma?", ["prügikotid", "kummikud", "kindad"], 1,
     "«Prügikotid ja kindad saab kohapeal, aga kummikud võta ise kaasa» — kotid ja kindad antakse kohapeal."),
   M("Miks ei saa naine hommikul tulla?", ["Tal on tööl koosolek.", "Tal on lapsega ujumistrenn.", "Ta on haige."], 1,
     "«Hommikul ma ei jõua, mul on lapsega ujumistrenn»."),
   M("Mis toimub talgute lõpus?", ["ühine supisöök", "kontsert", "auhindade jagamine"], 0,
     "«lõpus on ühine supisöök»."),
  ]),
  {"type": "reading", "minutes": 16, "title": "Lugemine",
   "instruction_et": "Lugege artiklit ja vastake küsimustele.",
   "instruction_ru": "Сначала прочитайте текст целиком, затем отвечайте. Ответы идут в порядке текста. Обращайте внимание на слова-противопоставления: ometi, samas, siiski, vaid.",
   "text": "Tasuta, aga mitte väärtusetu\n\n"
    "Ühe uuringu järgi on viimase aasta jooksul vabatahtlikuna tegutsenud ligi pooled Eesti täiskasvanutest. Paljud ei pea end seejuures üldse vabatahtlikuks: nad aitavad korraldada kooli jõulupidu, osalevad kevadistel talgutel või hoiavad naabri koera, kui too on haiglas. Sotsioloogide sõnul ongi just selline igapäevane abi kodanikuühiskonna kõige kindlam alus.\n\n"
    "Kõige nähtavam on vabatahtlikkus kriiside ajal. Kui Eestisse saabus ootamatult tuhandeid sõjapõgenikke, olid esimesed abistajad sageli hoopis tavalised inimesed. Nad kogusid riideid, pakkusid ajutist peavarju ja tõlkisid ametiasutustes. Riik ja omavalitsused jõudsid oma süsteemid käivitada alles mõne nädala pärast.\n\n"
    "Ometi tunnistavad mittetulundusühingute eestvedajad, et vabatahtlike leidmine pikemaks ajaks on muutunud raskemaks. Inimesed on valmis aitama ühel päeval, kuid ei taha võtta kohustust käia kohal iga nädal. «Laupäeviti on toidupanga laos alati rahvast täis, aga kolmapäeva hommikul, kui toit tuleb poodidest ära tuua, ei ole meil kedagi,» räägib ühe toidupanga juht Helen Saar. Tema hinnangul ei ole põhjus mugavuses, vaid ajapuuduses: paljud töötavad kahel kohal või hoolitsevad laste ja eakate vanemate eest.\n\n"
    "Seetõttu otsivad organisatsioonid uusi lahendusi. Üha populaarsemaks muutub nn mikrovabatahtlikkus — ülesanded, mida saab teha paari tunniga ja sageli kodust lahkumata, näiteks tõlkida voldikut või kujundada plakatit. Ka mõned ettevõtted pakuvad töötajatele aastas üht või kahte vabatahtliku töö päeva, mille eest makstakse tavalist palka.\n\n"
    "Vabatahtlikkus ei ole siiski ainult teiste aitamine. Uuringud näitavad, et vabatahtlikuna tegutsevad inimesed on keskmiselt oma eluga rahulolevamad ja tunnevad end harvem üksikuna. Noorte jaoks on see ka võimalus saada töökogemust ja leida uusi tutvusi. «Kui keegi küsib, mida ma vabatahtlikuna olen saanud, vastan alati: rohkem, kui olen andnud,» ütleb Saar.",
   "tasks": [
    T("Kõik, kes teisi aitavad, peavad end vabatahtlikuks.", False,
      "«Paljud ei pea end seejuures üldse vabatahtlikuks» — многие помогают, но волонтёрами себя не считают."),
    M("Mida peavad sotsioloogid kodanikuühiskonna kõige kindlamaks aluseks?", ["suuri heategevusorganisatsioone", "igapäevast abi, mida inimesed üksteisele osutavad", "riigi toetusi"], 1,
      "«Sotsioloogide sõnul ongi just selline igapäevane abi kodanikuühiskonna kõige kindlam alus» — «selline» = школьный праздник, толоки, соседская собака."),
    M("Kes aitasid sõjapõgenikke kõige esimesena?", ["omavalitsused", "riigiasutused", "tavalised inimesed"], 2,
      "«olid esimesed abistajad sageli hoopis tavalised inimesed … Riik ja omavalitsused jõudsid … alles mõne nädala pärast»."),
    M("Mis on mittetulundusühingute praegune mure?", ["Vabatahtlikke on liiga palju.", "Raske on leida inimesi, kes aitaksid regulaarselt.", "Annetusi on vähem."], 1,
      "«vabatahtlike leidmine pikemaks ajaks on muutunud raskemaks … ei taha võtta kohustust käia kohal iga nädal»."),
    M("Millal on toidupangal abilistest puudus?", ["laupäeval", "kolmapäeva hommikul", "pühade ajal"], 1,
      "«kolmapäeva hommikul, kui toit tuleb poodidest ära tuua, ei ole meil kedagi». В субботу, наоборот, «rahvast täis»."),
    M("Mis on Helen Saare arvates peamine põhjus?", ["inimeste mugavus", "ajapuudus", "vähene teave"], 1,
      "«ei ole põhjus mugavuses, vaid ajapuuduses» — konstruktsioon «ei … vaid …» = не …, а …."),
    M("Mis on mikrovabatahtlikkus?", ["vabatahtlik töö välismaal", "lühikesed ülesanded, mida saab teha sageli kodus", "väikeste laste abistamine"], 1,
      "«ülesanded, mida saab teha paari tunniga ja sageli kodust lahkumata» — kodust lahkumata = не выходя из дома."),
    T("Ettevõtete vabatahtliku töö päevade eest töötajad palka ei saa.", False,
      "«mille eest makstakse tavalist palka» — обычную зарплату платят."),
    M("Mida näitavad uuringud vabatahtlike kohta?", ["Nad on oma eluga rahulolevamad.", "Nad teenivad rohkem.", "Nad on sagedamini väsinud."], 0,
      "«on keskmiselt oma eluga rahulolevamad ja tunnevad end harvem üksikuna»."),
   ]},
  grammar("Ma-tegevusnime vormid: -mas, -mast, -ma, -mata",
   "Форма на -ma отвечает на вопрос «куда / зачем?»: Lähen talgutele aitama. Lapsed jäid õue mängima. "
   "-mas — «где, в процессе чего?»: Helen on laos kaupa sorteerimas (сейчас занята сортировкой). "
   "-mast — «откуда, после какого занятия?»: Tulime rannast prügi koristamast. "
   "-mata — «не делая, без»: kodust lahkumata (не выходя из дома).", [
   G("Helen ei ole kontoris, ta on laos toitu ___.", ["sorteerimas"], "Где / в процессе → -mas: on sorteerimas.", "sorteerima"),
   G("Me tulime just rannast prügi ___.", ["koristamast"], "Откуда, после какого занятия → -mast: tulime koristamast.", "koristama"),
   G("Laupäeval lähen toidupanka ___.", ["aitama"], "Куда / с какой целью после глагола движения → -ma: lähen aitama.", "aitama"),
   M("Pärast talguid jäid lapsed randa ___.", ["mängima", "mängimas", "mängimast"], 0,
     "jääma + -ma: jäid mängima — остались играть. Ср. olid mängimas — были заняты игрой."),
   M("Mikrovabatahtlikuna saab aidata kodust ___.", ["lahkumata", "lahkumas", "lahkuma"], 0,
     "«не выходя из дома» → -mata: kodust lahkumata (это выражение есть в тексте)."),
  ], minutes=6),
  review("Итог урока. Структура статьи: волонтёров много, но многие так себя не называют → помощь в кризисе → проблема: трудно найти людей на постоянной основе → решения (микроволонтёрство, оплачиваемые дни) → польза для самих волонтёров. "
         "Вопросы с «ei … vaid …» проверяют, заметили ли вы вторую часть: ei mugavus, vaid ajapuudus. "
         "Грамматика: on sorteerimas (где), tulime koristamast (откуда), lähen aitama (куда), kodust lahkumata (не выходя)."),
 ]})

# ---------------------------------------------------------------- d037 vananemine ja hoolekanne
L.append({
 "id": "d037", "day": 37, "version": 1, "skill": "kirjutamine",
 "title": "Kui vanemad vajavad abi", "title_ru": "Когда родителям нужна помощь", "topic": "vananemine ja hoolekanne",
 "goal_ru": "Официальное письмо в волостную управу (около 140 слов) о помощи пожилому отцу. Короткий диалог о уходе за мамой. Грамматика — безличная форма в прошедшем времени: tehti, on tehtud, oli tehtud.",
 "blocks": [
  vocab([
   ("eakas", "пожилой; пожилой человек", "Eakad elavad maal sageli üksi."),
   ("hooldekodu", "дом по уходу (дом престарелых)", "Hooldekodu koha eest tuleb maksta üle tuhande euro kuus."),
   ("koduhooldus", "уход (помощь) на дому", "Koduhooldus võimaldab inimesel jääda oma koju."),
   ("omastehooldaja", "родственник, ухаживающий за близким", "Omastehooldajad vajavad ka ise puhkust."),
   ("hoolduskoormus", "нагрузка (бремя) по уходу за близким", "Riik soovib vähendada perede hoolduskoormust."),
   ("üksildus", "одиночество", "Üksildus on eakate seas sama suur probleem kui haigused."),
   ("päevakeskus", "дневной центр", "Päevakeskuses saavad eakad koos võimelda ja lõunat süüa."),
   ("abivahend", "вспомогательное средство (трость, ходунки)", "Ratastooli ja muid abivahendeid saab rentida."),
   ("taotlus", "заявление, ходатайство", "Taotluse võib esitada ka elektrooniliselt."),
  ]),
  short(
   "Naine: Ema kukkus eile jälle köögis. Õnneks midagi hullu ei juhtunud, aga ma ei julge teda enam üksi jätta.\n"
   "Mees: Kas ta oleks nõus hooldekodusse minema?\n"
   "Naine: Ei mingil juhul. Ta tahab oma kodus elada. Aga mina ei jõua iga päev Tartust Valka sõita.\n"
   "Mees: Küsi vallast koduhooldust. Hooldaja käiks tal paar korda nädalas, aitaks poes käia ja koristada. Lisaks saab paigaldada häirenupu.\n"
   "Naine: Häirenupp on hea mõte. Helistan homme sotsiaaltöötajale.", [
   M("Mis juhtus naise emaga?", ["Ta jäi haigeks.", "Ta kukkus köögis.", "Ta eksis ära."], 1,
     "«Ema kukkus eile jälle köögis» — jälle = снова, то есть не в первый раз."),
   M("Miks ei taha ema hooldekodusse minna?", ["Hooldekodu on liiga kallis.", "Ta tahab elada oma kodus.", "Hooldekodus pole vabu kohti."], 1,
     "«Ei mingil juhul. Ta tahab oma kodus elada» — ei mingil juhul = ни в коем случае."),
   M("Mida kavatseb naine kõigepealt teha?", ["kolida ema juurde", "helistada sotsiaaltöötajale", "osta emale telefoni"], 1,
     "«Helistan homme sotsiaaltöötajale»."),
  ]),
  grammar("Umbisikuline tegumood minevikus: tehti, on tehtud, oli tehtud",
   "Безличная форма — когда важно действие, а не тот, кто его совершил (часто в новостях и официальных письмах). "
   "Её легко образовать от причастия на -tud/-dud: avatud → avati (прошедшее), on avatud (перфект), oli avatud (плюсквамперфект), ei avatud (отрицание). "
   "Ещё: tehtud → tehti, saadud → saadi, suurendatud → suurendati, hoolitsetud → hoolitseti. Если в предложении есть подлежащее (pere, vald), используйте обычную форму: Vald avas keskuse.", [
   G("Eelmisel aastal ___ vallas uus päevakeskus.", ["avati"], "Кто открыл — неважно → безличное прошедшее: avatud → avati.", "avama"),
   G("Teie taotlus on ___ ja edastatud sotsiaaltöötajale.", ["registreeritud"], "Перфект безличной формы: on + -tud: on registreeritud.", "registreerima"),
   M("Kui ma koju jõudsin, ___ ema juba arsti juurde viidud.", ["oli", "on", "oleks"], 0,
     "Действие произошло до другого действия в прошлом → плюсквамперфект: oli viidud."),
   G("Hooldekodude kohti ___ eelmisel aastal kahekümne võrra.", ["suurendati"], "Безличное прошедшее: suurendatud → suurendati.", "suurendama"),
   M("Vanasti ___ eakate eest peamiselt kodus.", ["hoolitseti", "hoolitses", "hoolitsetud"], 0,
     "Подлежащего нет → безличная форма: hoolitseti (заботились). hoolitses требует подлежащего (pere hoolitses), hoolitsetud — причастие без глагола."),
  ], minutes=6),
  {"type": "writing", "minutes": 17, "title": "Kirjutamine: ametlik kiri",
   "prompt_et": "Teie 84-aastane isa elab üksi maal ega tule enam igapäevaste toimetustega hästi toime. Kirjutage vallavalitsuse sotsiaalosakonnale kiri (umbes 140 sõna):\n• kirjeldage lühidalt isa olukorda;\n• küsige, milliseid teenuseid vald eakatele pakub;\n• küsige, kui palju teenused maksavad ja kuidas neid taotleda.",
   "prompt_ru": "Первый текст письменной части — письмо (около 140 слов). Официальный стиль: обращение Lugupeetud …, вежливое «Teie» с большой буквы, условное наклонение в просьбах (sooviksin, kas oleks võimalik), подпись с контактами.",
   "words": {"min": 120, "max": 160},
   "checklist": [
    "Официальное обращение: Lugupeetud …",
    "В первом предложении ясно, по какому делу вы пишете (Pöördun Teie poole … asjus)",
    "Коротко описано положение отца: возраст, где живёт, что не может делать сам",
    "Вопрос об услугах — вежливо, в условном наклонении (Sooviksin teada …, Kas oleks võimalik …)",
    "Вопрос о цене и о том, как подать заявление",
    "Прощание (Ette tänades / Lugupidamisega), имя и контакт",
    "120–160 слов"
   ],
   "phrases": ["Pöördun Teie poole … asjus.", "Sooviksin teada, milliseid teenuseid …", "Kas oleks võimalik …?", "Palun teatage, …", "Samuti palun selgitada, …", "Ette tänades"],
   "model": "Lugupeetud sotsiaalosakonna töötaja\n\n"
    "Pöördun Teie poole oma isa Toomas Lepa asjus, kes elab üksinda Metsküla külas. Isa on 84-aastane ja tal on viimasel ajal tervisega raskusi. Pärast kukkumist kõnnib ta kepiga ega suuda enam ise poes käia ega maja kütta. Mina elan Tallinnas ja saan teda külastada ainult nädalavahetustel.\n\n"
    "Sooviksin teada, milliseid teenuseid vald eakatele pakub. Kas oleks võimalik saada koduhooldust, näiteks abi poes käimisel ja koristamisel? Huvitaks ka, kas vald aitab paigaldada häirenuppu.\n\n"
    "Palun teatage, kui palju need teenused maksavad ja kas hind sõltub pensioni suurusest. Samuti palun selgitada, milliseid dokumente on taotluse esitamiseks vaja ja kas taotluse saab esitada ka elektrooniliselt.\n\n"
    "Ette tänades\n"
    "Kati Lepp\n"
    "tel 5123 4567"},
  review("Итог урока. Сравните письмо с образцом по чек-листу. В официальном письме главное — ясная цель в первом предложении, вежливые вопросы в условном наклонении и все три пункта задания. "
         "Безличное прошедшее: avati, suurendati, hoolitseti; перфект — on registreeritud; плюсквамперфект — oli viidud. "
         "Если чек-лист выполнен меньше чем на 80%, перепишите абзац с вопросами, используя Sooviksin teada … и Kas oleks võimalik …."),
 ]})

# ---------------------------------------------------------------- d038 vaimne tervis
L.append({
 "id": "d038", "day": 38, "version": 1, "skill": "kuulamine",
 "title": "Kui mure ei lähe üle", "title_ru": "Когда тревога не проходит", "topic": "vaimne tervis",
 "goal_ru": "Аудирование: короткий диалог коллег и радиопередача (около 2 минут) о психическом здоровье, выгорании и о том, куда обращаться за помощью. Грамматика — прилагательные на -lik, -line, -ne и -tu.",
 "blocks": [
  vocab([
   ("vaimne tervis", "психическое здоровье", "Vaimse tervise eest tuleb hoolitseda samamoodi nagu füüsilise eest."),
   ("läbipõlemine", "выгорание", "Pikaajaline ületöötamine võib viia läbipõlemiseni."),
   ("ärevus", "тревога, тревожность", "Enne eksamit tundis ta tugevat ärevust."),
   ("masendus", "подавленность, депрессивное состояние", "Pimedal ajal kurdavad paljud masenduse üle."),
   ("pingeline", "напряжённый", "Aasta lõpp on tööl kõige pingelisem aeg."),
   ("häbimärgistamine", "стигматизация", "Vaimsete probleemide häbimärgistamine on vähenenud."),
   ("pöörduma (kellegi poole)", "обращаться (к кому-то)", "Kui uni on mitu nädalat halb, pöörduge perearsti poole."),
   ("ravijärjekord", "очередь на лечение", "Psühhiaatri ravijärjekord võib olla mitu kuud."),
   ("nõustamine", "консультирование", "Veebinõustamine on tasuta ja anonüümne."),
  ]),
  short(
   "Mari: Andres, sa näed väga väsinud välja. Kas kõik on korras?\n"
   "Andres: Ausalt öeldes mitte eriti. Juba kuu aega magan halvasti ja tööl ei suuda millelegi keskenduda.\n"
   "Mari: Kas sa oled kellegagi sellest rääkinud?\n"
   "Andres: Ei. Mõtlesin, et see läheb puhkusel ise üle.\n"
   "Mari: Meie firmas saab ju kolm korda aastas tasuta psühholoogi juures käia. Ma kasutasin seda eelmisel kevadel ja see aitas väga.\n"
   "Andres: Ma ei teadnudki. Uurin personaliosakonnast järele.", [
   M("Mis Andrest vaevab?", ["seljavalu", "halb uni ja keskendumisraskused", "konflikt ülemusega"], 1,
     "«Juba kuu aega magan halvasti ja tööl ei suuda millelegi keskenduda»."),
   M("Mida Andres seni lootis?", ["et ülemus annab talle puhkust", "et mure läheb puhkusel ise üle", "et Mari aitab teda tööl"], 1,
     "«Mõtlesin, et see läheb puhkusel ise üle»."),
   M("Mida firma töötajatele pakub?", ["tasuta psühholoogi kolm korda aastas", "lisapuhkust", "spordiklubi kaarti"], 0,
     "«Meie firmas saab ju kolm korda aastas tasuta psühholoogi juures käia»."),
  ]),
  {"type": "listening", "minutes": 14, "title": "Raadiosaade: vaimne tervis", "plays": 2,
   "instruction_et": "Kuulake raadiosaadet kaks korda ja vastake küsimustele.",
   "instruction_ru": "Текст около 2 минут. Сначала прочитайте вопросы, при первом прослушивании отмечайте ответы, при втором — проверяйте. Вопросы идут в порядке текста.",
   "transcript":
    "Tere! Saates «Tervise teekond» räägime täna vaimsest tervisest.\n"
    "Ühe uuringu põhjal on peaaegu iga neljas täiskasvanu viimase aasta jooksul tundnud pikka aega ärevust või masendust. Kõige sagedamini kurdavad selle üle noored naised ja üksi elavad eakad. Paljud ei pöördu aga kellegi poole abi saamiseks. Psühholoogide sõnul on sellel kaks peamist põhjust: inimesed ei võta oma muret tõsiselt ja kardavad, et teised peavad neid nõrgaks.\n"
    "Viimastel aastatel on häbimärgistamine siiski vähenenud. Tuntud inimesed räägivad avalikult oma läbipõlemisest ja noored arutavad vaimse tervise teemadel julgelt sotsiaalmeedias. Samas on tekkinud uus probleem: kui iga halba päeva nimetatakse depressiooniks, on raske aru saada, millal on päriselt vaja spetsialisti abi.\n"
    "Kliiniline psühholoog Liis Tamm soovitab jälgida kolme märki. Kui meeleolu on halb rohkem kui kaks nädalat järjest, kui uni ja söömine on muutunud ning kui inimene ei tunne enam rõõmu asjadest, mis talle varem meeldisid, tasub abi otsida. Esimene samm võib olla jutuajamine perearstiga, kes saab suunata psühholoogi või psühhiaatri juurde.\n"
    "Suurim takistus on ravijärjekorrad. Psühhiaatri vastuvõtule tuleb mõnes maakonnas oodata mitu kuud. Seepärast on loodud veebipõhine nõustamine, kus saab spetsialistiga rääkida juba samal või järgmisel päeval. Paljud tööandjad pakuvad töötajatele ka tasuta psühholoogi konsultatsioone.\n"
    "Liis Tamm rõhutab, et vaimse tervise eest saab hoolitseda samamoodi nagu füüsilise tervise eest. Regulaarne liikumine, piisav uni ja suhtlemine lähedastega on tema sõnul sama olulised kui vitamiinid. «Luumurruga me ju ei oota, kuni see ise paraneb. Hingehaavaga ei tasu samuti oodata,» ütleb ta.\n"
    "Kui olete kriisis või muretsete lähedase pärast, helistage tasuta usaldustelefonile, mis töötab ööpäev läbi.",
   "tasks": [
    M("Kes kurdavad ärevuse ja masenduse üle kõige sagedamini?", ["keskealised mehed", "noored naised ja üksi elavad eakad", "koolilapsed"], 1,
      "«Kõige sagedamini kurdavad selle üle noored naised ja üksi elavad eakad»."),
    M("Miks ei pöördu paljud abi saamiseks?", ["Abi on liiga kallis.", "Nad ei võta muret tõsiselt ja kardavad, et neid peetakse nõrgaks.", "Nad ei tea, kuhu pöörduda."], 1,
      "Две причины: «ei võta oma muret tõsiselt ja kardavad, et teised peavad neid nõrgaks»."),
    T("Vaimse tervise probleemide häbimärgistamine on viimastel aastatel kasvanud.", False,
      "«häbimärgistamine siiski vähenenud» — уменьшилась, а не выросла."),
    M("Millise uue probleemi on toonud kaasa avatum arutelu?", ["Inimesed räägivad sellest liiga vähe.", "Raske on aru saada, millal on päriselt vaja spetsialisti.", "Psühholooge on liiga palju."], 1,
      "«kui iga halba päeva nimetatakse depressiooniks, on raske aru saada, millal on päriselt vaja spetsialisti abi»."),
    M("Millal tasub Liis Tamme sõnul abi otsida?", ["kohe pärast esimest halba päeva", "kui halb meeleolu kestab üle kahe nädala ning uni, söömine ja rõõm on muutunud", "ainult siis, kui töö kannatab"], 1,
      "Три признака: «rohkem kui kaks nädalat järjest», «uni ja söömine on muutunud», «ei tunne enam rõõmu»."),
    M("Kelle poole võib pöörduda esimesena?", ["perearsti", "tööandja", "politsei"], 0,
      "«Esimene samm võib olla jutuajamine perearstiga, kes saab suunata psühholoogi või psühhiaatri juurde»."),
    M("Mis on saate järgi suurim takistus?", ["kõrge hind", "pikad ravijärjekorrad", "spetsialistide vähene haridus"], 1,
      "«Suurim takistus on ravijärjekorrad … tuleb mõnes maakonnas oodata mitu kuud»."),
    T("Veebinõustamises saab spetsialistiga rääkida juba samal või järgmisel päeval.", True,
      "«veebipõhine nõustamine, kus saab spetsialistiga rääkida juba samal või järgmisel päeval»."),
    M("Mida tahab Liis Tamm luumurru võrdlusega öelda?", ["Vaimsed probleemid on harvemad kui luumurrud.", "Ka hingehaavaga ei tasu oodata, et see ise paraneks.", "Füüsiline tervis on olulisem."], 1,
      "«Luumurruga me ju ei oota, kuni see ise paraneb. Hingehaavaga ei tasu samuti oodata» — душевную рану тоже не стоит оставлять без помощи."),
   ]},
  grammar("Omadussõnad: -lik, -line, -ne ja -tu",
   "Суффиксы прилагательных помогают понять слово без словаря. "
   "-lik — «свойственный, похожий»: sõber → sõbralik (дружелюбный), ema → emalik. "
   "-line / -ne — «имеющий что-то, с чем-то»: pinge → pingeline (напряжённый), vihm → vihmane (дождливый), puu → puine. "
   "-tu — «без чего-то»: abi → abitu (беспомощный), lootus → lootusetu (безнадёжный), mõte → mõttetu (бессмысленный).", [
   G("Tal on väga ___ töö: pidevad tähtajad ja koosolekud.", ["pingeline"], "Есть напряжение → -line: pinge → pingeline.", "pinge"),
   G("Pärast pikka haigust tundis ta end ___.", ["abituna", "abitu"], "Без помощи → -tu: abitu (беспомощный); после tundma end — эссив abituna.", "abi + без"),
   M("Terve nädal oli ilm hall ja ___.", ["vihmane", "vihmalik", "vihmatu"], 0,
     "С дождём → vihmane. vihmatu — наоборот, без дождя."),
   M("Psühholoog oli väga ___ ja kuulas mind tähelepanelikult.", ["sõbralik", "sõbratu", "sõbrane"], 0,
     "«Как друг, дружелюбный» → -lik: sõbralik."),
   G("Olukord ei ole ___: abi on olemas.", ["lootusetu"], "Без надежды → -tu: lootus → lootusetu.", "lootus"),
  ], minutes=6),
  review("Итог урока. Главное из передачи: проблемы встречаются часто, стигмы меньше, но легко перепутать плохой день и болезнь; три признака (больше двух недель, сон и аппетит, пропала радость); первый шаг — семейный врач, очереди длинные, поэтому есть онлайн-консультации. "
         "В аудировании ловите числа и перечисления: «kaks põhjust», «kolm märki». "
         "Суффиксы: -lik (sõbralik), -line/-ne (pingeline, vihmane), -tu (abitu, lootusetu)."),
 ]})

# ---------------------------------------------------------------- d039 loomade heaolu
L.append({
 "id": "d039", "day": 39, "version": 1, "skill": "kirjutamine",
 "title": "Kes vastutab loomade eest?", "title_ru": "Кто отвечает за животных", "topic": "loomade heaolu",
 "goal_ru": "Письмо-рассуждение (около 180 слов) о благополучии животных: брошенные питомцы, содержание на фермах, ответственность государства и людей. Грамматика — совет и обязанность: peaks, tuleks, võiks, ei tohiks.",
 "blocks": [
  vocab([
   ("loomapidaja", "владелец (содержатель) животного", "Loomapidaja vastutab oma looma tervise eest."),
   ("varjupaik", "приют (для животных)", "Varjupaigas ootab uut kodu üle saja kassi."),
   ("hülgama", "бросать, оставлять", "Igal suvel hüljatakse sadu lemmikloomi."),
   ("kiibistama", "чипировать", "Kõik koerad peavad olema kiibistatud."),
   ("puur", "клетка", "Kanade pidamine kitsastes puurides on paljudes riikides keelatud."),
   ("karusloomakasvatus", "звероводство (разведение пушных зверей)", "Mitmes Euroopa riigis on karusloomakasvatus lõpetatud."),
   ("julm", "жестокий", "Looma julma kohtlemise eest võib saada trahvi."),
   ("vastutustundlik", "ответственный", "Vastutustundlik omanik mõtleb enne looma võtmist hoolikalt läbi."),
   ("loomkatse", "опыт на животных", "Kosmeetikat ei tohi Euroopa Liidus loomkatsetega testida."),
  ]),
  short(
   "Naine: Kas te võtsite lõpuks varjupaigast koera?\n"
   "Mees: Jah, kolm nädalat tagasi. Ta on kaheaastane segavereline ja ta nimi on Muri.\n"
   "Naine: Kas tal oli alguses raske harjuda?\n"
   "Mees: Esimestel päevadel ta peitis end voodi alla ja kartis kõiki mehi. Nüüd tuleb ta juba ise paitust küsima.\n"
   "Naine: Tore! Kas te pidite palju asju ostma?\n"
   "Mees: Varjupaik oli ta juba kiibistanud ja vaktsineerinud, nii et ostsime ainult rihma ja aseme.", [
   M("Kust on koer pärit?", ["kasvatajalt", "varjupaigast", "naabrilt"], 1,
     "«Kas te võtsite lõpuks varjupaigast koera? — Jah»."),
   M("Kuidas Muri esimestel päevadel käitus?", ["Ta haukus kogu aeg.", "Ta peitis end ja kartis mehi.", "Ta ei söönud midagi."], 1,
     "«ta peitis end voodi alla ja kartis kõiki mehi»."),
   M("Mida pidid nad koerale ostma?", ["rihma ja aseme", "vaktsiini", "kiibi"], 0,
     "«Varjupaik oli ta juba kiibistanud ja vaktsineerinud, nii et ostsime ainult rihma ja aseme»."),
  ]),
  grammar("Soovitus ja kohustus: peaks, tuleks, võiks, ei tohiks",
   "В рассуждении советы и требования звучат мягче в условном наклонении. "
   "peaks (pidama) + ma-инфинитив — «следовало бы, должен»: Riik peaks farme kontrollima. Мн. ч.: omanikud peaksid. "
   "tuleks (безличное) + da-инфинитив — «нужно, следует»: Kõik loomad tuleks kiibistada. "
   "võiks + da-инфинитив — «мог бы, было бы хорошо»: Linn võiks varjupaika toetada. "
   "ei tohiks + da-инфинитив — «не следует, нельзя»: Koera ei tohiks palavaga autosse jätta.", [
   G("Iga koeraomanik ___ oma koera kiibistama.", ["peaks"], "pidama в условном наклонении + ma-инфинитив: peaks kiibistama.", "pidama"),
   G("Enne looma võtmist ___ hoolikalt läbi mõelda, kas sul on tema jaoks aega.", ["tuleks"], "Безличное «следует» + da-инфинитив: tuleks läbi mõelda.", "tulema"),
   M("Koera ___ palava ilmaga autosse üksi jätta.", ["ei tohiks", "ei peaks", "ei hakkaks"], 0,
     "После пропуска стоит da-инфинитив jätta → подходит только ei tohiks (+ da). peaks и hakkaks требуют ma-инфинитива (jätma)."),
   M("Linn ___ varjupaiku rohkem toetada.", ["võiks", "peaks", "pidi"], 0,
     "võima + da-инфинитив: võiks toetada. С peaks было бы toetama."),
   G("Loomapidajad ___ teadma, et looma hülgamine on karistatav.", ["peaksid"], "Подлежащее во множественном числе → peaksid (+ ma-инфинитив teadma).", "pidama"),
  ], minutes=6),
  {"type": "writing", "minutes": 17, "title": "Kirjutamine: arvamuskirjutis",
   "prompt_et": "Kirjutage arvamuskirjutis teemal «Kes vastutab loomade heaolu eest?» (umbes 180 sõna). Kirjutage:\n• miks on loomade heaolu oluline;\n• milliseid probleeme te näete (näiteks hüljatud lemmikloomad, loomade pidamine farmides);\n• mida peaksid tegema riik ja inimesed ise.",
   "prompt_ru": "Второй текст письменной части (около 180 слов). Структура: вступление → почему это важно → проблемы → что делать (peaks, tuleks, võiks) → вывод. Не забудьте и о государстве, и о людях — это два разных адресата.",
   "words": {"min": 160, "max": 200},
   "checklist": [
    "Есть заголовок и вступление, где понятна тема",
    "Раскрыты все три пункта задания, каждый — в отдельном абзаце",
    "Минимум две причины, почему тема важна (Esiteks …, Teiseks …)",
    "Названы конкретные проблемы с примером",
    "Предложения и для государства, и для людей — с peaks/tuleks/võiks",
    "Последний абзац — вывод (Kokkuvõtteks …)",
    "160–200 слов"
   ],
   "phrases": ["Ühiskonda saab hinnata selle järgi, kuidas …", "Esiteks …, teiseks …", "Kahjuks …", "Riik peaks …", "… tuleks …", "Inimesed võiksid …", "Kokkuvõtteks arvan, et …"],
   "model": "Kes vastutab loomade heaolu eest?\n\n"
    "Ühiskonda saab hinnata selle järgi, kuidas see kohtleb nõrgemaid. Loomad ei saa enda eest rääkida, seepärast peame seda tegema meie.\n\n"
    "Minu arvates on loomade heaolu oluline kahel põhjusel. Esiteks tunnevad loomad valu ja hirmu samamoodi nagu inimesed. Teiseks mõjutab loomade halb kohtlemine ka meid endid: haiged farmiloomad võivad levitada haigusi ja hüljatud koerad tekitavad linnades probleeme.\n\n"
    "Kahjuks on probleeme endiselt palju. Igal suvel tuuakse varjupaikadesse sadu kasse ja koeri, kellest omanikud on puhkuse ajaks lihtsalt loobunud. Samuti peetakse mõnes farmis loomi kitsastes puurides, kus nad ei saa vabalt liikuda.\n\n"
    "Mida tuleks teha? Riik peaks farme rangemalt kontrollima ja julma kohtlemise eest karmimalt karistama. Kõik lemmikloomad tuleks kiibistada, et hülgajad oleks võimalik üles leida. Inimesed võiksid aga enne looma võtmist põhjalikult mõelda, kas neil on tema jaoks aega ja raha.\n\n"
    "Kokkuvõtteks arvan, et vastutus on nii riigil kui ka igaühel meist. Vastutustundlik suhtumine loomadesse ei nõua suuri kulutusi, vaid eelkõige tähelepanu ja hoolivust."},
  review("Итог урока. Сравните текст с образцом по чек-листу. В рассуждении на тему «кто отвечает» важно назвать обоих адресатов — государство и людей — и дать каждому конкретное предложение. "
         "Грамматика: peaks + ma (peaks kontrollima), tuleks / võiks / ei tohiks + da (tuleks kiibistada, võiks toetada, ei tohiks jätta). "
         "Если чек-лист выполнен меньше чем на 80%, перепишите абзац с предложениями, используя все четыре формы."),
 ]})

# ---------------------------------------------------------------- d040 muusika ja pärimus
L.append({
 "id": "d040", "day": 40, "version": 1, "skill": "lugemine",
 "title": "Vanad laulud, uued lauljad", "title_ru": "Старые песни, новые исполнители", "topic": "muusika ja pärimus",
 "goal_ru": "Чтение в формате экзамена: соотнести утверждения с абзацами A–E и ответить на вопросы. Тема — рунические песни (regilaul), фольклорные фестивали и передача традиций. Грамматика — краткий иллатив: majja, metsa, linna, koju.",
 "blocks": [
  vocab([
   ("pärimusmuusika", "традиционная (народная) музыка", "Pärimusmuusika festivalile tuleb igal suvel tuhandeid inimesi."),
   ("regilaul", "руническая песня (древняя эстонская песня)", "Regilaulus kordab koor eeslaulja rida."),
   ("eeslaulja", "запевала", "Eeslaulja laulab rea ette ja teised kordavad."),
   ("kannel", "каннель (эстонские гусли)", "Muusikatunnis õpivad lapsed kannelt mängima."),
   ("rahvarõivad", "народный костюм", "Laulupeol kannavad paljud rahvarõivaid."),
   ("laulupidu", "праздник песни", "Laulupeo proovid algavad juba talvel."),
   ("põlvkond", "поколение", "Laulud on kandunud põlvkonnalt põlvkonnale."),
   ("edasi andma", "передавать (дальше)", "Vanaema andis oma teadmised edasi lapselastele."),
   ("seade", "аранжировка", "Ansambel esitas vana laulu uues seades."),
  ]),
  short(
   "Mees: Kas sa tuled sel suvel laulupeole?\n"
   "Naine: Muidugi! Meie koor on juba jaanuarist saati proovides käinud. Laulame kuut laulu.\n"
   "Mees: Kas sa oled rahvarõivad juba valmis saanud?\n"
   "Naine: Seelik on valmis, aga vöö kudumine võtab veel aega. Vanaema lubas aidata.\n"
   "Mees: Mina tulen pealtvaatajaks. Ostsin piletid juba novembris, muidu poleks häid kohti enam saanud.", [
   M("Mitut laulu naise koor laulab?", ["kolme", "kuut", "kümmet"], 1,
     "«Laulame kuut laulu»."),
   M("Mis on rahvarõivastest veel pooleli?", ["seelik", "vöö", "pluus"], 1,
     "«Seelik on valmis, aga vöö kudumine võtab veel aega»."),
   M("Millal ostis mees piletid?", ["jaanuaris", "novembris", "eile"], 1,
     "«Ostsin piletid juba novembris». Jaanuar — это начало репетиций хора."),
  ]),
  {"type": "reading", "minutes": 16, "title": "Lugemine",
   "instruction_et": "Lugege teksti. Millises lõigus (A–E) räägitakse järgmisest? Seejärel vastake küsimustele.",
   "instruction_ru": "Задание как на экзамене: сначала быстро прочитайте все абзацы и дайте каждому «ярлык» одним словом (история, фестивали, эксперименты, спор, дети). Затем соотносите утверждения. Ответы на последние вопросы идут не по порядку абзацев.",
   "text": "Vanad laulud, uued lauljad\n\n"
    "A. Regilaul on vanim teadaolev eesti laulutraditsioon. Seda lauldi tööd tehes, pulmades ja pühade ajal: eeslaulja laulis rea ette ja teised kordasid seda. Linnastumise ja uute riimiliste laulude levikuga hakkas regilaul aga 19. sajandil kaduma. Seda, et me neid laule tänapäeval üldse tunneme, võime tänada rahvaluulekogujaid, kes käisid külast külla ja panid kirja kümneid tuhandeid laule.\n\n"
    "B. Pikka aega peeti pärimusmuusikat eelkõige muuseumide ja arhiivide asjaks. Olukord muutus, kui hakkasid levima suvised folgifestivalid. Praegu tuleb neile kümneid tuhandeid kuulajaid ning mitu väikelinna on festivalide kaudu saanud tuntuks ka välismaal. Korraldajate sõnul ei tule inimesed ainult kontserte kuulama, vaid ka ise tantsima, laulma ja pillimängu õppima.\n\n"
    "C. Noored muusikud ei piirdu vanade laulude kordamisega. Mõni ansambel ühendab regilaulu elektroonilise muusikaga, teine mängib kannelt koos džässi- või rokkpillidega. Selliseid esitajaid kutsutakse esinema ka rahvusvahelistele festivalidele, kus kuulajad küll sõnadest aru ei saa, kuid tunnevad ära midagi erilist ja omanäolist.\n\n"
    "D. Kõik ei pea uusi seadeid siiski õnnestunuks. Osa rahvaluuleteadlasi leiab, et kui vana laulust tehakse moodne hitt, kaob sellest see, mis tegi selle väärtuslikuks: lihtsus ja ühine laulmine. Teised vastavad, et pärimus on alati muutunud ning ka meie esivanemad kohandasid laule oma aja järgi. «Elav pärimus ei ole muuseumieksponaat,» ütleb üks noor muusik.\n\n"
    "E. Selleks et traditsioon jätkuks, peab see jõudma ka lasteni. Mitmes koolis õpitakse muusikatunnis kannelt mängima ja regilaule laulma. Lasteaedades kasutatakse liisusalme ja ringmänge, mis on samuti osa pärimusest. Kõige olulisem on aga see, kas laulud kõlavad ka kodus. Uuringud näitavad, et lapsed, kelle vanemad laulavad, laulavad hiljem ka ise rohkem.",
   "tasks": [
    M("Millises lõigus selgitatakse, kuidas vanad laulud säilisid?", ABC, 0,
      "A: «võime tänada rahvaluulekogujaid, kes … panid kirja kümneid tuhandeid laule»."),
    M("Millises lõigus räägitakse pere rollist traditsiooni jätkumisel?", ABC, 4,
      "E: «Kõige olulisem on aga see, kas laulud kõlavad ka kodus … lapsed, kelle vanemad laulavad …»."),
    M("Millises lõigus kirjeldatakse, kuidas vana ja uut muusikat kokku segatakse?", ABC, 2,
      "C: «ühendab regilaulu elektroonilise muusikaga, teine mängib kannelt koos džässi- või rokkpillidega»."),
    M("Millises lõigus on juttu sellest, et pärimusmuusika tõi väikelinnadele tuntust?", ABC, 1,
      "B: «mitu väikelinna on festivalide kaudu saanud tuntuks ka välismaal»."),
    M("Millises lõigus esitatakse kaks vastandlikku arvamust?", ABC, 3,
      "D: «Osa rahvaluuleteadlasi leiab … Teised vastavad …» — два противоположных мнения."),
    T("Regilaulu laulis eeslaulja algusest lõpuni üksi.", False,
      "A: «eeslaulja laulis rea ette ja teised kordasid seda» — остальные повторяли."),
    T("Rahvusvahelistel festivalidel saavad kuulajad regilaulu sõnadest aru.", False,
      "C: «kuulajad küll sõnadest aru ei saa, kuid tunnevad ära midagi erilist»."),
    M("Mida kardavad osa rahvaluuleteadlasi?", ["et noored ei laula enam üldse", "et moodsas seades kaob laulu lihtsus ja ühine laulmine", "et festivalid on liiga kallid"], 1,
      "D: «kaob sellest see, mis tegi selle väärtuslikuks: lihtsus ja ühine laulmine»."),
   ]},
  grammar("Lühike sisseütlev: majja, metsa, linna, koju",
   "У многих частых слов есть краткий иллатив (куда?) — без -sse. Обе формы обычно правильные, но краткая звучит естественнее: "
   "linn → linna (linnasse), mets → metsa (metsasse), saun → sauna (saunasse), pood → poodi (poesse), maja → majja (majasse), raamatukogu → raamatukokku (raamatukogusse). "
   "kodu → только koju. Названия мест обычно с -sse: Tartusse, Viljandisse.", [
   G("Pärast laulupidu sõitsime tagasi ___.", ["linna", "linnasse"], "Куда? linn → linna (кратко) или linnasse.", "linn"),
   G("Lapsed jooksid ___ marju korjama.", ["metsa", "metsasse"], "Куда? mets → metsa (кратко) или metsasse.", "mets"),
   G("Õhtul läheme ___.", ["sauna", "saunasse"], "Куда? saun → sauna или saunasse.", "saun"),
   M("Pärast koori proovi läksin otse ___.", ["koju", "kodusse", "kodule"], 0,
     "«Домой» — всегда koju. kodusse встречается только в составных словах: hooldekodusse."),
   M("Festivali järel kolisime ___.", ["Viljandisse", "Viljandi", "Viljandile"], 0,
     "Названия городов обычно получают -sse: Viljandisse. Краткая форма у них не используется."),
  ], minutes=6),
  review("Итог урока. «Ярлыки» абзацев: A — история и сохранение песен, B — фестивали, C — эксперименты с жанрами, D — спор о новых аранжировках, E — дети и семья. "
         "Слова-сигналы: «Osa … leiab … Teised vastavad» = два мнения; «küll …, kuid …» = хотя …, но …. "
         "Краткий иллатив: linna, metsa, sauna, poodi, majja, raamatukokku; домой — только koju; города — Viljandisse."),
 ]})

# ---------------------------------------------------------------- d041 meri ja saared (длинный текст)
L.append({
 "id": "d041", "day": 41, "version": 1, "skill": "kuulamine",
 "title": "Elu saarel", "title_ru": "Жизнь на острове", "topic": "meri ja saared",
 "goal_ru": "Длинное аудирование (около 6 минут): радиоинтервью с жительницей маленького острова — паром и ледовая дорога, школа, услуги, туристы, штормы. Грамматика — падежи с названиями островов: Saaremaal, Kihnus, Vormsilt.",
 "blocks": [
  vocab([
   ("püsielanik", "постоянный житель", "Talvel on saarel ainult sada püsielanikku."),
   ("mander", "материк", "Gümnaasiumi ajaks peavad noored mandrile kolima."),
   ("praam", "паром", "Praam sõidab suvel kolm korda päevas."),
   ("jäätee", "ледовая дорога", "Jäätee avatakse alles siis, kui jää on piisavalt paks."),
   ("ära lõigatud", "отрезан (от чего-то)", "Tormi ajal oli saar mitu päeva mandrist ära lõigatud."),
   ("varud", "запасы", "Igas majapidamises on varud vähemalt kaheks nädalaks."),
   ("rannaniit", "прибрежный луг", "Rannaniidul pesitsevad haruldased linnud."),
   ("pesitsusaeg", "время гнездования", "Pesitsusajal tuleb koerad rihma otsas hoida."),
   ("liitklass", "объединённый класс (ученики разных классов вместе)", "Väikeses koolis õpivad lapsed liitklassides."),
  ]),
  {"type": "listening", "minutes": 22, "title": "Raadiointervjuu: elu väikesel saarel", "plays": 2,
   "instruction_et": "Kuulake intervjuud kaks korda ja vastake küsimustele.",
   "instruction_ru": "Длинный текст (около 6 минут). Сначала 1–2 минуты на чтение вопросов. Во время первого прослушивания отмечайте ответы, во время второго — проверяйте. Вопросы идут в порядке текста; ключевые слова: praam, arst, kool, turistid, torm.",
   "transcript":
    "Saatejuht: Tere, head kuulajad! Eestis on üle kahe tuhande saare, kuid püsielanikke on neist vaid vähestel. Täna räägime saareelust. Stuudios on Mari Kask, kes kolis kuus aastat tagasi Tallinnast väikesele saarele, kus elab talvel umbes sada inimest. Tere tulemast!\n"
    "Mari: Tere! Aitäh kutsumast.\n"
    "Saatejuht: Alustame kõige lihtsamast küsimusest: miks te sinna kolisite?\n"
    "Mari: Ausalt öeldes juhuslikult. Käisime abikaasaga saarel mitu suve järjest puhkamas ja ühel sügisel nägime, et müüakse vana kalurimaja. Mõtlesime, et teeme sellest suvekodu. Siis kolis töö koju arvuti taha ja ühel hetkel saime aru, et linna me enam tagasi ei taha.\n"
    "Saatejuht: Millega te saarel tegelete?\n"
    "Mari: Mina töötan endiselt kaugtööl ühe Tallinna firma raamatupidajana. Abikaasa on kalur ja suviti peame väikest külalistemaja. Saarel on peaaegu kõigil mitu ametit. Meie naaber on näiteks samal ajal postiljon, vallavolikogu liige ja suvel ka giid.\n"
    "Saatejuht: Teie abikaasa on kalur. Kas kalapüügist saab saarel ära elada?\n"
    "Mari: Ainult sellest ei piisa. Kala hind on madal ja püügikvoodid on väikesed. Seepärast müüb abikaasa suvel suitsukala otse turistidele ja talvel parandab ta naabrite paate. Paljud kalurid teevad samamoodi: kalapüük on pigem elustiil kui suur äri.\n"
    "Saatejuht: Kuidas on lood ühendusega mandriga?\n"
    "Mari: Suvel sõidab praam kolm korda päevas ja kõik on lihtne. Talvel on keerulisem. Kui meri on jääs, ei saa praam sõita, aga vahel ei saa ka jääteed avada, sest jää ei ole piisavalt paks. Siis jääb üle ainult lennuk. Mõnel talvel oleme olnud nädal aega mandrist täiesti ära lõigatud. Seepärast on igas majapidamises sügavkülmik täis ja sahvris on varud vähemalt kaheks nädalaks.\n"
    "Saatejuht: Kas see ei tekita ärevust?\n"
    "Mari: Esimesel talvel tekitas küll. Nüüd ma lausa naudin seda. Kui praam ei käi, kaob kiirustamine. Inimesed käivad üksteisel külas, mängitakse kaarte ja aidatakse naabreid.\n"
    "Saatejuht: Millest saareelanikud kõige rohkem puudust tunnevad?\n"
    "Mari: Kõige suurem mure on teenused. Arst käib saarel kaks korda kuus, ülejäänud ajal tuleb hakkama saada perearsti nõuandetelefoni ja kohaliku õe abiga. Saarel on pood, kuid hinnad on kõrgemad kui mandril, sest kõik kaubad tuuakse praamiga. Paljud ostavad seepärast korraga suured kogused, kui mandrile asju ajama sõidavad.\n"
    "Saatejuht: Aga kool?\n"
    "Mari: Meil on põhikool, kus õpib praegu kaksteist last. Õpetajaid on viis ja igaüks õpetab mitut ainet. Tunnid on sageli liitklassides: näiteks teise ja kolmanda klassi lapsed õpivad koos. Vanemad olid alguses mures, kuid tulemused on head, sest õpetajal on aega iga lapse jaoks. Raskem on gümnaasiumi ajal, sest siis peavad noored mandrile elama minema. Paljud neist hiljem tagasi ei tule.\n"
    "Saatejuht: Kas saare rahvaarv siis väheneb?\n"
    "Mari: Pikka aega vähenes. Viimase kümne aastaga on aga meie saarele kolinud üheksa uut peret, enamasti noored inimesed, kes saavad töötada internetis. See on andnud kogukonnale uut hoogu. Taasavati lasteaiarühm ja külaseltsil on nüüd rohkem tegijaid kui kunagi varem.\n"
    "Saatejuht: Suvel tulevad saartele turistid. Kas see on pigem rõõm või mure?\n"
    "Mari: Mõlemat. Turistid toovad raha: ilma nendeta ei oleks meil poodi ega kohvikut. Samas ei saa väike saar vastu võtta piiramatut hulka inimesi. Kõige rohkem kannatab loodus. Rannaniidud tallatakse ära, lindude pesitsusajal lastakse koerad lahti ja mõni jätab prügi metsa alla, sest prügikaste on vähe. Seepärast oleme kogukonnaga koostanud lihtsad reeglid, mis on kirjas sadamas ja külalistemajades.\n"
    "Saatejuht: Kuidas mõjutab saari kliimamuutus?\n"
    "Mari: Seda on näha juba praegu. Talved on pehmemad ja jääd on vähem, mis tähendab küll rohkem praamisõite, kuid tormid on muutunud tugevamaks. Mõni aasta tagasi viis torm minema osa meie sadamakaist ja mõnes kohas on meri võtnud rannast mitu meetrit maad. Ka kalurid räägivad, et kalaliigid muutuvad: mõnda liiki on vähem, teisi on tulnud juurde.\n"
    "Saatejuht: Viimane küsimus. Mida soovitaksite inimesele, kes mõtleb saarele kolimisele?\n"
    "Mari: Elage kõigepealt saarel üks talv. Suvi on ilus kõigile, aga talv näitab, kas saareelu teile sobib. Ja tulge kogukonda, mitte ainult loodusesse. Saarel ei saa elada teistest eraldi, sest varem või hiljem vajate naabri abi.\n"
    "Saatejuht: Suur tänu, Mari Kask!\n"
    "Mari: Aitäh!",
   "tasks": [
    M("Kuidas jõudis Mari saarele elama?", ["Ta sai saarel uue töö.", "Suvekodust sai alaline kodu, kui töö kolis arvuti taha.", "Ta on saarel sündinud."], 1,
      "«Mõtlesime, et teeme sellest suvekodu. Siis kolis töö koju arvuti taha … linna me enam tagasi ei taha»."),
    M("Mis on Mari amet?", ["kalur", "raamatupidaja, kes töötab kaugtööl", "õpetaja"], 1,
      "«Mina töötan endiselt kaugtööl ühe Tallinna firma raamatupidajana». Kalur — её муж."),
    T("Saarel on enamikul inimestel ainult üks töö.", False,
      "«Saarel on peaaegu kõigil mitu ametit» — пример: сосед и почтальон, и депутат, и гид."),
    T("Mari abikaasa elab ainult kalapüügist.", False,
      "«Ainult sellest ei piisa … müüb abikaasa suvel suitsukala otse turistidele ja talvel parandab ta naabrite paate»."),
    M("Mis juhtub talvel, kui jää on liiga õhuke?", ["Praam sõidab tavapäraselt.", "Praam ei sõida ja jääteed ei avata, jääb ainult lennuk.", "Saarele saab autoga üle jää."], 1,
      "«ei saa praam sõita, aga vahel ei saa ka jääteed avada, sest jää ei ole piisavalt paks. Siis jääb üle ainult lennuk»."),
    M("Miks on majapidamistes suured toiduvarud?", ["Saarel ei ole poodi.", "Saar võib olla mitu päeva mandrist ära lõigatud.", "Toit on talvel odavam."], 1,
      "«oleme olnud nädal aega mandrist täiesti ära lõigatud. Seepärast on … varud vähemalt kaheks nädalaks»."),
    M("Kuidas suhtub Mari praegu talvisesse eraldatusse?", ["Ta kardab seda.", "Ta naudib seda.", "Ta sõidab talveks linna."], 1,
      "«Esimesel talvel tekitas küll [ärevust]. Nüüd ma lausa naudin seda»."),
    M("Kui sageli käib saarel arst?", ["iga päev", "kaks korda kuus", "kord aastas"], 1,
      "«Arst käib saarel kaks korda kuus»."),
    M("Miks on saare poes hinnad kõrgemad?", ["Pood on eraomanduses.", "Kaubad tuuakse praamiga.", "Turistid maksavad rohkem."], 1,
      "«hinnad on kõrgemad kui mandril, sest kõik kaubad tuuakse praamiga»."),
    T("Saare koolis õpivad eri klasside lapsed mõnikord koos.", True,
      "«Tunnid on sageli liitklassides: näiteks teise ja kolmanda klassi lapsed õpivad koos»."),
    M("Mis probleem on seotud gümnaasiumiga?", ["Gümnaasium on saarel liiga väike.", "Noored peavad mandrile minema ja paljud ei tule tagasi.", "Gümnaasiumis ei ole õpetajaid."], 1,
      "«peavad noored mandrile elama minema. Paljud neist hiljem tagasi ei tule»."),
    M("Mis on viimase kümne aasta jooksul muutunud?", ["Saarele on kolinud üheksa uut peret.", "Kool on suletud.", "Rahvaarv on kahanenud poole võrra."], 0,
      "«Viimase kümne aastaga on aga meie saarele kolinud üheksa uut peret»."),
    M("Mis kannatab Mari sõnul turistide tõttu kõige rohkem?", ["kohalike rahakott", "loodus", "praamiliiklus"], 1,
      "«Kõige rohkem kannatab loodus» — вытоптанные луга, собаки без поводка, мусор."),
    M("Kuidas on kliimamuutus saart mõjutanud?", ["Talved on külmemad ja jää paksem.", "Tormid on tugevamad ja meri võtab rannast maad.", "Kala on rohkem kui kunagi varem."], 1,
      "«tormid on muutunud tugevamaks … meri võtnud rannast mitu meetrit maad». Зимы, наоборот, мягче."),
    M("Mida soovitab Mari saarele kolida tahtjale?", ["osta kõigepealt paat", "elada enne üks talv saarel", "kolida ainult suveks"], 1,
      "«Elage kõigepealt saarel üks talv … talv näitab, kas saareelu teile sobib»."),
   ]},
  grammar("Saared ja kohakäänded: Saaremaal, Kihnus, Vormsilt",
   "У островов разные падежи — их, как и у городов, надо запомнить. "
   "Внешние падежи (-l, -le, -lt): saar → saarel, saarele, saarelt; Saaremaa → Saaremaal, Hiiumaa → Hiiumaale, Vormsi → Vormsil, Naissaar → Naissaarel, Prangli → Pranglilt. "
   "Внутренние падежи (-s, -sse, -st): Kihnu → Kihnus, Muhu → Muhus, Ruhnu → Ruhnust. Ср. mander → mandril, mandrile.", [
   G("Suvel elame vanaema juures ___.", ["Saaremaal"], "Saaremaa (как и Hiiumaa) — внешние падежи: где? → Saaremaal.", "Saaremaa"),
   G("Praam ___ väljub Rohukülast.", ["Hiiumaale"], "Куда? Hiiumaa → Hiiumaale.", "Hiiumaa"),
   M("Kas oled kunagi ___ käinud?", ["Kihnus", "Kihnul", "Kihnusse"], 0,
     "Kihnu — внутренние падежи: где? → Kihnus (käima kus? — где)."),
   M("Minu vanaisa on pärit ___.", ["Vormsilt", "Vormsist", "Vormsile"], 0,
     "Vormsi — внешние падежи: откуда? → Vormsilt."),
   G("Nad kolisid linnast väikesele ___.", ["saarele"], "Куда? saar → saarele (внешний падеж, как и в тексте: «kolis … väikesele saarele»).", "saar"),
  ], minutes=6),
  review("Итог урока. Главное из интервью: на остров переехали случайно; зимой паром не ходит, поэтому большие запасы; врач два раза в месяц, цены выше; в школе объединённые классы; приезжают молодые семьи; туристы приносят деньги, но страдает природа; штормы стали сильнее. Совет — сначала прожить на острове одну зиму. "
         "В длинном тексте вопросы часто проверяют контраст «раньше / теперь»: Esimesel talvel … Nüüd …; Pikka aega vähenes … Viimase kümne aastaga …. "
         "Острова: Saaremaal, Hiiumaale, Vormsilt, saarele — но Kihnus, Muhus, Ruhnust."),
 ]})

# ---------------------------------------------------------------- d042 tehisintellekt (мини-пробный экзамен)
L.append({
 "id": "d042", "day": 42, "version": 1, "skill": "proovieksam",
 "title": "Väike proovieksam: tehisintellekt", "title_ru": "Мини-пробный экзамен: искусственный интеллект", "topic": "tehisintellekt",
 "goal_ru": "Письмо, аудирование и чтение в сжатом виде по таймеру, тема — искусственный интеллект на работе и в школе. Итог шестой недели и повторение грамматики недели.",
 "blocks": [
  {"type": "intro", "minutes": 1, "title": "Reeglid",
   "text": "Работайте без словаря и подсказок, как на экзамене. Не открывайте расшифровку и образцы до конца урока. Порядок частей как на настоящем экзамене: письмо → аудирование → чтение. Аудиотекст звучит только один раз."},
  vocab([
   ("tehisintellekt", "искусственный интеллект", "Tehisintellekt aitab tõlkida ja kokkuvõtteid teha."),
   ("keelemudel", "языковая модель", "Keelemudelid oskavad eesti keelt üha paremini."),
   ("andmekaitse", "защита данных", "Andmekaitse reeglid kehtivad ka uutele tööriistadele."),
   ("automatiseerima", "автоматизировать", "Firma automatiseeris arvete sisestamise."),
   ("usaldusväärne", "надёжный, заслуживающий доверия", "Kas masina antud vastus on usaldusväärne?"),
   ("süvavõltsing", "дипфейк", "Valimiste eel levis sotsiaalmeedias süvavõltsingu video."),
   ("spikerdama", "списывать (на экзамене)", "Kes spikerdab, see petab eelkõige iseennast."),
  ], minutes=4),
  {"type": "writing", "minutes": 11, "title": "1. Kirjutamine (lühike)",
   "prompt_et": "Teie lapse kool kavatseb lubada tehisintellekti kasutamist kodutöödes. Kirjutage klassijuhataja Tiinale lühike kiri:\n• kirjutage, mida te sellest plaanist arvate;\n• nimetage üks mure;\n• küsige, kuidas kool kontrollib, et lapsed õpivad ise.",
   "words": {"min": 60, "max": 90},
   "checklist": ["Обращение: Tere, Tiina! / Lugupeetud Tiina", "Ваше мнение о плане (Minu arvates …)", "Одна конкретная тревога (Mind teeb murelikuks …)", "Вопрос о проверке (Kuidas kool kontrollib, et …?)", "Прощание и подпись"],
   "phrases": ["Lugesin kooli kirjast, et …", "Minu arvates on see …", "Mind teeb murelikuks see, et …", "Kas oskaksite öelda, kuidas …?", "Lugupidamisega"],
   "model": "Tere, Tiina!\n\nLugesin kooli kirjast, et lapsed tohivad edaspidi kodutöödes tehisintellekti kasutada. Minu arvates on see mõistlik, sest neid tööriistu tuleb niikuinii õppida targalt kasutama.\n\nMind teeb siiski murelikuks see, et laps võib lasta masinal kogu töö ära teha ega õpi ise kirjutama.\n\nKas oskaksite öelda, kuidas kool kontrollib, et lapsed mõtlevad ja kirjutavad ka ise?\n\nLugupidamisega\nAnna Kivi"},
  {"type": "listening", "minutes": 7, "title": "2. Kuulamine", "plays": 1,
   "instruction_ru": "Как первое задание на экзамене — текст звучит только ОДИН раз. Сначала прочитайте вопросы (1 минута).",
   "transcript":
    "Tere! Saates «Tööelu» räägime täna tehisintellektist. Ühe värske küsitluse järgi kasutab juba iga kolmas töötaja oma töös vähemalt kord nädalas mõnda tehisintellekti tööriista. Kõige sagedamini aitab see kirjutada e-kirju, tõlkida tekste ja teha koosolekutest kokkuvõtteid.\n"
    "Tööandjad näevad selles võimalust aega kokku hoida. Ühe Tartu raamatupidamisbüroo juht rääkis, et arvete sisestamine, mis varem võttis terve päeva, võtab nüüd tunni. Töötajaid ta selle tõttu koondanud ei ole: vabanenud aeg kulub klientide nõustamisele.\n"
    "Samas tekitab uus tehnoloogia ka küsimusi. Andmekaitse eksperdid hoiatavad, et paljud töötajad sisestavad tasuta tööriistadesse konfidentsiaalseid andmeid, näiteks klientide nimesid ja lepinguid, mõtlemata sellele, kuhu need andmed jõuavad. Seepärast soovitavad nad ettevõtetel kehtestada selged reeglid.\n"
    "Teine mure puudutab vigu. Tehisintellekt kirjutab enesekindlalt ka siis, kui fakt on vale. Eksperdi sõnul peab iga olulist teksti enne saatmist inimene üle kontrollima. «Tehisintellekt on hea praktikant, aga halb ülemus,» ütles ta.\n"
    "Eesti keele seisukohalt on hea uudis see, et keelemudelid oskavad eesti keelt üha paremini. Keeleteadlased rõhutavad siiski, et selleks peavad olemas olema head eestikeelsed tekstid, mille põhjal mudeleid õpetada.",
   "tasks": [
    M("Milleks kasutatakse tööl tehisintellekti kõige sagedamini?", ["e-kirjade kirjutamiseks, tõlkimiseks ja kokkuvõteteks", "raamatupidamiseks ja maksudeks", "uute töötajate valimiseks"], 0,
      "«Kõige sagedamini aitab see kirjutada e-kirju, tõlkida tekste ja teha koosolekutest kokkuvõtteid»."),
    M("Mis muutus Tartu raamatupidamisbüroos?", ["Büroo koondas pooled töötajad.", "Arvete sisestamine võtab nüüd tunni, mitte terve päeva.", "Büroo lõpetas klientide nõustamise."], 1,
      "«arvete sisestamine, mis varem võttis terve päeva, võtab nüüd tunni»."),
    T("Büroo juht koondas tehisintellekti tõttu töötajaid.", False,
      "«Töötajaid ta selle tõttu koondanud ei ole: vabanenud aeg kulub klientide nõustamisele»."),
    M("Mille eest hoiatavad andmekaitse eksperdid?", ["et tööriistad on liiga kallid", "et töötajad sisestavad tasuta tööriistadesse konfidentsiaalseid andmeid", "et tööriistad ei oska eesti keelt"], 1,
      "«sisestavad tasuta tööriistadesse konfidentsiaalseid andmeid … mõtlemata sellele, kuhu need andmed jõuavad»."),
    M("Mida tähendab ütlus «hea praktikant, aga halb ülemus»?", ["Tehisintellekt võib aidata, kuid kontroll ja otsused peavad jääma inimesele.", "Tehisintellekt sobib ainult praktikantidele.", "Ülemused ei oska tehisintellekti kasutada."], 0,
      "Перед этим: «iga olulist teksti peab enne saatmist inimene üle kontrollima» — помогать может, но решать должен человек."),
    M("Mida on keeleteadlaste sõnul vaja, et keelemudelid oskaksid eesti keelt?", ["rohkem raha", "häid eestikeelseid tekste", "uusi seadusi"], 1,
      "«peavad olemas olema head eestikeelsed tekstid, mille põhjal mudeleid õpetada»."),
   ]},
  {"type": "reading", "minutes": 10, "title": "3. Lugemine",
   "instruction_ru": "Прочитайте текст и ответьте на вопросы. Время — 10 минут.",
   "text": "Kes kirjutas selle kirjandi?\n\n"
    "Kui keelemudelid muutusid kõigile kättesaadavaks, olid paljud õpetajad ehmunud. Kodus kirjutatud kirjandid hakkasid järsku üksteist meenutama: sujuv keel ja korrektsed laused, kuid vähe isiklikke mõtteid. Ühe Tallinna gümnaasiumi eesti keele õpetaja Kadri Laan meenutab, et esimese hooga tahtis ta kodused kirjandid üldse ära keelata.\n\n"
    "Praeguseks on ta meelt muutnud. «Keelata on mõttetu, sest õpilased kasutavad neid tööriistu niikuinii. Palju kasulikum on õpetada, kuidas neid targalt kasutada,» ütleb ta. Laane tundides tohib tehisintellekti kasutada mõtete kogumiseks ja oma teksti kontrollimiseks, kuid mitte terve teksti kirjutamiseks. Iga õpilane peab lisama lühikese märkuse, milleks ta tööriista kasutas.\n\n"
    "Kõige olulisemaks peab Laan aga seda, et suurem osa kirjutamisest toimub nüüd klassis. «Kui õpilane kirjutab tunnis käsitsi, näen ma tema tegelikku oskust. Kodus võib ta seda teksti parandada ja edasi arendada.»\n\n"
    "Õpilaste arvamused on erinevad. Mõni tunnistab, et kasutas alguses masinat ka siis, kui see oli keelatud, sest kartis halba hinnet. Teised leiavad, et masina kirjutatud tekst on igav, ja eelistavad ise kirjutada. Laan usub, et kirjutamisoskus jääb ka tulevikus vajalikuks: «Kes oskab ise mõelda ja kirjutada, see oskab ka masina tööd hinnata.»",
   "tasks": [
    M("Mida märkasid õpetajad, kui keelemudelid levisid?", ["Kirjandid muutusid lühemaks.", "Kirjandid hakkasid üksteist meenutama ja isiklikke mõtteid oli vähe.", "Õpilased lõpetasid kodutööde tegemise."], 1,
      "«hakkasid järsku üksteist meenutama: sujuv keel ja korrektsed laused, kuid vähe isiklikke mõtteid»."),
    M("Mida tahtis Kadri Laan alguses teha?", ["kodused kirjandid ära keelata", "osta kooli uued arvutid", "lubada masinat kõigis töödes"], 0,
      "«esimese hooga tahtis ta kodused kirjandid üldse ära keelata» — esimese hooga = сгоряча, сначала."),
    M("Milleks tohib Laane tundides tehisintellekti kasutada?", ["terve kirjandi kirjutamiseks", "mõtete kogumiseks ja oma teksti kontrollimiseks", "kontrolltöödes"], 1,
      "«tohib … kasutada mõtete kogumiseks ja oma teksti kontrollimiseks, kuid mitte terve teksti kirjutamiseks»."),
    T("Õpilased ei pea kirjutama, milleks nad tööriista kasutasid.", False,
      "«Iga õpilane peab lisama lühikese märkuse, milleks ta tööriista kasutas»."),
    M("Miks kirjutatakse nüüd suurem osa tekstist klassis?", ["Klassis on rohkem aega.", "Nii näeb õpetaja õpilase tegelikku oskust.", "Kodus ei ole arvutit."], 1,
      "«Kui õpilane kirjutab tunnis käsitsi, näen ma tema tegelikku oskust»."),
   ]},
  grammar("Kordamine: 6. nädala grammatika",
   "Повторение тем недели: формы ma-инфинитива, безличное прошедшее, суффиксы прилагательных, peaks/tuleks, краткий иллатив, падежи островов.", [
   G("Õpilased on praegu raamatukogus kirjandit ___.", ["kirjutamas"], "Где / в процессе → -mas: on kirjutamas.", "kirjutama"),
   G("Eelmisel aastal ___ koolis tehisintellekti kasutamiseks uued reeglid.", ["kehtestati"], "Безличное прошедшее: kehtestatud → kehtestati.", "kehtestama"),
   G("Õpetaja arvates on keelamine ___.", ["mõttetu"], "Без смысла → -tu: mõte → mõttetu (это слово есть в тексте).", "mõte"),
   M("Iga olulist teksti ___ enne saatmist üle kontrollida.", ["tuleks", "peaks", "pidi"], 0,
     "После пропуска da-инфинитив kontrollida → tuleks. С peaks было бы kontrollima."),
   G("Pärast tundi läksid õpilased ___.", ["raamatukokku", "raamatukogusse"], "Краткий иллатив: raamatukogu → raamatukokku (также raamatukogusse).", "raamatukogu"),
   M("Kooliekskursioon sõitis sel aastal ___.", ["Hiiumaale", "Hiiumaasse", "Hiiumaal"], 0,
     "Hiiumaa — внешние падежи: куда? → Hiiumaale."),
  ], minutes=4),
  review("Теперь откройте образцы и расшифровку. Проходной балл экзамена — 60% от общей суммы, и ни одна часть не может быть 0. "
         "Отметьте, в какой части результат ниже 60%: в следующем круге уделите ей больше внимания. "
         "Шестая неделя пройдена: волонтёрство, старение и уход, психическое здоровье, животные, музыка и традиции, море и острова, искусственный интеллект. Новые уроки приходят автоматически с обновлениями базы.",
         title="Tulemus"),
 ]})
