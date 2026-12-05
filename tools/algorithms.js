#!/usr/bin/env node
// Версия АЛГОРИТМА прогноза для мониторинга — чтобы статистика оставалась сопоставимой при обновлениях сайта.
// Версия сайта (wx-v17 в sw.js) меняется при любой правке страницы; версия алгоритма — только когда меняется код,
// который выдаёт прогноз: файлы из algorithms.json → "files". Их общий хеш должен быть записан в algorithms.json:
//   • поведение прогноза изменилось → новая версия (a2, a3…) со своим хешем — статистика считается отдельно;
//   • правка без изменения поведения (комментарии, рефакторинг) → хеш дописывается к текущей версии.
// Проверка (workflow «Validate content»):  node tools/algorithms.js --check
"use strict";
const fs = require("fs"), path = require("path"), crypto = require("crypto");
const ROOT = path.join(__dirname, "..");
const REG = JSON.parse(fs.readFileSync(path.join(__dirname, "algorithms.json"), "utf8"));

function hash() {
  const h = crypto.createHash("sha256");
  for (const f of REG.files) h.update(f + "\n" + fs.readFileSync(path.join(ROOT, f), "utf8").replace(/\r\n/g, "\n") + "\n");
  return h.digest("hex").slice(0, 12);
}
// { id, hash } — id "?" + хеш, если версия не зарегистрирована (такие запуски видны в статистике отдельно)
function current() {
  const hs = hash(), v = REG.versions.find(x => x.hashes.includes(hs));
  return { id: v ? v.id : "?" + hs, hash: hs };
}
// записи до появления поля «a» (до 2026-12-05) сделаны версией a1
const LEGACY = "a1";

if (require.main === module) {
  const c = current();
  if (process.argv.includes("--check")) {
    if (c.id.startsWith("?")) {
      console.error("Код прогноза изменился (хеш " + c.hash + "), версия алгоритма не указана.\n" +
        "Если поведение прогноза изменилось — добавьте новую версию в tools/algorithms.json, иначе допишите хеш к текущей.");
      process.exit(1);
    }
    console.log("algorithm", c.id, c.hash);
  } else console.log(JSON.stringify(c));
}
module.exports = { hash, current, LEGACY, REG };
