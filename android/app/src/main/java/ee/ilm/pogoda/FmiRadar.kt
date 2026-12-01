package ee.ilm.pogoda

import java.net.HttpURLConnection
import java.net.URL
import java.nio.ByteBuffer
import java.nio.ByteOrder
import java.time.LocalDateTime
import java.time.ZoneOffset
import java.time.format.DateTimeFormatter
import kotlin.math.ceil
import kotlin.math.floor
import kotlin.math.max
import kotlin.math.min
import kotlin.math.roundToInt

/**
 * Радар Ilmatieteen laitos (Финляндия) — открытые данные FMI в AWS S3 (CC BY 4.0), те же файлы, что на сайте.
 * Композит dBZ каждые 5 минут, GeoTIFF 5120×6144, 250 м, ETRS-TM35FIN, плитки 256×256, LZW.
 * Файл не скачивается целиком: заголовок и нужные плитки читаются по HTTP Range (~150 КБ на кадр).
 */
object FmiRadar {
    const val S3 = "https://fmi-opendata-radar-geotiff.s3.eu-west-1.amazonaws.com"
    const val SFX = "_finland_cappi_600_dbzh_finrad_qc.tif"
    var userAgent = EeApi.UA

    data class Frame(val key: String, val t: Long)

    private fun open(url: String, range: String? = null): HttpURLConnection {
        val c = URL(url).openConnection() as HttpURLConnection
        c.connectTimeout = 15000; c.readTimeout = 20000
        c.setRequestProperty("User-Agent", userAgent)
        if (range != null) c.setRequestProperty("Range", "bytes=$range")
        return c
    }
    private fun bytes(url: String, range: String? = null): ByteArray {
        val c = open(url, range)
        try {
            val code = c.responseCode
            if (code != 200 && code != 206) throw RuntimeException("FMI HTTP $code")
            return c.inputStream.use { it.readBytes() }
        } finally { c.disconnect() }
    }

    /** Кадры за сегодня (и за вчера — сразу после полуночи UTC), по времени. */
    fun frames(nowS: Long = System.currentTimeMillis() / 1000): List<Frame> {
        // папки по дням UTC; в первые 3 часа суток нужны и вчерашние кадры (как RE.fmiDays на сайте)
        val out = mutableListOf<Frame>()
        for (day in days(nowS)) {
            val pre = "$day/finrad/"
            val xml = String(bytes("$S3/?list-type=2&max-keys=1000&prefix=$pre"))
            for (m in Regex("<Key>([^<]+)</Key>").findAll(xml)) {
                val k = m.groupValues[1]
                if (!k.endsWith(SFX)) continue
                keyTime(k)?.let { out.add(Frame(k, it)) }
            }
        }
        return out.sortedBy { it.t }
    }

    /** Папки S3 «yyyy/MM/dd» (UTC), нужные для 3 часов истории — как RE.fmiDays. */
    fun days(nowS: Long): List<String> {
        val f = DateTimeFormatter.ofPattern("yyyy/MM/dd")
        val d = { s: Long -> LocalDateTime.ofEpochSecond(s, 0, ZoneOffset.UTC).format(f) }
        return if (Math.floorMod(nowS, 86400L) < 3 * 3600) listOf(d(nowS - 86400), d(nowS)) else listOf(d(nowS))
    }

    /** Время кадра из имени файла «…/202612011630_finland_…» (UTC) → unix-секунды. */
    fun keyTime(key: String): Long? {
        val s = key.substringAfterLast('/').take(12)
        if (s.length < 12 || !s.all { it.isDigit() }) return null
        return LocalDateTime.parse(s, DateTimeFormatter.ofPattern("yyyyMMddHHmm")).toEpochSecond(ZoneOffset.UTC)
    }

    /** Разобранный заголовок GeoTIFF (один IFD, 8 бит, плитки). */
    class Tiff(val w: Int, val h: Int, val tw: Int, val th: Int, val comp: Int, val pred: Int,
               val offs: LongArray, val cnts: LongArray, val x0: Double, val y1: Double, val rx: Double, val ry: Double) {
        val across = (w + tw - 1) / tw
    }

