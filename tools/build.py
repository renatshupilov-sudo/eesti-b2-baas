import json, hashlib, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from jsonschema import Draft202012Validator
from lessons_01_07 import L as A
from lessons_08_14 import L as B
from lessons_15_21 import L as W3
from lessons_22_28 import L as W4
from lessons_29_35 import L as W5
from lessons_36_42 import L as W6
from lessons_43_49 import L as W7
ROOT = sys.argv[1]
C = os.path.join(ROOT, "content")
lessons = A + B + W3 + W4 + W5 + W6 + W7
from extras import EXPLAIN, GRAMMAR, ADVICE, REPLACE_MAIN, D014_INTRO
from extras2 import VOCAB, PHRASE_TASKS, D001_GRAMMAR, JUPITER
from extras3 import SHORT, D007
for l in lessons:
    if l["id"] == "d007":
        for k in ("title", "title_ru", "topic", "goal_ru"): l[k] = D007[k]
        for i, b in enumerate(l["blocks"]):
            if b["type"] == "listening": l["blocks"][i] = dict(D007["listening"], _new=True)
            if b["type"] == "vocab": b["items"] = [{"et": a, "ru": r, "example": e} for a, r, e in D007["vocab"]]
    if l["id"] in SHORT:
        di = next((i for i, b in enumerate(l["blocks"]) if b["type"] == "dictation"), None)
        if di is not None: l["blocks"][di] = dict(SHORT[l["id"]], _new=True)
        else:
            vi = next(i for i, b in enumerate(l["blocks"]) if b["type"] == "vocab")
            l["blocks"].insert(vi + 1, dict(SHORT[l["id"]], _new=True))
GRAMMAR["d001"] = D001_GRAMMAR
for l in lessons:
    for b in l["blocks"]:
        if b["type"] == "vocab" and l["id"] in VOCAB and l["id"] != "d007":
            b["items"] = [dict(x) for x in VOCAB[l["id"]]]
            b["instruction_ru"] = "Нажмите на слово, чтобы услышать его. Перевод скрыт: нажмите на него, чтобы открыть или снова скрыть."
        if b["type"] == "phrases" and l["id"] in PHRASE_TASKS:
            b["instruction_ru"], b["tasks"] = PHRASE_TASKS[l["id"]][0], PHRASE_TASKS[l["id"]][1]
    if any(b["type"] == "listening" for b in l["blocks"]) and l["skill"] == "kuulamine":
        ri = next((i for i, b in enumerate(l["blocks"]) if b["type"] == "review"), len(l["blocks"]))
        l["blocks"].insert(ri, dict(JUPITER))
SONAVEEB = "https://sonaveeb.ee/search/unif/dlall/dsall/{word}/1"
import re, urllib.parse
for l in lessons:
    if l["id"] in REPLACE_MAIN:
        r = REPLACE_MAIN[l["id"]]
        for k in ("skill","title","title_ru","goal_ru"): l[k] = r[k]
        l["version"] = 2
        i = next(i for i,b in enumerate(l["blocks"]) if b["type"]=="speaking")
        l["blocks"][i] = r["block"]
    elif any(b["type"]=="speaking" for b in l["blocks"]):
        l["blocks"] = [b for b in l["blocks"] if b["type"]!="speaking"]
        l["version"] = 2
    if l["id"]=="d014":
        l["blocks"][0]["text"] = D014_INTRO
        l["goal_ru"] = "Письмо, аудирование и чтение в сжатом виде, строго по таймеру. Итог двух недель."
    if l["id"]=="d001":
        for b in l["blocks"]:
            if b["type"]=="phrases": b["instruction_ru"] = "Эти связки нужны в письме. Напишите 2–3 предложения о своей работе, используя минимум три связки."
    if l["day"] <= 14: l["version"] = 5  # 2026.11.26-2: ссылки на словарь во всех уроках
    for b in l["blocks"]:
        if b["type"]=="vocab":
            for it in b["items"]:
                w = re.sub(r"\s*\(.*?\)", "", it["et"]).strip()
                it["dict"] = SONAVEEB.format(word=urllib.parse.quote(w))
