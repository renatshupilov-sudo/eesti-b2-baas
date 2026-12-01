package ee.ilm.pogoda

import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.util.Locale
import org.json.JSONObject

/**
 * Keskkonnaagentuur (Эстония): официальное предупреждение для места (только в Эстонии)
 * и радар — сетка вокруг места и прогноз радара в точке (для общего расчёта в Nowcast).
 */
object EeApi {
    private const val GS = "https://ilmgs.envir.ee/geoserver/ilm"
    const val UA = "Pogoda-widget/1.5 (Android)"

    fun inEstonia(lat: Double, lon: Double) = lat > 57.3 && lat < 60.1 && lon > 21.3 && lon < 28.6

    private fun get(url: String): String {
        val c = URL(url).openConnection() as HttpURLConnection
        c.connectTimeout = 15000; c.readTimeout = 15000
        c.setRequestProperty("User-Agent", UA)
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

    fun times(layer: String): List<String> {
        val xml = get("$GS/$layer/wms?SERVICE=WMS&REQUEST=GetCapabilities&VERSION=1.1.1")
        val m = Regex("<Extent name=\"time\"[^>]*>([^<]*)</Extent>").find(xml) ?: return emptyList()
        return m.groupValues[1].split(",").map { it.trim() }.filter { it.isNotEmpty() }
    }

    /** Осадки в точке, мм/ч (null — нет данных). */
    fun value(layer: String, time: String, lat: Double, lon: Double): Double? {
        val d = 0.01
        val url = "$GS/wms?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetFeatureInfo&LAYERS=ilm:$layer&QUERY_LAYERS=ilm:$layer" +
            "&SRS=EPSG:4326&BBOX=${num(lon - d)},${num(lat - d)},${num(lon + d)},${num(lat + d)}" +
            "&WIDTH=3&HEIGHT=3&X=1&Y=1&INFO_FORMAT=application/json&TIME=" + enc(time)
        val fs = JSONObject(get(url)).optJSONArray("features") ?: return null
        if (fs.length() == 0) return null
        val v = fs.getJSONObject(0).getJSONObject("properties").optDouble("GRAY_INDEX", Double.NaN)
        return if (v.isNaN() || v < 0 || v >= 6000) null else v
    }

    /** Сетка классов радара вокруг места (как eeGrid на сайте): картинка WMS той же сетки, цвет → класс. */
    fun grid(layer: String, time: String, lat: Double, lon: Double): ByteArray {
        val n = RadarEngine.N
        val (pts, bb) = RadarEngine.gridPts(lat, lon)
        val url = "$GS/wms?SERVICE=WMS&VERSION=1.1.1&REQUEST=GetMap&LAYERS=ilm:$layer&STYLES=&FORMAT=image/png&TRANSPARENT=true" +
            "&SRS=EPSG:4326&WIDTH=$n&HEIGHT=$n&TIME=" + enc(time) + "&BBOX=" + bb.joinToString(",") { num(it) }
        val c = URL(url).openConnection() as HttpURLConnection
        c.connectTimeout = 15000; c.readTimeout = 15000
        c.setRequestProperty("User-Agent", UA)
        val png = try {
            if (c.responseCode != 200) throw RuntimeException("HTTP ${c.responseCode}")
            c.inputStream.use { it.readBytes() }
        } finally { c.disconnect() }
        val opt = android.graphics.BitmapFactory.Options().apply { inPremultiplied = false; inScaled = false }
        val bmp = android.graphics.BitmapFactory.decodeByteArray(png, 0, png.size, opt) ?: throw RuntimeException("EE: bad image")
        if (bmp.width != n || bmp.height != n) throw RuntimeException("EE: image ${bmp.width}x${bmp.height}")
        val px = IntArray(n * n); bmp.getPixels(px, 0, n, 0, 0, n, n); bmp.recycle()
        return ByteArray(n * n) { i ->
            val v = px[i]
            (if (!RadarEngine.eeIn(pts[i][0], pts[i][1])) -1
             else RadarEngine.eeCls(v shr 16 and 255, v shr 8 and 255, v and 255, v ushr 24)).toByte()
        }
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
