package ee.ilm.pogoda

import kotlin.math.abs
import kotlin.math.atan2
import kotlin.math.ceil
import kotlin.math.cos
import kotlin.math.floor
import kotlin.math.hypot
import kotlin.math.max
import kotlin.math.min
import kotlin.math.pow
import kotlin.math.roundToInt
import kotlin.math.sin
import kotlin.math.sqrt

/**
 * Радарный движок — построчный перенос weather/radar-engine.js (сайт и приложение считают одинаково).
 * Сетка N×N клеток по KM км, центр — место, строки с севера на юг, столбцы с запада на восток.
 * Клетка: −1 — радар не измеряет, 0 — сухо, 1…9 — класс силы осадков.
 */
object RadarEngine {
    /** Горизонт радарного прогноза, мин. */
    const val HORIZON = 120
    const val N = 120
    const val KM = 2
    const val S = 25
    val CLS = doubleArrayOf(0.1, 0.3, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 50.0)
    val MID = doubleArrayOf(0.0, 0.2, 0.4, 0.7, 1.5, 3.0, 6.0, 12.0, 30.0, 60.0)

    fun cls(mmh: Double): Int { var k = 0; while (k < CLS.size && mmh >= CLS[k]) k++; return k }
    fun dbzToMmh(dbz: Double) = (10.0.pow(dbz / 10) / 200).pow(1 / 1.6)
    fun fiPixelCls(v: Int) = if (v >= 255) -1 else cls(dbzToMmh(0.5 * v - 32))

    fun merge(grids: List<ByteArray?>): ByteArray? {
        val g = grids.filterNotNull()
        if (g.isEmpty()) return null
        val m = ByteArray(N * N) { -1 }
        for (a in g) for (i in m.indices) if (a[i] > m[i]) m[i] = a[i]
        return m
    }

    data class Shift(val dx: Int, val dy: Int, val sc: Double)

    fun bestShift(a: ByteArray, b: ByteArray): Shift? {
        var na = 0; var nb = 0
        for (i in a.indices) { if (a[i] > 0) na++; if (b[i] > 0) nb++ }
        if (na < 25 || nb < 25) return null
        var best: Shift? = null
        for (dy in -S..S) for (dx in -S..S) {
            var n = 0L; var sa = 0L; var sb = 0L; var saa = 0L; var sbb = 0L; var sab = 0L
            val x0 = max(0, -dx); val x1 = min(N, N - dx); val y0 = max(0, -dy); val y1 = min(N, N - dy)
            for (y in y0 until y1) {
                val ra = y * N; val rb = (y + dy) * N + dx
                for (x in x0 until x1) {
                    val va = a[ra + x].toInt(); val vb = b[rb + x].toInt()
                    if (va < 0 || vb < 0) continue
                    n++; sa += va; sb += vb; saa += va * va; sbb += vb * vb; sab += va * vb
                }
            }
            val den = sqrt((n * saa - sa * sa).toDouble() * (n * sbb - sb * sb).toDouble())
            if (!(den > 0)) continue
            val sc = (n * sab - sa * sb) / den
            if (best == null || sc > best.sc) best = Shift(dx, dy, sc)
        }
        return if (best != null && best.sc >= 0.3) best else null
    }

    data class Motion(val kmh: Double, val from: Double, val vx: Double, val vy: Double, val unc: Double, val n: Int, val by: List<String> = emptyList())

    private class V(val vx: Double, val vy: Double, val sc: Double)
    private fun vel(s: Shift, dtH: Double) = V(s.dx * KM / dtH, -s.dy * KM / dtH, s.sc)

    fun motion(g0: ByteArray?, g30: ByteArray?, g60: ByteArray?, dt1H: Double, dt2H: Double): Motion? {
        val s1 = if (g30 != null && g0 != null) bestShift(g30, g0) else null
        val s2 = if (g60 != null && g30 != null) bestShift(g60, g30) else null
        if (s1 == null && s2 == null) return null
        val v: V; var unc: Double; var n = 1
        if (s1 != null && s2 != null) {
            val a = vel(s1, dt1H); val b = vel(s2, dt2H)
            val sa = hypot(a.vx, a.vy); val sb = hypot(b.vx, b.vy)
            val ang = abs(((atan2(a.vx, a.vy) - atan2(b.vx, b.vy)) * 180 / Math.PI + 540) % 360 - 180)
            val agree = (sa < 8 && sb < 8) || (ang <= 45 && min(sa, sb) / max(max(sa, sb), 1e-6) >= 0.6)
            if (agree) { v = V((a.vx + b.vx) / 2, (a.vy + b.vy) / 2, min(a.sc, b.sc)); unc = 0.2; n = 2 }
            else { v = a; unc = 0.45 }
        } else { v = if (s1 != null) vel(s1, dt1H) else vel(s2!!, dt2H); unc = 0.3 }
        if (v.sc < 0.5) unc += 0.1
        val kmh = hypot(v.vx, v.vy)
        return Motion(kmh, ((atan2(v.vx, v.vy) * 180 / Math.PI) + 180 + 360) % 360, v.vx, v.vy, min(0.5, unc), n)
    }

