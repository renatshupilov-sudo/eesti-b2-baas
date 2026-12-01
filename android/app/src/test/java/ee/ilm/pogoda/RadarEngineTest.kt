package ee.ilm.pogoda

import java.io.File
import java.io.RandomAccessFile
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test

/** Те же случаи, что в weather/tests/radar-engine.test.js: сайт и приложение должны считать одинаково. */
class RadarEngineTest {
    private val N = RadarEngine.N
    private val c = N / 2
    private fun grid(v: Int = 0) = ByteArray(N * N) { v.toByte() }
    private fun blob(g: ByteArray, cx: Int, cy: Int, w: Int, h: Int, v: Int): ByteArray {
        for (y in cy - h..cy + h) for (x in cx - w..cx + w) if (x in 0 until N && y in 0 until N) g[y * N + x] = v.toByte()
        return g
    }
    private fun field(k: Int): ByteArray { val g = grid(); blob(g, 30 + k, 30 + k, 8, 8, 4); blob(g, 15 + k, 45 + k, 5, 5, 2); return g }
    private fun mv(kmh: Double, from: Double, unc: Double = 0.2): RadarEngine.Motion {
        val to = Math.toRadians((from + 180) % 360)
        return RadarEngine.Motion(kmh, from, kmh * Math.sin(to), kmh * Math.cos(to), unc, 2)
    }

    @Test fun classes() {
        assertEquals(0, RadarEngine.cls(0.0)); assertEquals(1, RadarEngine.cls(0.1)); assertEquals(4, RadarEngine.cls(1.2)); assertEquals(9, RadarEngine.cls(60.0))
        assertEquals(-1, RadarEngine.fiPixelCls(255)); assertEquals(0, RadarEngine.fiPixelCls(0))
    }

    @Test fun mergeKeepsCoverage() {
        val ee = grid(-1); val fi = grid(0)
        ee[0] = 0; fi[0] = 5; ee[1] = 3; fi[1] = -1; fi[2] = -1
        val m = RadarEngine.merge(listOf(ee, fi))!!
        assertEquals(listOf<Byte>(5, 3, -1, 0), listOf(m[0], m[1], m[2], m[3]))
    }

    @Test fun noCoverageIsNotDry() {
        val a = RadarEngine.analyse(grid(-1), null, 5.0, null, 0)
        assertFalse(a.cov); assertFalse(a.wetNow); assertNull(a.arr)
    }

    @Test fun motionFromNorthWest() {
        val m = RadarEngine.motion(field(10), field(5), field(0), 0.5, 0.5)!!
        assertEquals(315.0, m.from, 10.0)
        assertEquals(Math.hypot(5.0, 5.0) * RadarEngine.KM / 0.5, m.kmh, 3.0)
        assertEquals(2, m.n)
    }

    @Test fun arrivalIsRangeOf5Min() {
        val g = blob(grid(), c - 15, c - 15, 6, 6, 3)
        val a = RadarEngine.analyse(g, mv(40.0, 315.0, 0.25), 5.0, null, 0).arr!!
        assertEquals(0, a.min % 5); assertEquals(0, a.max % 5); assertTrue(a.max - a.min >= 10)
        assertTrue("${a.min}–${a.max}", a.min >= 20 && a.max <= 90)
    }

    @Test fun twoMethodsOneRange() {
        val g = blob(grid(), c - 15, c - 15, 6, 6, 3)
        val a = RadarEngine.analyse(g, mv(40.0, 315.0), 5.0, RadarEngine.Nowcast(85.0, 2), 90).arr!!
        assertEquals("both", a.via); assertTrue(a.min <= 50 && a.max >= 95); assertFalse(a.sure)
    }

    @Test fun passesBy() {
        val a = RadarEngine.analyse(blob(grid(), c + 10, c - 10, 3, 3, 3), mv(40.0, 270.0), 5.0, null, 0)
        assertNull(a.arr); assertTrue(a.away); assertTrue(a.near)
    }

