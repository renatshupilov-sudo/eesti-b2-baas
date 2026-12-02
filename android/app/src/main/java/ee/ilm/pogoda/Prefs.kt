package ee.ilm.pogoda

import android.content.Context
import android.content.SharedPreferences

/** Настройки каждого виджета и общий кэш прогноза. */
class Prefs(ctx: Context) {
    private val p: SharedPreferences = ctx.getSharedPreferences("pogoda", Context.MODE_PRIVATE)

    // ── настройки виджета (по его id)
    fun alpha(id: Int) = p.getInt("alpha_$id", 40)               // прозрачность фона, %
    fun light(id: Int) = p.getBoolean("light_$id", false)        // светлый фон
    fun showAlarm(id: Int) = p.getBoolean("alarm_$id", true)
    fun showHours(id: Int) = p.getBoolean("hours_$id", true)
    fun seconds(id: Int) = p.getBoolean("sec_$id", false)
    fun byDays(id: Int) = p.getBoolean("days_$id", false)          // ряд прогноза: по дням вместо часов

    fun saveWidget(id: Int, alpha: Int, light: Boolean, alarm: Boolean, hours: Boolean, sec: Boolean, days: Boolean) {
        p.edit().putInt("alpha_$id", alpha).putBoolean("light_$id", light).putBoolean("alarm_$id", alarm)
            .putBoolean("hours_$id", hours).putBoolean("sec_$id", sec).putBoolean("days_$id", days).apply()
    }

    fun deleteWidget(id: Int) {
        p.edit().remove("alpha_$id").remove("light_$id").remove("alarm_$id").remove("hours_$id").remove("sec_$id").remove("days_$id").apply()
    }

    // ── место: GPS (последние известные координаты) или Нарва
    var useGps: Boolean
        get() = p.getBoolean("gps", false)
        set(v) = p.edit().putBoolean("gps", v).apply()

    fun saveLocation(lat: Double, lon: Double, name: String?) {
        p.edit().putFloat("lat", lat.toFloat()).putFloat("lon", lon.toFloat()).putString("place", name).apply()
    }

    fun lat(): Double = if (useGps && p.contains("lat")) p.getFloat("lat", 0f).toDouble() else NARVA_LAT
    fun lon(): Double = if (useGps && p.contains("lon")) p.getFloat("lon", 0f).toDouble() else NARVA_LON
    fun placeName(): String? = if (useGps) p.getString("place", null) else null

    // ── кэш прогноза
    var forecastJson: String?
        get() = p.getString("fc", null)
        set(v) = p.edit().putString("fc", v).putLong("fc_at", System.currentTimeMillis()).apply()

    val forecastAt: Long get() = p.getLong("fc_at", 0)

    // ── Keskkonnaagentuur: предупреждение и радар (только в Эстонии)
    fun saveWarning(w: Pair<String, String>?) {
        p.edit().putString("warn_cat", w?.first).putString("warn_area", w?.second).putLong("warn_at", System.currentTimeMillis()).apply()
    }
    fun warning(): Pair<String, String>? {
        val c = p.getString("warn_cat", null) ?: return null
        if (System.currentTimeMillis() - p.getLong("warn_at", 0) > 3 * 3600 * 1000L) return null // устарело
        return c to (p.getString("warn_area", "") ?: "")
    }
    // ── радары (Keskkonnaagentuur + FMI): общая оценка Nowcast, та же, что на сайте
    /** "et" | "ru" — выбор на сайте в приложении; null — язык телефона. */
    var lang: String?
        get() = p.getString("lang", null)
        set(v) { p.edit().putString("lang", v).apply() }
    fun saveNowcast(json: String) { p.edit().putString("nc", json).apply() }
    /** Журнал прогнозов радара (JSON, до 50 записей) — показывается на сайте по ссылке «Диагностика». */
    var diag: String?
        get() = p.getString("diag", null)
        set(v) { p.edit().putString("diag", v).apply() }
    /** null — нет свежей оценки (старше 45 мин). */
    fun nowcast(): Nowcast.Saved? {
        val s = Nowcast.fromJson(p.getString("nc", null)) ?: return null
        return if (System.currentTimeMillis() / 1000 - s.now > 45 * 60) null else s
    }
    // ── метеостанция (v1.9): ближайшая подходящая, только температура воздуха
    fun saveStation(x: Stations.Pick?) {
        val e = p.edit()
        if (x == null) e.remove("st_src").remove("st_name").remove("st_km").remove("st_t").remove("st_at")
        else e.putString("st_src", x.src).putString("st_name", x.name).putFloat("st_km", x.km.toFloat()).putFloat("st_t", x.t.toFloat()).putLong("st_at", x.at)
        e.putString("st_place", String.format(java.util.Locale.US, "%.3f,%.3f", lat(), lon())).apply()
    }
    /** null — нет станции, измерение устарело или сохранено для другого места. */
    fun station(nowS: Long = System.currentTimeMillis() / 1000): Stations.Pick? {
        val src = p.getString("st_src", null) ?: return null
        if (p.getString("st_place", null) != String.format(java.util.Locale.US, "%.3f,%.3f", lat(), lon())) return null
        val at = p.getLong("st_at", 0)
        if ((nowS - at) / 60 > Stations.freshMin(src)) return null
        return Stations.Pick(src, p.getString("st_name", "") ?: "", p.getFloat("st_km", 0f).toDouble(), p.getFloat("st_t", 0f).toDouble(), at)
    }
    // ── уведомления: «осадки начнутся», новое официальное предупреждение
    var notify: Boolean
        get() = p.getBoolean("notify", true)
        set(v) = p.edit().putBoolean("notify", v).apply()
    var rainNotifiedAt: Long
        get() = p.getLong("n_rain", 0)
        set(v) = p.edit().putLong("n_rain", v).apply()
    var warnNotified: String?
        get() = p.getString("n_warn", null)
        set(v) = p.edit().putString("n_warn", v).apply()
    var askedNotify: Boolean
        get() = p.getBoolean("asked_notify", false)
        set(v) = p.edit().putBoolean("asked_notify", v).apply()

    /** Ключи версии 1.4 (старая радарная оценка), которые 1.5 больше не читает. Настройки пользователя не трогаем. */
    fun dropLegacy() { if (p.contains("rad_at") || p.contains("rad_start") || p.contains("rad_wet")) p.edit().remove("rad_at").remove("rad_start").remove("rad_wet").apply() }
    fun clearEe() { p.edit().remove("warn_cat").remove("warn_area").apply() }
}