    /** sets: радар → [сейчас, −30 мин, −60 мин]. Сначала объединённая сетка, иначе лучший отдельный радар. */
    fun motionMulti(sets: Map<String, List<ByteArray?>>, dt1H: Double, dt2H: Double): Motion? {
        val names = sets.keys.filter { sets[it]!!.getOrNull(0) != null && sets[it]!!.getOrNull(1) != null }
        if (names.isEmpty()) return null
        val all60 = names.all { sets[it]!!.getOrNull(2) != null }
        fun mergedAt(j: Int) = merge(names.map { sets[it]!![j] })
        if (names.size > 1) {
            val m = motion(mergedAt(0), mergedAt(1), if (all60) mergedAt(2) else null, dt1H, dt2H)
            if (m != null) return m.copy(by = names)
        }
        var best: Motion? = null
        for (k in names) {
            val s = sets[k]!!
            val m = motion(s[0], s[1], s.getOrNull(2), dt1H, dt2H) ?: continue
            if (best == null || m.n > best.n || (m.n == best.n && m.unc < best.unc)) best = m.copy(by = listOf(k))
        }
        return best
    }

    fun etaRange(lo: Double, hi: Double): Pair<Int, Int> {
        var a = max(5, (floor(lo / 5) * 5).toInt()); var b = max(a, (ceil(hi / 5) * 5).toInt())
        if (b - a < 10) { val c = (a + b) / 2.0; a = max(5, (floor((c - 5) / 5) * 5).toInt()); b = a + 10 }
        return a to b
    }

    data class Nowcast(val startMin: Double, val cls: Int)
    data class Arrival(val dist: Int?, val lo: Double, val hi: Double, val cls: Int, val via: String, var min: Int = 0, var max: Int = 0, var sure: Boolean = false, var open: Boolean = false)
    data class Result(val cov: Boolean, val wetNow: Boolean = false, val nowCls: Int = 0, val arr: Arrival? = null,
                      val away: Boolean = false, val near: Boolean = false, val far: Int? = null)

    fun analyse(g: ByteArray, mv: Motion?, ageMin: Double, nc: Nowcast?, ncHorizon: Int): Result {
        val c = N / 2
        fun at(x: Int, y: Int) = if (x < 0 || y < 0 || x >= N || y >= N) -1 else g[y * N + x].toInt()
        if (at(c, c) < 0) return Result(cov = false)
        var wet = 0; var mx = 0
        for (y in -1..1) for (x in -1..1) { val v = at(c + x, c + y); if (v > 0) { wet++; mx = max(mx, v) } }
        if (wet >= 3) return Result(cov = true, wetNow = true, nowCls = mx)
        var near = false
        loop@ for (y in -15..15) for (x in -15..15) if (at(c + x, c + y) > 0) { near = true; break@loop }

        var away = false
        var motionArr: Arrival? = null
        if (mv != null && mv.kmh >= 5) {
            val ux = -mv.vx / mv.kmh; val uy = mv.vy / mv.kmh
            var k0 = -1; var kc = 0; var k = 2
            while (k < c && k0 < 0) {
                val w = max(2, (k * 0.27).roundToInt())
                for (j in -w..w) {
                    val x = jsRound(c + ux * k - uy * j); val y = jsRound(c + uy * k + ux * j); val v = at(x, y)
                    if (v > 0) { k0 = k; kc = max(kc, v) }
                }
                k++
            }
            if (k0 >= 0) {
                val dist = k0 * KM
                val lo = dist / (mv.kmh * (1 + mv.unc)) * 60 - ageMin; val hi = dist / (mv.kmh * (1 - mv.unc)) * 60 - ageMin
                motionArr = Arrival(dist, max(0.0, lo), max(5.0, hi), kc, "motion")
            } else away = true
        }
        val ncArr = if (nc != null) Arrival(null, max(0.0, nc.startMin - 10), nc.startMin + 10, if (nc.cls > 0) nc.cls else 1, "nowcast") else null
        var arr: Arrival? = null
        if (motionArr != null && ncArr != null && ncArr.lo <= 180) {
            arr = Arrival(motionArr.dist, min(motionArr.lo, ncArr.lo), max(motionArr.hi, ncArr.hi), max(motionArr.cls, ncArr.cls), "both"); away = false
        } else if (motionArr != null) arr = motionArr
        else if (ncArr != null) { arr = ncArr; away = false }
        else if (mv != null && mv.kmh >= 5 && ncHorizon > 0) away = true
        var far: Int? = null
        if (arr != null) {
            val (a, b) = etaRange(arr.lo, arr.hi)
            arr.min = a; arr.max = b; arr.sure = b - a <= 20
            // радар отвечает только за ближайшие HORIZON минут (как radar-engine.js):
            // начало позже — «далеко», конец позже — открытый интервал «не раньше a мин»
            if (a > HORIZON) { far = arr.dist ?: 0; arr = null }
            else if (b > HORIZON) { arr.max = HORIZON; arr.open = true; arr.sure = false }
        }
        return Result(cov = true, arr = arr, away = away, near = near, far = far)
    }