    @Test fun farHasNoTime() {
        val a = RadarEngine.analyse(blob(grid(), 2, c, 2, 4, 3), mv(30.0, 270.0), 5.0, null, 0)
        assertNull(a.arr); assertTrue(a.far!! > 100)
    }

    @Test fun conflictUsesMergedGrid() {
        val g = RadarEngine.merge(listOf(grid(0), blob(grid(0), c - 15, c, 3, 3, 3)))!!
        val a = RadarEngine.analyse(g, mv(30.0, 270.0), 0.0, null, 0).arr
        assertNotNull(a); assertTrue(a!!.min <= 60)
    }

    @Test fun multiRadarFallsBackToSingle() {
        var seed = 7L
        fun rnd(): Double { seed = (seed * 16807) % 2147483647; return seed / 2147483647.0 }
        fun noise(): ByteArray { val g = grid(); for (i in g.indices) if (rnd() < 0.15) g[i] = 9; return g }
        val m = RadarEngine.motionMulti(mapOf("ee" to listOf(noise(), noise(), noise()), "fi" to listOf(field(10), field(5), field(0))), 0.5, 0.5)!!
        assertEquals(315.0, m.from, 10.0); assertEquals(listOf("fi"), m.by)
    }

    @Test fun etaMatchesWeb() {
        // значения из radar-engine.js: etaRange(43.2, 61.9) → [40, 65], etaRange(7, 9) → [5, 15]
        assertEquals(40 to 65, RadarEngine.etaRange(43.2, 61.9))
        assertEquals(5 to 15, RadarEngine.etaRange(7.0, 9.0))
    }

    @Test fun eeColours() {
        assertEquals(0, RadarEngine.eeCls(0, 0, 0, 0))          // прозрачно — сухо
        assertEquals(-1, RadarEngine.eeCls(192, 192, 192, 77))  // серое — не измеряет
        assertEquals(1, RadarEngine.eeCls(0, 0x99, 0xcc, 255))
        assertEquals(9, RadarEngine.eeCls(0xff, 0x45, 0xff, 255))
    }

    @Test fun lzwRoundTrip() {
        // «ABABABA…» с повтором KwKwK — классический трудный случай
        val data = ByteArray(5000) { (if (it % 7 < 4) it % 2 else 3).toByte() }
        assertTrue(data.contentEquals(FmiRadar.lzw(lzwEncode(data), data.size)))
    }

    @Test fun horizonOpenRange() {
        // как в radar-engine.test.js: начало ≤ 120 мин, конец позже → «не раньше», max = 120
        val a = RadarEngine.analyse(blob(grid(), c - 35, c, 3, 4, 3), mv(30.0, 270.0), 5.0, null, 0).arr!!
        assertTrue(a.open); assertEquals(RadarEngine.HORIZON, a.max); assertFalse(a.sure)
        assertTrue("${a.min}", a.min in 90..RadarEngine.HORIZON)
        val b = RadarEngine.analyse(blob(grid(), c - 15, c - 15, 6, 6, 3), mv(40.0, 315.0, 0.25), 5.0, null, 0).arr!!
        assertFalse(b.open)
    }

    @Test fun fmiKeysAreUtc() {
        val utc = { y: Int, mo: Int, d: Int, h: Int, mi: Int -> java.time.LocalDateTime.of(y, mo, d, h, mi).toEpochSecond(java.time.ZoneOffset.UTC) }
        assertEquals(utc(2026, 12, 1, 0, 5), FmiRadar.keyTime("2026/12/01/202612010005_finland_cappi_600_dbzh_finrad_qc.tif"))
        assertNull(FmiRadar.keyTime("2026/12/01/readme.txt"))
        assertEquals(listOf("2026/11/30", "2026/12/01"), FmiRadar.days(utc(2026, 12, 1, 2, 59)))
        assertEquals(listOf("2026/12/01"), FmiRadar.days(utc(2026, 12, 1, 3, 0)))
        assertEquals(listOf("2026/12/31", "2027/01/01"), FmiRadar.days(utc(2027, 1, 1, 0, 10)))
    }

