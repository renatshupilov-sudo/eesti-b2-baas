# Погода — Android-приложение с виджетом

Виджет 4×2: часы (нажатие открывает будильник), дата, ближайший будильник, погода сейчас,
прогноз на 6 часов и строка об осадках. Прозрачность фона, тёмный/светлый фон, место (GPS или Нарва)
настраиваются при добавлении и долгим нажатием на виджет. Само приложение открывает сайт погоды
(`weather/` в этом репозитории). Языки: русский и эстонский (по языку телефона).

Прогноз — Open-Meteo, обновление в фоне раз в 30 минут (WorkManager).
Местоположение берётся только когда приложение или настройки открыты; фоновый доступ не нужен.

## Сборка

```
export ANDROID_HOME=/путь/к/android-sdk   # нужны platforms;android-35 и build-tools;35.0.0
./gradlew assembleRelease
cp app/build/outputs/apk/release/app-release.apk ../weather/app/pogoda.apk
```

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