MODULE = {"vocab":"sonavara","phrases":"sonavara","listening":"kuulamine","dictation":"kuulamine","grammar":"grammatika","writing":"kirjutamine","reading":"lugemine","speaking":"raakimine"}
for l in lessons:
    types=[b["type"] for b in l["blocks"]]
    ri = types.index("review") if "review" in types else len(types)
    if "grammar" not in types:
        l["blocks"].insert(ri, GRAMMAR[l["id"]])
    if "listening" not in types and "dictation" not in types:
        vb = next(b for b in l["blocks"] if b["type"]=="vocab")
        sents=[i["example"] for i in vb["items"] if i.get("example") and len(i["example"].split())>=3][:3]
        l["blocks"].insert(types.index("vocab")+1, {"type":"dictation","minutes":4,"title":"Kuula ja kirjuta",
          "instruction_ru":"Аудио-диктант с новыми словами: нажмите ▶, послушайте предложение и запишите его. Знаки препинания не проверяются.",
          "items":[{"audio":x,"answer":[x]} for x in sents]})
    i=0
    for b in l["blocks"]:
        if b["type"] in MODULE: b["module"]=MODULE[b["type"]]
        if b["type"] in ADVICE: b["advice_ru"]=ADVICE[b["type"]]
        if b.get("title")=="Kuula ja kirjuta": b["advice_ru"]="Сравните свой вариант с правильным: чаще всего теряются долгие гласные и двойные согласные (kokkuhoid, lubab, töötada). Прослушайте ещё раз и перепишите предложение без ошибок."
        new = b.pop("_new", False)
        for t in b.get("tasks",[]):
            if new: continue
            k=f"{l['id']}:{i}"
            if "explain_ru" not in t: t["explain_ru"]=EXPLAIN[k]
            i+=1
    # уложиться в 40 минут: урезаем самый длинный блок
    while sum(b["minutes"] for b in l["blocks"] if not b.get("optional"))>40:
        max(l["blocks"], key=lambda b:b["minutes"])["minutes"]-=1
ls = json.load(open(os.path.join(C, "schema/lesson.schema.json")))
ms = json.load(open(os.path.join(C, "schema/manifest.schema.json")))
v = Draft202012Validator(ls)
errs = 0
for l in lessons:
    for b in l["blocks"]:
        if b["type"] in ("grammar",) and "instruction_ru" not in b:
            b["instruction_ru"] = "Короткое напоминание правила — сразу переходите к упражнениям."
        for t in b.get("tasks", []):
            if t["kind"] == "mc": assert 0 <= t["answer"] < len(t["options"]), (l["id"], t["q"])
    mins = sum(b["minutes"] for b in l["blocks"] if not b.get("optional"))
    l["minutes"] = mins; print(l["id"], mins) if not 30 <= mins <= 42 else None
    for e in v.iter_errors(l):
        errs += 1; print(l["id"], list(e.path), e.message)
from audio_plan import attach
for l in lessons:
    attach(l)
os.makedirs(os.path.join(C, "lessons"), exist_ok=True)
entries = []
for l in lessons:
    data = json.dumps(l, ensure_ascii=False, indent=1).encode()
    fn = f"lessons/{l['id']}.json"
    open(os.path.join(C, fn), "wb").write(data)
    entries.append({k: l[k] for k in ("id","day","version","skill","title","title_ru","topic","minutes")} | {"file": fn, "sha256": hashlib.sha256(data).hexdigest()})