    @Test fun dstOnlyInDisplay() {
        // интервал считается в unix-секундах; местное время — только при выводе (виджет/уведомление)
        val hm = java.text.SimpleDateFormat("HH:mm", java.util.Locale.US).apply { timeZone = java.util.TimeZone.getTimeZone("Europe/Tallinn") }
        fun f(s: Long) = hm.format(java.util.Date(s * 1000))
        val spring = java.time.LocalDateTime.of(2027, 3, 28, 0, 50).toEpochSecond(java.time.ZoneOffset.UTC)
        assertEquals("02:50", f(spring)); assertEquals("04:20", f(spring + 1800))
        val autumn = java.time.LocalDateTime.of(2027, 10, 31, 0, 50).toEpochSecond(java.time.ZoneOffset.UTC)
        assertEquals("03:50", f(autumn)); assertEquals("03:20", f(autumn + 1800))
    }

    @Test fun gridCacheReusesFrames() {
        val dir = kotlin.io.path.createTempDirectory("rc").toFile()
        var calls = 0
        val make = { calls++; ByteArray(N * N) { 3 } }
        val c1 = Nowcast.GridCache(dir)
        c1.get("fi-1-59.377_28.190", make); c1.get("fi-1-59.377_28.190", make)
        val g = Nowcast.GridCache(dir).get("fi-1-59.377_28.190", make)
        assertEquals(1, calls); assertEquals(3, g[0].toInt())
        dir.deleteRecursively()
    }

    @Test fun savedKeepsOpen() {
        val s = Nowcast.fromJson("""{"st":"arr","now":100,"arrFrom":6100,"arrTo":7300,"sure":false,"open":true,"used":["fi"]}""")!!
        assertTrue(s.open); assertEquals(listOf("fi"), s.used)
        assertFalse(Nowcast.fromJson("""{"st":"dry","now":1}""")!!.open)
    }

    @Test fun diagLogMatchesWeb() {
        // те же шаги, что «diagnostika» в radar-engine.test.js
        fun out(st: String, now: Long, at: Long): Nowcast.Out {
            val src = Nowcast.Src("ok", at, true)
            val arr = RadarEngine.Arrival(50, 75.0, 130.0, 3, "motion", 75, 120, false, true)
            val a = when (st) { "arr" -> RadarEngine.Result(cov = true, arr = arr); "wet" -> RadarEngine.Result(cov = true, wetNow = true); else -> RadarEngine.Result(cov = true) }
            return Nowcast.Out(src, Nowcast.Src(), at, null, listOf("ee"), a, now)
        }
        var log = Nowcast.diagUpdate(null, "59.38,28.19", "Narva", out("arr", 10000, 9500))
        var j = org.json.JSONArray(log); assertEquals(1, j.length()); assertEquals(10000L + 75 * 60, j.getJSONObject(0).getLong("f")); assertTrue(j.getJSONObject(0).getBoolean("op"))
        log = Nowcast.diagUpdate(log, "59.38,28.19", "Narva", out("arr", 10600, 10100))
        j = org.json.JSONArray(log); assertEquals(1, j.length()); assertEquals(10100L, j.getJSONObject(0).getLong("lc"))
        log = Nowcast.diagUpdate(log, "59.38,28.19", "Narva", out("wet", 15000, 14500))
        assertEquals(14500L, org.json.JSONArray(log).getJSONObject(0).getLong("o"))
        var many: String? = null
        for (i in 0 until 60) many = Nowcast.diagUpdate(many, "x", null, out("arr", i * 1000L, i * 1000L))
        assertEquals(50, org.json.JSONArray(many).length())
    }

