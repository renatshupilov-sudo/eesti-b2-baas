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

    fun saveWidget(id: Int, alpha: Int, light: Boolean, alarm: Boolean, hours: Boolean, sec: Boolean) {
        p.edit().putInt("alpha_$id", alpha).putBoolean("light_$id", light).putBoolean("alarm_$id", alarm)
            .putBoolean("hours_$id", hours).putBoolean("sec_$id", sec).apply()
    }

    fun deleteWidget(id: Int) {
        p.edit().remove("alpha_$id").remove("light_$id").remove("alarm_$id").remove("hours_$id").remove("sec_$id").apply()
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
}