    // Math.round из JS (половины — вверх), чтобы клетки коридора совпадали с сайтом
    private fun jsRound(v: Double) = floor(v + 0.5).toInt()

    // ---- география ----

    /** Центры клеток сетки вокруг места: [lat, lon] построчно, и охват (запад, юг, восток, север). */
    fun gridPts(lat: Double, lon: Double): Pair<Array<DoubleArray>, DoubleArray> {
        val half = N * KM / 2.0; val dLat = half / 111.2; val dLon = half / (111.2 * cos(lat * Math.PI / 180))
        val pts = Array(N * N) { i ->
            val y = i / N; val x = i % N
            doubleArrayOf(lat + dLat - (y + 0.5) * 2 * dLat / N, lon - dLon + (x + 0.5) * 2 * dLon / N)
        }
        return pts to doubleArrayOf(lon - dLon, lat - dLat, lon + dLon, lat + dLat)
    }

    /** Растр Keskkonnaagentuur (вне него — «не измеряет», а не «сухо»). */
    fun eeIn(lat: Double, lon: Double) = lat > 55.9 && lat < 61.5 && lon > 17.95 && lon < 29.75 + (lat - 56) * 0.175

    /** ETRS-TM35FIN (EPSG:3067) — проекция файлов FMI. */
    fun tm35(lat: Double, lon: Double): DoubleArray {
        val a = 6378137.0; val f = 1 / 298.257222101; val k0 = 0.9996; val e2 = f * (2 - f); val ep2 = e2 / (1 - e2); val e4 = e2 * e2; val e6 = e4 * e2
        val p = lat * Math.PI / 180; val l = (lon - 27) * Math.PI / 180; val sp = sin(p); val cp = cos(p); val tp = kotlin.math.tan(p)
        val n = a / sqrt(1 - e2 * sp * sp); val t = tp * tp; val cc = ep2 * cp * cp; val aa = l * cp
        val m = a * ((1 - e2 / 4 - 3 * e4 / 64 - 5 * e6 / 256) * p - (3 * e2 / 8 + 3 * e4 / 32 + 45 * e6 / 1024) * sin(2 * p) +
            (15 * e4 / 256 + 45 * e6 / 1024) * sin(4 * p) - (35 * e6 / 3072) * sin(6 * p))
        return doubleArrayOf(
            500000 + k0 * n * (aa + (1 - t + cc) * aa.pow(3) / 6 + (5 - 18 * t + t * t + 72 * cc - 58 * ep2) * aa.pow(5) / 120),
            k0 * (m + n * tp * (aa * aa / 2 + (5 - t + 9 * cc + 4 * cc * cc) * aa.pow(4) / 24 + (61 - 58 * t + t * t + 600 * cc - 330 * ep2) * aa.pow(6) / 720)))
    }
    private val FI_EXT = doubleArrayOf(-208000.0, 6390000.0, 1072000.0, 7926000.0)
    fun fiIn(lat: Double, lon: Double): Boolean { val (x, y) = tm35(lat, lon).let { it[0] to it[1] }; return x > FI_EXT[0] && x < FI_EXT[2] && y > FI_EXT[1] && y < FI_EXT[3] }

    // Цвета шкалы Keskkonnaagentuur → класс
    private val EE_RGB = listOf(0x0099cc, 0x005588, 0x7dcf46, 0x1ba824, 0xf5f53f, 0xf0bd31, 0xff7d25, 0xf20000, 0xff45ff)
    fun eeCls(r: Int, g: Int, b: Int, al: Int): Int {
        if (al == 0) return 0
        if (al < 200) return -1
        var best = 0; var bd = Int.MAX_VALUE
        for (k in EE_RGB.indices) {
            val c = EE_RGB[k]; val dr = (c shr 16 and 255) - r; val dg = (c shr 8 and 255) - g; val db = (c and 255) - b
            val d = dr * dr + dg * dg + db * db
            if (d < bd) { bd = d; best = k }
        }
        return best + 1
    }
}