    /** Настоящий файл FMI (если есть): сетка должна совпасть с geotiff.js пиксель в пиксель. */
    @Test fun fmiFileMatchesWeb() {
        val tif = System.getenv("FMI_TIF")?.let(::File); val ref = System.getenv("FMI_REF")?.let(::File)
        assumeTrue(tif != null && tif.exists() && ref != null && ref.exists())
        val (lat, lon) = System.getenv("FMI_LATLON")!!.split(",").map { it.toDouble() }
        val raf = RandomAccessFile(tif!!, "r")
        var requests = 0; var bytes = 0L
        val fetch = { _: String, range: String ->
            val (a, b) = range.split("-").map { it.toLong() }
            val n = (minOf(b, raf.length() - 1) - a + 1).toInt(); val buf = ByteArray(n)
            raf.seek(a); raf.readFully(buf); requests++; bytes += n; buf
        }
        val (pts, _) = RadarEngine.gridPts(lat, lon)
        val got = FmiRadar.sample("x", pts, 4, fetch)
        val want = ref!!.readText().split(",").map { it.trim().toInt() }
        var diff = 0; for (i in want.indices) if (got[i] != want[i]) diff++
        println("FMI $lat,$lon: $requests запросов, ${bytes / 1024} КБ, отличий $diff из ${want.size}")
        assertEquals(0, diff)
    }

    /** Живые данные FMI (LIVE=lat,lon): печатает кадры и результат — сверка с сайтом на тех же файлах. */
    @Test fun fmiLive() {
        val ll = System.getenv("LIVE"); assumeTrue(ll != null)
        val (lat, lon) = ll!!.split(",").map { it.toDouble() }
        val fr = FmiRadar.frames()
        val t0 = fr.last().t
        val pick = listOf(t0, t0 - 1800, t0 - 3600).map { t -> fr.minByOrNull { Math.abs(it.t - t) }!! }
        val g = pick.map { FmiRadar.grid(it.key, lat, lon) }
        val mv = RadarEngine.motionMulti(mapOf("fi" to g), 0.5, 0.5)
        val a = RadarEngine.analyse(g[0], mv, 0.0, null, 0)
        fun h(b: ByteArray) = b.fold(17L) { acc, v -> (acc * 31 + v) % 1000000007L }
        println("LIVE keys=" + pick.joinToString(",") { it.key.substringAfterLast('/').take(12) } +
            " hash=" + g.joinToString(",") { h(it).toString() } +
            " mv=" + (mv?.let { "%.1f/%.0f/%.2f/%d".format(java.util.Locale.US, it.kmh, it.from, it.unc, it.n) } ?: "null") +
            " arr=" + (a.arr?.let { "${it.min}-${it.max}/${it.dist}km" } ?: "null") + " near=${a.near} away=${a.away} far=${a.far} wet=${a.wetNow}")
    }

    // простой кодер TIFF-LZW для проверки декодера
    private fun lzwEncode(d: ByteArray): ByteArray {
        val out = java.io.ByteArrayOutputStream(); var acc = 0L; var nb = 0; var bits = 9
        fun put(code: Int) { acc = (acc shl bits) or code.toLong(); nb += bits; while (nb >= 8) { out.write(((acc shr (nb - 8)) and 255).toInt()); nb -= 8 } }
        val dict = HashMap<String, Int>(); fun reset() { dict.clear(); for (i in 0 until 256) dict[i.toChar().toString()] = i }
        reset(); var next = 258; put(256)
        var w = ""
        for (b in d) {
            val ch = (b.toInt() and 255).toChar(); val wc = w + ch
            if (dict.containsKey(wc)) { w = wc; continue }
            put(dict[w]!!)
            dict[wc] = next++
            // декодер добавляет запись на шаг позже, поэтому кодер расширяет код при next ≥ 2^bits
            if (next >= (1 shl bits) && bits < 12) bits++
            if (next >= 4000) { put(256); reset(); next = 258; bits = 9 }
            w = ch.toString()
        }
        if (w.isNotEmpty()) put(dict[w]!!)
        put(257)
        if (nb > 0) out.write(((acc shl (8 - nb)) and 255).toInt())
        return out.toByteArray()
    }
}
