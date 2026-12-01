package ee.ilm.pogoda

import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.time.Instant
import java.util.Locale
import org.json.JSONObject

/**
 * Keskkonnaagentuur (Эстония): официальное предупреждение для места и радар с прогнозом радара.
 * Работает только в пределах Эстонии; за её пределами ничего не запрашивается.
 */
object EeApi {
    private const val GS = "https://ilmgs.envir.ee/geoserver/ilm"

    fun inEstonia(lat: Double, lon: Double) = lat > 57.3 && lat < 60.1 && lon > 21.3 && lon < 28.6

    private fun get(url: String): String {
        val c = URL(url).openConnection() as HttpURLConnection
        c.connectTimeout = 15000; c.readTimeout = 15000
        c.setRequestProperty("User-Agent", "Pogoda-widget/1.1 (Android)")
        try {
            if (c.responseCode != 200) throw RuntimeException("HTTP ${c.responseCode}")
            return c.inputStream.bufferedReader().use { it.readText() }
        } finally { c.disconnect() }
    }

    private fun enc(s: String) = URLEncoder.encode(s, "UTF-8")
    private fun num(v: Double) = String.format(Locale.US, "%.4f", v)

    /** Активное предупреждение: категория (на эстонском, напр. «jäide») и уезд. null — предупреждений нет. */
    fun warning(lat: Double, lon: Double): Pair<String, String>? {
        val url = "$GS/ows?service=WFS&version=1.1.0&request=GetFeature&typeName=ilm:hoiatused&outputFormat=application/json" +
            "&propertyName=name,cat_name,max_level,active" +
            "&CQL_FILTER=" + enc("INTERSECTS(shape, SRID=4326;POINT(${num(lon)} ${num(lat)}))")
        val fs = JSONObject(get(url)).getJSONArray("features")
        for (i in 0 until fs.length()) {
            val p = fs.getJSONObject(i).getJSONObject("properties")
            val cat = p.optString("cat_name", "")
            if (p.optInt("active", 0) == 1 && cat.isNotBlank() && cat != "null") return cat to p.optString("name", "")
        }
        return null
    }

    private fun times(layer: String): List<String> {
        val xml = get("$GS/$layer/wms?SERVICE=WMS&REQUEST=GetCapabilities&VERSION=1.1.1")
        val m = Regex("<Extent name=\"time\"[^>]*>([^<]*)</Extent>").find(xml) ?: return emptyList()
        return m.groupValues[1].split(",").map { it.trim() }.filter { it.isNotEmpty() }
    }

    /** Осадки в точке, мм/ч (null — нет данных). */
    private fun value(layer: String, time: String, lat: Double, lon: Double): Double? {
        val d = 0.01
        val url = "$GS/wms?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetFeatureInfo&LAYERS=ilm:$layer&QUERY_LAYERS=ilm:$layer" +
            "&SRS=EPSG:4326&BBOX=${num(lon - d)},${num(lat - d)},${num(lon + d)},${num(lat + d)}" +
            "&WIDTH=3&HEIGHT=3&X=1&Y=1&INFO_FORMAT=application/json&TIME=" + enc(time)
        val fs = JSONObject(get(url)).optJSONArray("features") ?: return null
        if (fs.length() == 0) return null
        val v = fs.getJSONObject(0).getJSONObject("properties").optDouble("GRAY_INDEX", Double.NaN)
        return if (v.isNaN() || v < 0 || v >= 6000) null else v
    }

    /** Радар: идут ли осадки сейчас и когда начнутся по прогнозу радара (unix-секунды или null). */
    fun radar(lat: Double, lon: Double): Pair<Boolean, Long?> {
        val radarT = times("cmp_cap")
        if (radarT.isEmpty()) throw RuntimeException("no radar times")
        val last = radarT.last()
        val lastS = Instant.parse(last).epochSecond
        val nowWet = (value("cmp_cap", last, lat, lon) ?: 0.0) >= 0.1
        if (nowWet) return true to null
        // прогноз радара каждые 10 минут после последнего кадра
        val ncAll: List<String> = try { times("nowcasting") } catch (e: Exception) { emptyList() }
        val fc = ncAll.filter { val s = Instant.parse(it).epochSecond; s > lastS && ((s - lastS) / 60) % 10 == 0L }
        for (t in fc) {
            val v = try { value("nowcasting", t, lat, lon) } catch (e: Exception) { null }
            if (v != null && v >= 0.1) return false to Instant.parse(t).epochSecond
        }
        return false to null
    }

    private val WARN_RU = mapOf(
        "jäide" to "гололедица", "libedus" to "скользко", "jäävihm" to "ледяной дождь", "torm" to "шторм",
        "tugev tuul" to "сильный ветер", "tuul" to "ветер", "äike" to "гроза", "tugev sadu" to "сильные осадки",
        "tugev vihm" to "сильный дождь", "tugev lumesadu" to "сильный снегопад", "lumesadu" to "снегопад",
        "tuisk" to "метель", "lumetuisk" to "метель", "pakane" to "сильный мороз", "kuumus" to "жара",
        "kuumalaine" to "жара", "udu" to "туман", "tuleoht" to "пожароопасность", "üleujutus" to "наводнение",
        "kõrge veetase" to "высокий уровень воды", "lörts" to "мокрый снег",
    )

    /** Категория предупреждения на языке телефона (русский или эстонский). */
    fun warnCategory(cat: String): String =
        if (Locale.getDefault().language == "ru")
            cat.split(Regex(",\\s*")).joinToString(", ") { WARN_RU[it.lowercase()] ?: it }
        else cat
}
