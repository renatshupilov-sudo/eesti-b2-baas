package ee.ilm.pogoda

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

/** Те же правила, что в weather/tests/stations.test.js. */
class StationsTest {
    private val H6 = 1796191200L            // 2026-12-02 06:00 UTC
    private val H5 = H6 - 3600
    private val NOW = H6 + 20 * 60

    private fun row(id: Int, name: String, lat: Double, lon: Double, time: String, t: String?, aeg: String? = null) =
        """{"type":"Feature","geometry":{"type":"Point","coordinates":[$lon,$lat]},"properties":{"ID":$id,"Jaam":"$name","tyyp":"AJ","Time":"$time","tains":${t ?: "null"},"tains_aeg":${aeg?.let { "\"$it\"" } ?: "null"}}}"""

    @Test fun eeNewHourEmptyKeepsPreviousWithItsTime() {
        val j = """{"features":[${row(55, "Narva", 59.39, 28.11, "2026-12-02T06:00:00Z", null)},${row(55, "Narva", 59.39, 28.11, "2026-12-02T05:00:00Z", "1.5")}]}"""
        val l = Stations.parseEE(j)
        assertEquals(1, l.size)
        assertEquals(1.5, l[0].t, 1e-9)
        assertEquals(H5, l[0].at)
    }

    @Test fun eeCommaDecimalAndOwnMeasurementTime() {
        val j = """{"features":[${row(1, "A", 59.0, 25.0, "2026-12-02T06:00:00Z", "\"2,25\"", "2026-12-02 06:02:00")}]}"""
        val o = Stations.parseEE(j)[0]
        assertEquals(2.25, o.t, 1e-9)
        assertEquals(H6 + 120, o.at)
    }

    @Test fun pickNearestFreshWithin30km() {
        val list = listOf(
            Stations.Obs("ee", "old", 59.378, 28.19, 1.0, NOW - 200 * 60, 1.0),
            Stations.Obs("ee", "ok", 59.45, 28.19, 2.0, NOW - 20 * 60, 1.0),
            Stations.Obs("ee", "far", 59.9, 28.19, 3.0, NOW - 20 * 60, 1.0),
        )
        assertEquals("ok", Stations.pick(list, 59.3772, 28.1903, NOW)?.name)
        assertNull(Stations.pick(list.filter { it.name == "far" }, 59.3772, 28.1903, NOW))
    }

    @Test fun fmiStaleAfter40min() {
        val o = Stations.Obs("fi", "Kaisaniemi", 60.175, 24.944, 6.8, NOW - 45 * 60, 1.0)
        assertNull(Stations.pick(listOf(o), 60.1699, 24.9384, NOW))
    }

    @Test fun fmiParseNaNIsMissing() {
        val xml = """<gml:Point gml:id="point-100971" srsName="x" srsDimension="2"><gml:name>Helsinki Kaisaniemi</gml:name><gml:pos>60.17523 24.94459 </gml:pos></gml:Point>
<gmlcov:positions>
60.17523 24.94459 ${NOW - 1200}
60.17523 24.94459 ${NOW - 600}
</gmlcov:positions>
<gml:doubleOrNilReasonTupleList>
6.5
NaN
</gml:doubleOrNilReasonTupleList>"""
        val l = Stations.parseFI(xml)
        assertEquals(1, l.size)
        assertEquals("Helsinki Kaisaniemi", l[0].name)
        assertEquals(6.5, l[0].t, 1e-9)            // NaN не превращается в 0 и не затирает прошлое измерение
        assertEquals(NOW - 1200, l[0].at)
    }

    @Test fun eeTimeFormats() {
        assertEquals(H6, Stations.eeTime("2026-12-02 06:00:00"))
        assertEquals(H6, Stations.eeTime("2026-12-02T06:00:00Z"))
        assertNull(Stations.eeTime(null))
        assertNull(Stations.eeTime("null"))
    }
}