manifest = {
 "schemaVersion": "1.0",
 "contentVersion": "2026.12.27-1",
 "updatedAt": "2026-12-27",
 "language": "et", "level": "B2", "cycleDays": len(lessons),
 "dictionary": {"name": "EKI Sõnaveeb", "urlTemplate": SONAVEEB},
 "changelog": [{"version": "2026.12.27-1", "date": "2026-12-27", "ru": "Неделя 7: семь новых уроков (дни 43–49) — Евросоюз, архитектура и городская среда (рассуждение), кино и театр (интервью), погода и стихийные явления, праздники и обычаи (письмо другу), книги и чтение (соотнесение абзацев A–E), космос. Длинное радиоинтервью с синоптиком (около 6 минут), мини-пробный экзамен в день 49. В план тем добавлены новые темы на следующие недели."},{"version": "2026.12.20-1", "date": "2026-12-20", "ru": "Неделя 6: семь новых уроков (дни 36–42) — волонтёрство и гражданское общество, старение и социальная помощь (официальное письмо в волость), психическое здоровье (радиопередача), благополучие животных (рассуждение), музыка и народные традиции (соотнесение абзацев A–E), море и острова, искусственный интеллект. Длинное радиоинтервью «Elu saarel» (около 6 минут), мини-пробный экзамен в день 42. В план тем добавлены новые темы на следующие недели."},{"version": "2026.12.13-1", "date": "2026-12-13", "ru": "Неделя 5: семь новых уроков (дни 29–35) — энергетика, право и суд (примирение), еда и сельское хозяйство, жизнь в деревне, цифровое государство (официальное письмо о сбое e-услуги), искусство (настенные росписи), рынок труда и миграция. Длинное радиоинтервью «Kust tuleb meie elekter homme?» (около 6 минут), чтение с соотнесением абзацев A–E, мини-пробный экзамен в день 35. В план тем добавлены новые темы на следующие недели."},{"version": "2026.12.06-1", "date": "2026-12-06", "ru": "Неделя 4: семь новых уроков (дни 22–28) — природа (крупные хищники), экология (Балтийское море), наука и данные о здоровье, культура и история (мызные школы), деньги и рассрочка, спорт (беговой бум), язык и многоязычие. Длинное радиоинтервью «Hunt, karu ja ilves meie kõrval» (около 6 минут), неофициальное письмо другу, мини-пробный экзамен в день 28. В план тем добавлены новые темы на следующие недели."},{"version": "2026.11.29-1", "date": "2026-11-29", "ru": "Неделя 3: семь новых уроков (дни 15–21) — экономика, политика и государство, СМИ, общество, безопасность и оборона, семья и демография, путешествия. Длинное радиоинтервью «Kuidas sünnib seadus?» (около 6 минут), короткие диалоги в каждом уроке, мини-пробный экзамен в день 21."},{"version": "2026.11.26-5", "date": "2026-11-26", "ru": "Вместо диктантов из отдельных предложений — короткие диалоги с вопросами. Урок 7: длинная лекция «Eesti mets» (около 5–6 минут). Выбор мужского или женского голоса, речь по умолчанию медленнее на 20%."},{"version": "2026.11.26-4", "date": "2026-11-26", "ru": "Слова заменены на лексику уровня B2. Связки и фразы проверяются автоматически. В уроке 1 вместо порядка слов — словообразование. Итог урока с советом. Ссылки на живое аудирование ERR Jupiter. План тем."},{"version": "2026.11.26-3", "date": "2026-11-26", "ru": "Настоящая эстонская озвучка (TartuNLP Neurokõne) для аудирования, диктантов и слов вместо голоса телефона."},{"version": "2026.11.26-2", "date": "2026-11-26", "ru": "Убрана устная часть. Уроки 4 и 9 заменены на аудирование и чтение. К словам добавлены ссылки на словарь EKI (Sõnaveeb)."},{"version": "2026.11.26-1", "date": "2026-11-26", "ru": "Первая версия: 14 уроков (2 недели), все 4 части экзамена + грамматика и мини-пробный экзамен."}],
 "exam": {
  "parts": [
   {"skill": "kirjutamine", "name": "Kirjutamine", "minutes": "80", "points": 25, "format_ru": "2 текста: письмо (около 140 слов) и рассуждение/мнение (около 180 слов)."},
   {"skill": "kuulamine", "name": "Kuulamine", "minutes": "35–40", "points": 25, "format_ru": "4 задания: выбор ответа, верно/неверно, заполнение пропусков. Первый текст звучит один раз, остальные — дважды."},
   {"skill": "lugemine", "name": "Lugemine", "minutes": "70", "points": 25, "format_ru": "4 задания: выбор ответа, соотнесение утверждений с абзацами, пропуски слов или предложений."},
   {"skill": "raakimine", "name": "Rääkimine", "minutes": "≈20", "points": 25, "format_ru": "После письменной части. Знакомство, выступление/монолог по теме и обсуждение с партнёром. Ответ записывается."}
  ],
  "passRule_ru": "Сдано, если набрано не меньше 60% от максимума (60 из 100) и ни одна часть не оценена в 0 баллов. При результате ниже 45% пересдача не раньше чем через 6 месяцев.",
  "rules_ru": ["Письменная часть: 3 ч 5 мин, порядок — письмо, аудирование, чтение.", "Устная часть начинается через 15–20 минут после письменной.", "Нельзя: словари, телефоны, смарт-часы. Пишут синей или чёрной ручкой.", "Документ: ID-карта, паспорт или вид на жительство (права не подходят)."],
  "sources": [
   {"title": "Harno: Teabeleht eesti keele tasemeeksami sooritajale 2024", "url": "https://harno.ee/sites/default/files/documents/2024-01/Teabeleht%20tasemeeksami%20sooritajale%202024_korras%20printimiseks.pdf"},
   {"title": "Harno EIS: avalikud ülesanded (официальные тренировочные задания)", "url": "https://eis.harno.ee/publicitems"},
   {"title": "Superprof: Eesti keele B2 eksam — ülesehitus ja hindamine", "url": "https://www.superprof.ee/blog/b2-keeleeksami-juhend/"}
  ]
 },
 "lessons": entries
}
mods=[("sonavara","Sõnavara","Новые слова и фразы"),("kuulamine","Kuulamine","Аудирование"),("grammatika","Grammatika","Грамматика"),("lugemine","Lugemine","Чтение"),("kirjutamine","Kirjutamine","Письмо")]
manifest["modules"]=[{"id":m,"name":n,"name_ru":r,"items":[{"lesson":l["id"],"block":bi,"title":b["title"],"topic":l["topic"],"minutes":b["minutes"]} for l in lessons for bi,b in enumerate(l["blocks"]) if b.get("module")==m]} for m,n,r in mods]
manifest["lessonPlan_ru"]="Каждый урок дня (30–40 мин) содержит: новые слова, аудирование или аудио-диктант, основное задание в формате экзамена, мини-грамматику и самопроверку. Те же упражнения доступны отдельно по модулям."
for e in Draft202012Validator(ms).iter_errors(manifest):
    errs += 1; print("manifest", list(e.path), e.message)