    fun parseHeader(buf: ByteArray, more: (Long, Int) -> ByteArray = { _, _ -> throw RuntimeException("TIFF header too long") }): Tiff {
        fun bb(a: ByteArray) = ByteBuffer.wrap(a).order(if (buf[0] == 'I'.code.toByte()) ByteOrder.LITTLE_ENDIAN else ByteOrder.BIG_ENDIAN)
        val b = bb(buf)
        if (b.getShort(2).toInt() != 42) throw RuntimeException("not a classic TIFF")
        val ifd = b.getInt(4).toLong() and 0xffffffffL
        val n = b.getShort(ifd.toInt()).toInt() and 0xffff
        val size = mapOf(1 to 1, 2 to 1, 3 to 2, 4 to 4, 5 to 8, 11 to 4, 12 to 8, 16 to 8)
        // значения тега: если не помещаются в 4 байта — по смещению (догружаем, если вне буфера)
        fun values(at: Int): DoubleArray {
            val type = b.getShort(at + 2).toInt(); val cnt = b.getInt(at + 4); val sz = size[type] ?: 1
            val len = cnt * sz
            val src: ByteBuffer; val base: Int
            if (len <= 4) { src = b; base = at + 8 } else {
                val off = b.getInt(at + 8).toLong() and 0xffffffffL
                if (off + len <= buf.size) { src = b; base = off.toInt() } else { src = bb(more(off, len)); base = 0 }
            }
            return DoubleArray(cnt) { i ->
                val p = base + i * sz
                when (type) {
                    3 -> (src.getShort(p).toInt() and 0xffff).toDouble()
                    4 -> (src.getInt(p).toLong() and 0xffffffffL).toDouble()
                    16 -> src.getLong(p).toDouble()
                    12 -> src.getDouble(p)
                    else -> (src.get(p).toInt() and 255).toDouble()
                }
            }
        }
        val tags = HashMap<Int, DoubleArray>()
        for (i in 0 until n) {
            val at = ifd.toInt() + 2 + 12 * i
            val tag = b.getShort(at).toInt() and 0xffff
            if (tag in setOf(256, 257, 258, 259, 317, 322, 323, 324, 325, 33550, 33922)) tags[tag] = values(at)
        }
        fun one(t: Int, d: Int = -1) = tags[t]?.get(0)?.toInt() ?: d
        if (one(258) != 8) throw RuntimeException("FMI: expected 8-bit")
        val scale = tags[33550] ?: throw RuntimeException("no pixel scale"); val tie = tags[33922] ?: throw RuntimeException("no tiepoint")
        return Tiff(one(256), one(257), one(322), one(323), one(259, 1), one(317, 1),
            tags[324]!!.map { it.toLong() }.toLongArray(), tags[325]!!.map { it.toLong() }.toLongArray(),
            tie[3] - tie[0] * scale[0], tie[4] + tie[1] * scale[1], scale[0], scale[1])
    }

    /** TIFF LZW (MSB, «ранняя смена» ширины кода). */
    fun lzw(src: ByteArray, outSize: Int): ByteArray {
        val out = ByteArray(outSize); var op = 0
        val prefix = IntArray(4096); val suffix = ByteArray(4096); val len = IntArray(4096)
        for (i in 0 until 256) { prefix[i] = -1; suffix[i] = i.toByte(); len[i] = 1 }
        var next = 258; var bits = 9; var pos = 0L; var old = -1
        val total = src.size.toLong() * 8
        fun read(): Int {
            if (pos + bits > total) return 257
            var v = 0
            for (k in 0 until bits) { val p = pos + k; v = (v shl 1) or ((src[(p shr 3).toInt()].toInt() shr (7 - (p and 7).toInt())) and 1) }
            pos += bits; return v
        }
        fun emit(code: Int): Byte { // пишет строку кода, возвращает её первый байт
            val l = len[code]; var c = code; var i = op + l - 1
            while (c >= 0) { if (i < outSize) out[i] = suffix[c]; i--; c = prefix[c] }
            op += l
            var f = code; while (prefix[f] >= 0) f = prefix[f]
            return suffix[f]
        }
        while (op < outSize) {
            val code = read()
            if (code == 257) break
            if (code == 256) { next = 258; bits = 9; old = -1; continue }
            if (old < 0) { emit(code); old = code; continue }
            val first: Byte
            if (code < next) { first = emit(code) } else {
                // код ещё не в словаре: строка old + первый байт old
                val f = emit(old); if (op < outSize) out[op] = f; op++; first = f
            }
            if (next < 4096) { prefix[next] = old; suffix[next] = first; len[next] = len[old] + 1; next++ }
            if (next >= (1 shl bits) - 1 && bits < 12) bits++
            old = code
        }
        return out
    }

