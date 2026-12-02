package ee.ilm.pogoda

import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.util.zip.GZIPInputStream
import org.json.JSONObject

/**
 * Температура воздуха ближайшей подходящей метеостанции (как на сайте, weather/stations.js):
 * Keskkonnaagentuur (Эстония, раз в час) и FMI (Финляндия, раз в 10 минут).
 * Берётся станция ≤ 30 км со свежим измерением; иначе виджет показывает модель.
 * Трафик: только температура и время (EE ~3 КБ, FMI ~4 КБ, сжато), раз в 30 минут вместе с прогнозом.
 */
object Stations {
    data class Obs(val src: String, val name: String, val lat: Double, val lon: Double, val t: Double, val at: Long, val f: Double)
    data class Pick(val src: String, val name: String, val km: Double, val t: Double, val at: Long)

    const val MAX_KM = 30.0
    /** Измерение считается свежим (мин): EE публикует раз в час, FMI — раз в 10 минут. */
    fun freshMin(src: String) = if (src == "fi") 40 else 100

    private val EE_KIND = mapOf("MJ" to 1.0, "AJ" to 1.0, "SJ" to 1.0, "JJ" to 1.0, "SMJ" to 1.1, "HJ" to 1.15, "RJ" to 1.25, "raba" to 1.3)

    fun eeUrl(): String = "https://ilmgs.envir.ee/geoserver/ilm/ows?service=WFS&version=2.0.0&request=GetFeature&typeNames=ilm:hetkeilm" +
        "&outputFormat=application/json&CQL_FILTER=" + URLEncoder.encode("paring IN (999,1023,11)", "UTF-8") +
        "&propertyName=ID,Jaam,tyyp,Time,tains,tains_aeg,shape"

    fun fiUrl(lat: Double, lon: Double, nowS: Long): String {
        val f = { v: Double -> String.format(java.util.Locale.US, "%.2f", v) }
        val iso = { s: Long -> java.time.Instant.ofEpochSecond(s / 600 * 600).toString() }
        return "https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::weather::multipointcoverage" +
            "&parameters=t2m&timestep=10&starttime=${iso(nowS - 70 * 60)}&endtime=${iso(nowS)}" +
            "&bbox=${f(lon - 1.8)},${f(lat - 0.9)},${f(lon + 1.8)},${f(lat + 0.9)},epsg::4326"
    }
    fun fiRelevant(lat: Double, lon: Double) = lat > 59.3 && lon > 19 && lon < 31.6
    fun nearEstonia(lat: Double, lon: Double) = lat > 57.0 && lat < 60.5 && lon > 21.0 && lon < 29.0

    private fun num(v: Any?): Double? {
        if (v == null || v == JSONObject.NULL) return null
        val s = v.toString().trim().replace(',', '.')
        if (s.isEmpty() || s == "null") return null
        return s.toDoubleOrNull()?.takeIf { it.isFinite() }
    }
    /** «2026-12-02 06:00:00» (UTC) или ISO → секунды. */
    fun eeTime(s: String?): Long? {
        if (s.isNullOrBlank() || s == "null") return null
        var x = s.trim().replace(' ', 'T')
        if (!Regex("([zZ]|[+-]\\d\\d:?\\d\\d)$").containsMatchIn(x)) x += "Z"
        return try { java.time.OffsetDateTime.parse(x).toEpochSecond() } catch (e: Exception) { try { java.time.Instant.parse(x).epochSecond } catch (e2: Exception) { null } }
    }

    /** Станция встречается в нескольких наборах: берём самое свежее непустое значение со своим временем. */
    fun parseEE(json: String): List<Obs> {
        val fs = JSONObject(json).optJSONArray("features") ?: return emptyList()
        val by = HashMap<String, Obs>()
        for (i in 0 until fs.length()) {
            val ft = fs.getJSONObject(i)
            val c = ft.optJSONObject("geometry")?.optJSONArray("coordinates") ?: continue
            val lon = c.optDouble(0, Double.NaN); val lat = c.optDouble(1, Double.NaN)
            if (!(lat > 50 && lat < 62 && lon > 15 && lon < 35)) continue
            val p = ft.optJSONObject("properties") ?: continue
            val t = num(p.opt("tains")) ?: continue
            val at = eeTime(p.optString("tains_aeg", "")) ?: eeTime(p.optString("Time", "")) ?: continue
            val id = p.opt("ID").toString()
            val old = by[id]
            if (old == null || at > old.at) {
                val name = p.optString("Jaam", id).trim()
                by[id] = Obs("ee", name, lat, lon, t, at, EE_KIND[p.optString("tyyp", "")] ?: 1.2)
            }
        }
        return by.values.toList()
    }