manifest["topicPlan"] = [
 {"topic": "loodus", "ru": "природа", "status": "done", "lessons": ["d007", "d022"]},
 {"topic": "majandus", "ru": "экономика", "status": "done", "lessons": ["d015"]},
 {"topic": "keskkond ja kliima", "ru": "экология и климат", "status": "done", "lessons": ["d006", "d023"]},
 {"topic": "poliitika ja riik", "ru": "политика и государство", "status": "done", "lessons": ["d016"]},
 {"topic": "ühiskond", "ru": "общество", "status": "done", "lessons": ["d018"]},
 {"topic": "teadus ja tehnoloogia", "ru": "наука и технологии", "status": "done", "lessons": ["d011", "d024"]},
 {"topic": "töö ja karjäär", "ru": "работа и карьера", "status": "done", "lessons": ["d001"]},
 {"topic": "haridus", "ru": "образование", "status": "done", "lessons": ["d004", "d008"]},
 {"topic": "tervis", "ru": "здоровье", "status": "done", "lessons": ["d005"]},
 {"topic": "linn, transport, eluase", "ru": "город, транспорт, жильё", "status": "done", "lessons": ["d002", "d009", "d013"]},
 {"topic": "kultuur ja ajalugu", "ru": "культура и история", "status": "done", "lessons": ["d010", "d025"]},
 {"topic": "tarbimine ja raha", "ru": "потребление и деньги", "status": "done", "lessons": ["d003", "d026"]},
 {"topic": "meedia", "ru": "СМИ", "status": "done", "lessons": ["d017"]},
 {"topic": "turvalisus ja riigikaitse", "ru": "безопасность и оборона", "status": "done", "lessons": ["d019"]},
 {"topic": "perekond ja demograafia", "ru": "семья и демография", "status": "done", "lessons": ["d020"]},
 {"topic": "reisimine ja turism", "ru": "путешествия и туризм", "status": "done", "lessons": ["d021"]},
 {"topic": "sport ja liikumine", "ru": "спорт и движение", "status": "done", "lessons": ["d027"]},
 {"topic": "keel ja identiteet", "ru": "язык и идентичность", "status": "done", "lessons": ["d028"]},
 {"topic": "õigus ja kohus", "ru": "право и суд", "status": "done", "lessons": ["d030"]},
 {"topic": "energeetika", "ru": "энергетика", "status": "done", "lessons": ["d029"]},
 {"topic": "toit ja põllumajandus", "ru": "еда и сельское хозяйство", "status": "done", "lessons": ["d031"]},
 {"topic": "maaelu ja regioonid", "ru": "сельская жизнь и регионы", "status": "done", "lessons": ["d032"]},
 {"topic": "kunst ja looming", "ru": "искусство и творчество", "status": "done", "lessons": ["d034"]},
 {"topic": "tööturg ja ränne", "ru": "рынок труда и миграция", "status": "done", "lessons": ["d035"]},
 {"topic": "digiriik", "ru": "цифровое государство", "status": "done", "lessons": ["d033"]},
 {"topic": "vabatahtlikkus ja kodanikuühiskond", "ru": "волонтёрство и гражданское общество", "status": "done", "lessons": ["d036"]},
 {"topic": "vananemine ja hoolekanne", "ru": "старение и социальная помощь", "status": "done", "lessons": ["d037"]},
 {"topic": "vaimne tervis", "ru": "психическое здоровье", "status": "done", "lessons": ["d038"]},
 {"topic": "loomade heaolu", "ru": "благополучие животных", "status": "done", "lessons": ["d039"]},
 {"topic": "muusika ja pärimus", "ru": "музыка и народные традиции", "status": "done", "lessons": ["d040"]},
 {"topic": "meri ja saared", "ru": "море и острова", "status": "done", "lessons": ["d041"]},
 {"topic": "tehisintellekt", "ru": "искусственный интеллект", "status": "done", "lessons": ["d042"]},
 {"topic": "Euroopa Liit ja rahvusvaheline koostöö", "ru": "Евросоюз и международное сотрудничество", "status": "done", "lessons": ["d043"]},
 {"topic": "arhitektuur ja linnaruum", "ru": "архитектура и городское пространство", "status": "done", "lessons": ["d044"]},
 {"topic": "film ja teater", "ru": "кино и театр", "status": "done", "lessons": ["d045"]},
 {"topic": "ilm ja ilmastikuohud", "ru": "погода и стихийные явления", "status": "done", "lessons": ["d046"]},
 {"topic": "pühad ja kombed", "ru": "праздники и обычаи", "status": "done", "lessons": ["d047"]},
 {"topic": "raamatud ja lugemine", "ru": "книги и чтение", "status": "done", "lessons": ["d048"]},
 {"topic": "kosmos ja tulevikutehnoloogia", "ru": "космос и технологии будущего", "status": "done", "lessons": ["d049"]},
 {"topic": "ettevõtlus ja idufirmad", "ru": "предпринимательство и стартапы", "status": "planned", "lessons": []},
 {"topic": "mood ja tekstiil", "ru": "мода и текстиль", "status": "planned", "lessons": []},
 {"topic": "sõltuvused ja noored", "ru": "зависимости и молодёжь", "status": "planned", "lessons": []},
 {"topic": "aiandus ja linnaaiad", "ru": "садоводство и городские огороды", "status": "planned", "lessons": []},
 {"topic": "mälu ja muuseumid", "ru": "память и музеи", "status": "planned", "lessons": []},
 {"topic": "suhtlemine ja konfliktid", "ru": "общение и конфликты", "status": "planned", "lessons": []},
 {"topic": "liiklus ja ohutus", "ru": "дорожное движение и безопасность", "status": "planned", "lessons": []}
]
json.dump(manifest, open(os.path.join(C, "manifest.json"), "w"), ensure_ascii=False, indent=1)
print("lessons", len(lessons), "errors", errs)
from collections import Counter
print(Counter(l["skill"] for l in lessons), sum(len(b.get("tasks",[]))+len(b.get("items",[])) for l in lessons for b in l["blocks"]), "items/tasks")