    /** Значения пикселей (0…255; 255 — вне зоны) в точках [lat, lon]; step — шаг чтения, как readRasters на сайте. */
    fun sample(key: String, pts: Array<DoubleArray>, step: Int, fetch: (String, String) -> ByteArray = ::bytes): IntArray {
        val url = "$S3/$key"
        val head = fetch(url, "0-16383")
        val tf = parseHeader(head) { off, len -> fetch(url, "$off-${off + len - 1}") }
        val xy = pts.map { val p = RadarEngine.tm35(it[0], it[1]); doubleArrayOf((p[0] - tf.x0) / tf.rx, (tf.y1 - p[1]) / tf.ry) }
        var x0 = Double.MAX_VALUE; var y0 = Double.MAX_VALUE; var x1 = -Double.MAX_VALUE; var y1 = -Double.MAX_VALUE
        for (p in xy) { x0 = min(x0, p[0]); y0 = min(y0, p[1]); x1 = max(x1, p[0]); y1 = max(y1, p[1]) }
        val X0 = max(0, floor(x0).toInt()); val Y0 = max(0, floor(y0).toInt())
        val X1 = min(tf.w, ceil(x1).toInt() + 1); val Y1 = min(tf.h, ceil(y1).toInt() + 1)
        val out = IntArray(pts.size) { 255 }
        if (X1 <= X0 || Y1 <= Y0) return out
        val inW = X1 - X0; val inH = Y1 - Y0
        val W = max(1, (inW.toDouble() / step).roundToInt()); val H = max(1, (inH.toDouble() / step).roundToInt())
        // нужные плитки: по одной Range-запросу на ряд плиток
        val tx0 = X0 / tf.tw; val tx1 = (X1 - 1) / tf.tw; val ty0 = Y0 / tf.th; val ty1 = (Y1 - 1) / tf.th
        val tiles = HashMap<Int, ByteArray>()
        for (ty in ty0..ty1) {
            val ids = (tx0..tx1).map { ty * tf.across + it }
            val from = ids.minOf { tf.offs[it] }; val to = ids.maxOf { tf.offs[it] + tf.cnts[it] }
            val row = fetch(url, "$from-${to - 1}")
            for (id in ids) {
                val s = (tf.offs[id] - from).toInt(); val raw = row.copyOfRange(s, s + tf.cnts[id].toInt())
                var px = when (tf.comp) { 1 -> raw; 5 -> lzw(raw, tf.tw * tf.th); else -> throw RuntimeException("FMI: compression ${tf.comp}") }
                if (tf.pred == 2) { px = px.copyOf(); for (r in 0 until tf.th) for (c in 1 until tf.tw) px[r * tf.tw + c] = (px[r * tf.tw + c] + px[r * tf.tw + c - 1]).toByte() }
                tiles[id] = px
            }
        }
        fun pixel(x: Int, y: Int): Int {
            val t = tiles[(y / tf.th) * tf.across + x / tf.tw] ?: return 255
            return t[(y % tf.th) * tf.tw + x % tf.tw].toInt() and 255
        }
        // как resampleNearest в geotiff.js
        val relX = inW.toDouble() / W; val relY = inH.toDouble() / H
        for (i in xy.indices) {
            val px = floor((xy[i][0] - X0) * W / inW).toInt(); val py = floor((xy[i][1] - Y0) * H / inH).toInt()
            if (px < 0 || py < 0 || px >= W || py >= H) continue
            val cx = min(jsRound(relX * px), inW - 1); val cy = min(jsRound(relY * py), inH - 1)
            out[i] = pixel(X0 + cx, Y0 + cy)
        }
        return out
    }
    private fun jsRound(v: Double) = floor(v + 0.5).toInt()

    /** Сетка классов вокруг места (как fiGrid на сайте: чтение с шагом 1 км). */
    fun grid(key: String, lat: Double, lon: Double): ByteArray {
        val (pts, _) = RadarEngine.gridPts(lat, lon)
        val v = sample(key, pts, 4)
        return ByteArray(v.size) { RadarEngine.fiPixelCls(v[it]).toByte() }
    }

}
