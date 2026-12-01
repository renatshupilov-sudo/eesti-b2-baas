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
    fun saveRadar(nowWet: Boolean, start: Long?) {
        p.edit().putBoolean("rad_wet", nowWet).putLong("rad_start", start ?: 0).putLong("rad_at", System.currentTimeMillis()).apply()
    }
    /** Радар: (идут ли осадки, начало прогноза в unix-сек или 0). null — нет свежих данных (старше 45 мин). */
    fun radar(): Pair<Boolean, Long>? {
        if (System.currentTimeMillis() - p.getLong("rad_at", 0) > 45 * 60 * 1000L) return null
        return p.getBoolean("rad_wet", false) to p.getLong("rad_start", 0)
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

    fun clearEe() { p.edit().remove("warn_cat").remove("warn_area").remove("rad_at").apply() }
}