    /** FMI multipointcoverage: позиции «lat lon epoch», значения t2m (NaN — нет измерения). */
    fun parseFI(xml: String): List<Obs> {
        val names = HashMap<String, String>()
        Regex("<gml:Point gml:id=\"point-(\\d+)\"[^>]*>\\s*<gml:name>([^<]*)</gml:name>\\s*<gml:pos>([^<]+)</gml:pos>").findAll(xml).forEach {
            val (la, lo) = it.groupValues[3].trim().split(Regex("\\s+")).map { s -> s.toDouble() }
            names[String.format(java.util.Locale.US, "%.5f %.5f", la, lo)] = it.groupValues[2]
        }
        val pos = Regex("<gmlcov:positions>([\\s\\S]*?)</gmlcov:positions>").find(xml)?.groupValues?.get(1) ?: return emptyList()
        val vals = Regex("<gml:doubleOrNilReasonTupleList>([\\s\\S]*?)</gml:doubleOrNilReasonTupleList>").find(xml)?.groupValues?.get(1) ?: return emptyList()
        val P = pos.trim().lines().map { l -> l.trim().split(Regex("\\s+")) }
        val V = vals.trim().lines().map { l -> l.trim().split(Regex("\\s+")) }
        val by = HashMap<String, Obs>()
        for (i in 0 until minOf(P.size, V.size)) {
            if (P[i].size < 3) continue
            val la = P[i][0].toDoubleOrNull() ?: continue; val lo = P[i][1].toDoubleOrNull() ?: continue; val at = P[i][2].toLongOrNull() ?: continue
            val t = V[i].getOrNull(0)?.toDoubleOrNull()?.takeIf { it.isFinite() } ?: continue
            val key = String.format(java.util.Locale.US, "%.5f %.5f", la, lo)
            val name = names[key] ?: key
            val n = name.lowercase()
            val f = if (Regex("majakka|luoto|bogskär|utö|märket|kallbådan|rankki|rönnskär|harmaja|isosaari|tiiriniemi").containsMatchIn(n)) 1.5
                else if (Regex("satama|saari").containsMatchIn(n)) 1.25 else 1.0
            val old = by[key]
            if (old == null || at > old.at) by[key] = Obs("fi", name, la, lo, t, at, f)
        }
        return by.values.toList()
    }

    fun distKm(lat1: Double, lon1: Double, lat2: Double, lon2: Double): Double {
        val r = Math.PI / 180
        val a = Math.sin((lat2 - lat1) * r / 2).let { it * it } + Math.cos(lat1 * r) * Math.cos(lat2 * r) * Math.sin((lon2 - lon1) * r / 2).let { it * it }
        return 6371.0 * 2 * Math.asin(Math.min(1.0, Math.sqrt(a)))
    }

    /** Лучшая станция: свежая, ≤ 30 км, по «эффективному» расстоянию (маяки и острова — дальше). null — нет подходящей. */
    fun pick(list: List<Obs>, lat: Double, lon: Double, nowS: Long): Pick? =
        list.asSequence()
            .map { it to distKm(lat, lon, it.lat, it.lon) }
            .filter { (o, d) -> d <= MAX_KM && (nowS - o.at) / 60 <= freshMin(o.src) && (nowS - o.at) >= -15 * 60 }
            .minByOrNull { (o, d) -> d * o.f }
            ?.let { (o, d) -> Pick(o.src, o.name, d, o.t, o.at) }

    private fun get(url: String): String {
        val c = URL(url).openConnection() as HttpURLConnection
        c.connectTimeout = 15000; c.readTimeout = 15000
        c.setRequestProperty("User-Agent", EeApi.UA)
        c.setRequestProperty("Accept-Encoding", "gzip")
        try {
            if (c.responseCode != 200) throw RuntimeException("HTTP ${c.responseCode}")
            val ins = if (c.contentEncoding == "gzip") GZIPInputStream(c.inputStream) else c.inputStream
            return ins.bufferedReader().use { it.readText() }
        } finally { c.disconnect() }
    }

    /** Загрузка и выбор. Ошибка одного источника не мешает другому; null — подходящей станции нет. */
    fun fetch(lat: Double, lon: Double, nowS: Long = System.currentTimeMillis() / 1000): Pick? {
        val list = ArrayList<Obs>()
        var ok = false
        if (nearEstonia(lat, lon)) try { list += parseEE(get(eeUrl())); ok = true } catch (e: Exception) { }
        if (fiRelevant(lat, lon)) try { list += parseFI(get(fiUrl(lat, lon, nowS))); ok = true } catch (e: Exception) { }
        if (!ok && (nearEstonia(lat, lon) || fiRelevant(lat, lon))) throw RuntimeException("stations unavailable")
        return pick(list, lat, lon, nowS)
    }
}
