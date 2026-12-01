package ee.ilm.pogoda

import android.content.Context
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.util.Locale

/** Нарва — место по умолчанию. */
const val NARVA_LAT = 59.3772
const val NARVA_LON = 28.1903

/** Адрес сайта, который открывает приложение. */
const val SITE_URL = "https://renatshupilov-sudo.github.io/eesti-b2-baas/weather/"

/** Значки погоды по кодам WMO — те же, что на сайте. */
fun wmoIcon(code: Int): String = when (code) {
    0 -> "☀️"; 1 -> "🌤️"; 2 -> "⛅"; 3 -> "☁️"
    45, 48 -> "🌫️"
    51, 53 -> "🌦️"; 55 -> "🌧️"; 56, 57, 66, 67 -> "🧊"
    61 -> "🌦️"; 63, 65 -> "🌧️"
    71, 73, 77, 85 -> "🌨️"; 75, 86 -> "❄️"
    80 -> "🌦️"; 81 -> "🌧️"; 82 -> "⛈️"
    95, 96, 99 -> "⛈️"
    else -> "☁️"
}

fun fmtTemp(v: Double): String {
    val r = Math.round(v).toInt()
    return (if (r > 0) "+" else "") + r.toString().replace("-", "−") + "°"
}

object WeatherApi {
    /** Скачивает прогноз и сохраняет ответ как есть: виджет разбирает его при каждой перерисовке. */
    fun fetch(lat: Double, lon: Double): String {
        val q = listOf(
            "latitude=" + String.format(Locale.US, "%.4f", lat),
            "longitude=" + String.format(Locale.US, "%.4f", lon),
            "current=temperature_2m,weather_code,wind_speed_10m,wind_gusts_10m",
            "minutely_15=precipitation,snowfall",
            "past_minutely_15=1", "forecast_minutely_15=9",
            "hourly=temperature_2m,weather_code,wind_direction_850hPa",
            "forecast_hours=8",
            "daily=weather_code,temperature_2m_max,temperature_2m_min", "forecast_days=6",
            "wind_speed_unit=ms", "timeformat=unixtime", "timezone=auto",
        ).joinToString("&")
        val conn = URL("https://api.open-meteo.com/v1/forecast?$q").openConnection() as HttpURLConnection
        conn.connectTimeout = 15000
        conn.readTimeout = 15000
        try {
            if (conn.responseCode != 200) throw RuntimeException("HTTP ${conn.responseCode}")
            val body = conn.inputStream.bufferedReader().use { it.readText() }
            JSONObject(body) // проверка, что это JSON
            return body
        } finally {
            conn.disconnect()
        }
    }
}

/** Разобранный прогноз для виджета. */
class Forecast(json: String, private val ctx: Context) {
    private val o = JSONObject(json)
    val temp: Double
    val code: Int
    val wind: Double
    val tmax: Double?
    val tmin: Double?
    val tz: String = o.optString("timezone", "Europe/Tallinn")
    /** По дням: время начала дня (unix), значок, максимум, минимум. Первый — сегодня. */
    val days = mutableListOf<Day>()
    /** Почасовой прогноз: время (unix), значок, температура. Первая ячейка — текущий час. */
    val hours = mutableListOf<Triple<Long, Int, Double>>()
    private val m15Time = mutableListOf<Long>()
    private val m15Precip = mutableListOf<Double>()
    private val m15Snow = mutableListOf<Double>()
    private var steerDir: Double? = null

    init {
        val cur = o.getJSONObject("current")
        temp = cur.getDouble("temperature_2m")
        code = cur.getInt("weather_code")
        wind = cur.optDouble("wind_gusts_10m", cur.optDouble("wind_speed_10m", 0.0))
        val d = o.optJSONObject("daily")
        tmax = d?.getJSONArray("temperature_2m_max")?.optDouble(0)
        tmin = d?.getJSONArray("temperature_2m_min")?.optDouble(0)
        if (d != null) {
            val dt = d.getJSONArray("time"); val dc = d.optJSONArray("weather_code")
            val dx = d.getJSONArray("temperature_2m_max"); val dn = d.getJSONArray("temperature_2m_min")
            for (i in 0 until dt.length()) days.add(Day(dt.getLong(i), dc?.optInt(i, 3) ?: 3, dx.optDouble(i), dn.optDouble(i)))
        }
        val h = o.getJSONObject("hourly")
        val ht = h.getJSONArray("time"); val hv = h.getJSONArray("temperature_2m"); val hc = h.getJSONArray("weather_code")
        val hd = h.optJSONArray("wind_direction_850hPa")
        for (i in 0 until ht.length()) hours.add(Triple(ht.getLong(i), hc.getInt(i), hv.getDouble(i)))
        if (hd != null && hd.length() > 0 && !hd.isNull(0)) steerDir = hd.getDouble(0)
        val m = o.optJSONObject("minutely_15")
        if (m != null) {
            val t = m.getJSONArray("time"); val p = m.getJSONArray("precipitation"); val s = m.optJSONArray("snowfall")
            for (i in 0 until t.length()) {
                m15Time.add(t.getLong(i)); m15Precip.add(p.optDouble(i, 0.0)); m15Snow.add(s?.optDouble(i, 0.0) ?: 0.0)
            }
        }
    }

    private fun isSnow(i: Int) = m15Snow[i] > 0 && m15Snow[i] / 0.7 >= m15Precip[i] * 0.5

    /** «Снег с 23:30 · идёт с запада», «Сейчас идёт дождь», «Без осадков ближайшие 2 часа». */
    fun summary(fmtTime: (Long) -> String): String {
        if (m15Time.isEmpty()) return ""
        val now = System.currentTimeMillis() / 1000
        var i0 = 0
        for (i in m15Time.indices) if (m15Time[i] <= now) i0 = i
        val end = minOf(m15Time.size, i0 + 9)
        val r = ctx.resources
        val from = steerDir?.let { r.getStringArray(R.array.dir_from)[((Math.round(it / 45.0) % 8 + 8) % 8).toInt()] }
        if (m15Precip[i0] >= 0.05) {
            var last = i0
            for (i in i0 until end) if (m15Precip[i] >= 0.05) last = i
            val kind = r.getString(if (isSnow(i0)) R.string.snow_l else R.string.rain_l)
            val text = r.getString(R.string.precip_now, kind)
            return if (last + 1 < end) r.getString(R.string.precip_until, text, fmtTime(m15Time[last + 1])) else text
        }
        for (i in i0 + 1 until end) {
            if (m15Precip[i] >= 0.1) {
                val kind = r.getString(if (isSnow(i)) R.string.snow else R.string.rain)
                var s = r.getString(R.string.precip_from, kind, fmtTime(m15Time[i]))
                if (from != null) s += " · " + r.getString(R.string.comes_from, from)
                return s
            }
        }
        return r.getString(R.string.no_precip)
    }
}

/** Один день прогноза для виджета. */
data class Day(val time: Long, val code: Int, val max: Double, val min: Double)
