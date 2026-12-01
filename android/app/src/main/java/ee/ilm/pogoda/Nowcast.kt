package ee.ilm.pogoda

import java.time.Instant
import kotlin.math.abs
import kotlin.math.roundToInt
import org.json.JSONArray
import org.json.JSONObject

/**
 * Общая оценка радара для приложения — тот же порядок, что nowcast() на сайте:
 * Keskkonnaagentuur и FMI (AWS S3) → один момент t0 → сетки t0, −30, −60 мин → RadarEngine.
 * Ошибка одного источника не мешает другому; состояние каждого сохраняется («нет данных» ≠ «сухо»).
 */
object Nowcast {
    const val STALE_MIN = 20

    class Src(var st: String = "off", var t: Long = 0, var cov: Boolean? = null)
    class Out(val ee: Src, val fi: Src, val at: Long?, val mv: RadarEngine.Motion?, val used: List<String>, val a: RadarEngine.Result?, val now: Long) {
        /** off | err | stale | nocov | wet | arr | far | away | near | dry — как ncState() на сайте. */
        val state: String get() {
            val sts = listOf(ee.st, fi.st).filter { it != "off" }
            if (sts.isEmpty()) return "off"
            val r = a ?: return if ("stale" in sts) "stale" else "err"
            return when {
                !r.cov -> "nocov"
                r.wetNow -> "wet"
                r.arr != null -> "arr"
                r.far != null -> "far"
                r.away && r.near -> "away"
                r.near -> "near"
                else -> "dry"
            }
        }
    }
    private class F(val t: Long, val id: String)

    private fun nearT(list: List<F>, t: Long): F? = list.filter { abs(it.t - t) <= 150 }.minByOrNull { abs(it.t - t) }

    fun run(lat: Double, lon: Double, now: Long = System.currentTimeMillis() / 1000): Out {
        val n = RadarEngine.N
        val (pts, _) = RadarEngine.gridPts(lat, lon)
        val probe = listOf(pts[0], pts[n - 1], pts[pts.size - n], pts[pts.size - 1], doubleArrayOf(lat, lon))
        val ee = Src(); val fi = Src()
        var eePast = emptyList<F>(); var eeFc = emptyList<F>(); var fiPast = emptyList<F>()
        if (probe.any { RadarEngine.eeIn(it[0], it[1]) }) {
            try {
                val toS = { iso: String -> Instant.parse(iso).epochSecond }
                val radarT = EeApi.times("cmp_cap")
                val lastR = radarT.lastOrNull()?.let(toS) ?: 0
                eePast = radarT.filter { toS(it) >= lastR - 180 * 60 }.map { F(toS(it), it) }
                val ncT = try { EeApi.times("nowcasting") } catch (e: Exception) { emptyList() }
                eeFc = ncT.filter { val s = toS(it); s > lastR && ((s - lastR) / 60.0).roundToInt() % 10 == 0 }.map { F(toS(it), it) }
                ee.st = if (eePast.isEmpty()) "err" else "ok"
            } catch (e: Exception) { ee.st = "err" }
        }
        if (probe.any { RadarEngine.fiIn(it[0], it[1]) }) {
            try {
                fiPast = FmiRadar.frames(now).filter { it.t > now - 3 * 3600 }.map { F(it.t, it.key) }
                fi.st = if (fiPast.isEmpty()) "err" else "ok"
            } catch (e: Exception) { fi.st = "err" }
        }
        val lists = mapOf("ee" to eePast, "fi" to fiPast); val srcs = mapOf("ee" to ee, "fi" to fi)
        for ((k, list) in lists) {
            val s = srcs[k]!!
            if (s.st != "ok") continue
            s.t = list.last().t
            if (now - s.t > STALE_MIN * 60) s.st = "stale"
        }
        val ok = listOf("ee", "fi").filter { srcs[it]!!.st == "ok" }
        if (ok.isEmpty()) return Out(ee, fi, null, null, emptyList(), null, now)

        var t0 = ok.minOf { srcs[it]!!.t }
        var used = ok.filter { nearT(lists[it]!!, t0) != null }
        if (used.size < ok.size) { t0 = ok.maxOf { srcs[it]!!.t }; used = ok.filter { nearT(lists[it]!!, t0) != null } }
        val times = listOf(t0, t0 - 1800, t0 - 3600)
        val grids = HashMap<String, List<ByteArray?>>()
        for (k in used) {
            val g = times.map { t ->
                val f = nearT(lists[k]!!, t)
                if (f == null) null else try {
                    if (k == "ee") EeApi.grid("cmp_cap", f.id, lat, lon) else FmiRadar.grid(f.id, lat, lon)
                } catch (e: Exception) { if (t == t0) { srcs[k]!!.st = "err" }; null }
            }
            if (g[0] == null) { srcs[k]!!.st = "err"; continue }
            srcs[k]!!.cov = g[0]!![(n / 2) * n + n / 2] >= 0
            grids[k] = g
        }
        used = used.filter { grids.containsKey(it) }
        if (used.isEmpty()) return Out(ee, fi, null, null, emptyList(), null, now)

        val g0 = RadarEngine.merge(used.map { grids[it]!![0] })!!
        val mv = RadarEngine.motionMulti(used.filter { grids[it]!![1] != null }.associateWith { grids[it]!! }, 0.5, 0.5)
        var nc: RadarEngine.Nowcast? = null; var horizon = 0
        if ("ee" in used && eeFc.isNotEmpty() && ee.cov == true) {
            horizon = ((eeFc.last().t - now) / 60.0).roundToInt()
            for (f in eeFc) {
                val v = try { EeApi.value("nowcasting", f.id, lat, lon) } catch (e: Exception) { null }
                if (v != null && v >= 0.1) { nc = RadarEngine.Nowcast((f.t - now) / 60.0, RadarEngine.cls(v)); break }
            }
        }
        val age = (now - t0) / 60.0
        return Out(ee, fi, t0, mv, used, RadarEngine.analyse(g0, mv, age, nc, horizon), now)
    }

    // ---- хранение (для виджета и уведомлений) ----

    fun toJson(o: Out): String {
        val j = JSONObject().put("now", o.now).put("st", o.state).put("used", JSONArray(o.used))
        for ((k, s) in listOf("ee" to o.ee, "fi" to o.fi)) j.put(k, JSONObject().put("st", s.st).put("t", s.t).put("cov", s.cov ?: JSONObject.NULL))
        o.at?.let { j.put("at", it) }
        o.mv?.let { j.put("kmh", it.kmh).put("from", it.from) }
        o.a?.let { a ->
            j.put("nowCls", a.nowCls)
            a.arr?.let { r -> j.put("arrFrom", o.now + r.min * 60L).put("arrTo", o.now + r.max * 60L).put("arrCls", r.cls).put("sure", r.sure).put("via", r.via).put("dist", r.dist ?: -1) }
            a.far?.let { j.put("far", it) }
        }
        return j.toString()
    }

    /** Сохранённая оценка: st, начало/конец интервала прихода (unix-сек), свежесть. */
    class Saved(val st: String, val now: Long, val arrFrom: Long, val arrTo: Long, val sure: Boolean, val used: List<String>)
    fun fromJson(s: String?): Saved? = try {
        val j = JSONObject(s ?: return null)
        val u = j.optJSONArray("used") ?: JSONArray()
        Saved(j.getString("st"), j.getLong("now"), j.optLong("arrFrom", 0), j.optLong("arrTo", 0), j.optBoolean("sure", false),
            (0 until u.length()).map { u.getString(it) })
    } catch (e: Exception) { null }
}
