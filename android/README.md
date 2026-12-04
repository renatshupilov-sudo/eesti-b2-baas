# Погода — Android-приложение с виджетом

Виджет 4×2: часы (нажатие открывает будильник), дата, ближайший будильник, погода сейчас,
прогноз на 6 часов или 6 дней (выбирается в настройках) и строка об осадках. Прозрачность фона, тёмный/светлый фон, место (GPS или Нарва)
настраиваются при добавлении и долгим нажатием на виджет. Само приложение открывает сайт погоды
(`weather/` в этом репозитории). Языки: русский и эстонский (по языку телефона).

Прогноз — Open-Meteo, обновление в фоне раз в 30 минут (WorkManager).
Там же — уведомления без сервера: «осадки начнутся около …» по радару Keskkonnaagentuur
(не чаще раза в 3 часа) и новое официальное предупреждение. Отключаются в настройках виджета.
Местоположение берётся только когда приложение или настройки открыты; фоновый доступ не нужен.

## Сборка

```
export ANDROID_HOME=/путь/к/android-sdk   # нужны platforms;android-35 и build-tools;35.0.0
./gradlew assembleFullRelease assembleLiteRelease
cp app/build/outputs/apk/full/release/app-full-release.apk ../weather/app/pogoda.apk
cp app/build/outputs/apk/lite/release/app-lite-release.apk ../weather/app/pogoda-lite.apk
```

Две версии из одного кода (`productFlavors` в `app/build.gradle.kts`):
- **full** — «Eesti ilm R» (`ee.ilm.pogoda`), весь сайт;
- **lite** — «Eesti ilm R Lite» (`ee.ilm.pogoda.lite`), сайт сразу в лайт-режиме (только 14 дней и карта),
  виджет тот же. Ставится рядом с обычной версией.

Перед выпуском новой версии увеличьте `versionCode` и `versionName` в `app/build.gradle.kts`.

Ключ подписи в репозиторий не входит. Для подписанной сборки положите ключ в `android/keystore/pogoda.jks`
и создайте `android/keystore.properties`:

```
storeFile=keystore/pogoda.jks
storePassword=…
keyAlias=pogoda
keyPassword=…
```

Новые версии ставятся поверх старой только если подписаны тем же ключом; иначе приложение придётся
удалить и установить заново.

Разметка виджета (`res/layout/widget_dark.xml`, `widget_light.xml`) отличается только цветами текста.
