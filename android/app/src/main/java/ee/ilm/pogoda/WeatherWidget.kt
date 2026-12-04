package ee.ilm.pogoda

import android.app.AlarmManager
import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.provider.AlarmClock
import android.view.View
import android.widget.RemoteViews
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.TimeZone

class WeatherWidget : AppWidgetProvider() {

    override fun onUpdate(ctx: Context, mgr: AppWidgetManager, ids: IntArray) {
        ids.forEach { render(ctx, mgr, it) }
        scheduleMidnight(ctx)
        WeatherWorker.schedule(ctx)
        // прогноз старше 30 минут — обновить сразу
        if (System.currentTimeMillis() - Prefs(ctx).forecastAt > 30 * 60 * 1000L) WeatherWorker.runNow(ctx)
    }

    override fun onReceive(ctx: Context, intent: Intent) {
        super.onReceive(ctx, intent)
        when (intent.action) {
            AlarmManager.ACTION_NEXT_ALARM_CLOCK_CHANGED,
            Intent.ACTION_LOCALE_CHANGED, Intent.ACTION_TIMEZONE_CHANGED, Intent.ACTION_TIME_CHANGED, ACTION_DATE -> renderAll(ctx)
        }
    }

    // виджет растянули или сжали — подобрать макет (обычный или крупный)
    override fun onAppWidgetOptionsChanged(ctx: Context, mgr: AppWidgetManager, id: Int, opts: android.os.Bundle) {
        render(ctx, mgr, id)
    }

    override fun onDeleted(ctx: Context, ids: IntArray) {
        val p = Prefs(ctx)
        ids.forEach { p.deleteWidget(it) }
    }

    // без виджетов фоновое обновление нужно только для уведомлений
    override fun onDisabled(ctx: Context) { if (!Prefs(ctx).notify) WeatherWorker.cancel(ctx) }

    companion object {
        private val TEXT_IDS = intArrayOf(R.id.alarm, R.id.w_icon, R.id.w_temp, R.id.w_place, R.id.w_hilo, R.id.summary, R.id.wind)
        private val H_T = intArrayOf(R.id.h0_t, R.id.h1_t, R.id.h2_t, R.id.h3_t, R.id.h4_t, R.id.h5_t)
        private val H_I = intArrayOf(R.id.h0_i, R.id.h1_i, R.id.h2_i, R.id.h3_i, R.id.h4_i, R.id.h5_i)
        private val H_V = intArrayOf(R.id.h0_v, R.id.h1_v, R.id.h2_v, R.id.h3_v, R.id.h4_v, R.id.h5_v)

        /** «−3» без знака градуса — чтобы «макс/мин» помещались в узкую ячейку. */
        private fun shortT(v: Double): String = fmtTemp(v).removeSuffix("°")

        private const val ACTION_DATE = "ee.ilm.pogoda.DATE"

        fun renderAll(ctx: Context) {
            val mgr = AppWidgetManager.getInstance(ctx)
            val ids = mgr.getAppWidgetIds(ComponentName(ctx, WeatherWidget::class.java))
            ids.forEach { render(ctx, mgr, it) }
            if (ids.isNotEmpty()) scheduleMidnight(ctx)
        }

        /** Дата пишется самим приложением (на выбранном языке), поэтому в полночь виджет перерисовывается. */
        private fun scheduleMidnight(ctx: Context) {
            val c = java.util.Calendar.getInstance().apply {
                add(java.util.Calendar.DAY_OF_YEAR, 1)
                set(java.util.Calendar.HOUR_OF_DAY, 0); set(java.util.Calendar.MINUTE, 0); set(java.util.Calendar.SECOND, 5); set(java.util.Calendar.MILLISECOND, 0)
            }
            val pi = PendingIntent.getBroadcast(ctx, 3, Intent(ctx, WeatherWidget::class.java).setAction(ACTION_DATE),
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
            val am = ctx.getSystemService(Context.ALARM_SERVICE) as AlarmManager
            am.setWindow(AlarmManager.RTC, c.timeInMillis, 60 * 1000L, pi)
        }

        /** «Пн, 1 декабря» / «Esmaspäev, 1. detsember» — без TextClock: он берёт язык телефона, а не выбранный. */
        fun dateText(ctx: Context, d: Date = Date()): String {
            val loc = Lang.locale(ctx)
            val s = SimpleDateFormat(if (loc.language == "et") "EEEE, d. MMMM" else "EEE, d MMMM", loc).format(d)
            return s.replaceFirstChar { it.titlecase(loc) }
        }

        /**
         * Крупный макет — только если он точно помещается по высоте (иначе обрежется снизу).
         * Высоту сообщает рабочий стол; учитываем масштаб шрифта телефона: при крупном шрифте
         * обычный макет и так заполняет виджет.
         */
        private fun fitsBig(ctx: Context, id: Int): Boolean {
            val o = AppWidgetManager.getInstance(ctx).getAppWidgetOptions(id) ?: return false
            val portrait = ctx.resources.configuration.orientation != android.content.res.Configuration.ORIENTATION_LANDSCAPE
            val h = o.getInt(if (portrait) AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT else AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT)
            if (h <= 0) return false
            val f = ctx.resources.configuration.fontScale
            // крупный макет при шрифте 100%: ~250 dp (отступы 22 + время с датой и будильником ~132 + ряд ~70 + нижняя строка ~25)
            return h >= 30 + 225 * f
        }

        fun render(ctx: Context, mgr: AppWidgetManager, id: Int) {
            mgr.updateAppWidget(id, build(Lang.wrap(ctx), id))
        }

        /** Собирает вид виджета. Используется и для превью в настройках. */
        fun build(ctx: Context, id: Int, override: WidgetLook? = null): RemoteViews {
            val prefs = Prefs(ctx)
            val look = override ?: WidgetLook(prefs.alpha(id), prefs.light(id), prefs.showAlarm(id), prefs.showHours(id), prefs.seconds(id), prefs.byDays(id))
            val big = override == null && fitsBig(ctx, id)
            val v = RemoteViews(ctx.packageName, when {
                big && look.light -> R.layout.widget_light_big
                big -> R.layout.widget_dark_big
                look.light -> R.layout.widget_light
                else -> R.layout.widget_dark
            })

            // фон: цвет и прозрачность (0% — сплошной, 100% — только текст)
            v.setInt(R.id.bg, "setColorFilter", if (look.light) 0xFFF4F5F7.toInt() else 0xFF172034.toInt())
            v.setInt(R.id.bg, "setImageAlpha", Math.round(255 * (100 - look.alpha) / 100f))

            v.setTextViewText(R.id.date, dateText(ctx))

            // секунды
            v.setViewVisibility(R.id.clock, if (look.seconds) View.GONE else View.VISIBLE)
            v.setViewVisibility(R.id.clock_sec, if (look.seconds) View.VISIBLE else View.GONE)

            // ближайший будильник из приложения «Часы»
            val am = ctx.getSystemService(Context.ALARM_SERVICE) as AlarmManager
            val next = am.nextAlarmClock
            if (look.alarm && next != null) {
                // по-эстонски сокращение дня — одна буква («K»), поэтому полностью: «07:03 · kolmapäev»
                val f = SimpleDateFormat(if (Lang.code(ctx) == "et") "HH:mm · EEEE" else "HH:mm · EE", Lang.locale(ctx))
                v.setTextViewText(R.id.alarm, "⏰ " + f.format(Date(next.triggerTime)))
                v.setViewVisibility(R.id.alarm, View.VISIBLE)
            } else {
                v.setViewVisibility(R.id.alarm, View.GONE)
            }

            // нажатие на часы → будильник; на остальное → приложение
            // через свой невидимый экран: некоторые оболочки (MIUI/HyperOS и др.) не дают виджету
            // напрямую открыть чужое приложение, пока ему не разрешён запуск в фоне
            val alarmIntent = Intent(ctx, ClockActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            val flags = PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            // ClockActivity сама пробует ссылку будильника, стандартное действие и приложения часов.
            // Назначаем и на область, и на каждую строку — на случай, если рабочий стол не передаёт касание родителю.
            val clockPi = PendingIntent.getActivity(ctx, 1, alarmIntent, flags)
            for (cid in intArrayOf(R.id.clock_hit, R.id.clock_area, R.id.clock, R.id.clock_sec, R.id.date, R.id.alarm)) v.setOnClickPendingIntent(cid, clockPi)
            // ⚙ — настройки именно этого виджета
            val cfgIntent = Intent(ctx, WidgetConfigActivity::class.java)
                .putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, id)
                .setData(android.net.Uri.parse("widget://config/$id"))
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            v.setOnClickPendingIntent(R.id.cfg, PendingIntent.getActivity(ctx, 1000 + id, cfgIntent, flags))
            val appIntent = Intent(ctx, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            val appPi = PendingIntent.getActivity(ctx, 2, appIntent, flags)
            v.setOnClickPendingIntent(R.id.weather_area, appPi)
            v.setOnClickPendingIntent(R.id.hours, appPi)
            v.setOnClickPendingIntent(R.id.bottom, appPi)
            v.setOnClickPendingIntent(R.id.warn, appPi)

            // погода
            v.setViewVisibility(R.id.hours, if (look.hours) View.VISIBLE else View.GONE)
            val json = prefs.forecastJson
            val fc = try { json?.let { Forecast(it, ctx) } } catch (e: Exception) { null }
            if (fc == null) {
                v.setTextViewText(R.id.w_icon, "")
                v.setTextViewText(R.id.w_temp, "—")
                v.setTextViewText(R.id.w_place, prefs.placeName() ?: ctx.getString(R.string.narva))
                v.setTextViewText(R.id.w_hilo, "")
                v.setTextViewText(R.id.summary, ctx.getString(if (json == null) R.string.loading else R.string.no_data))
                v.setTextViewText(R.id.wind, "")
                v.setViewVisibility(R.id.warn, View.GONE)
                H_T.indices.forEach { v.setTextViewText(H_T[it], ""); v.setTextViewText(H_I[it], ""); v.setTextViewText(H_V[it], "") }
                return v
            }
            val tz = TimeZone.getTimeZone(fc.tz)
            val hm = SimpleDateFormat("HH:mm", Lang.locale(ctx)).apply { timeZone = tz }
            val hh = SimpleDateFormat("HH", Lang.locale(ctx)).apply { timeZone = tz }
            v.setTextViewText(R.id.w_icon, wmoIcon(fc.code))
            // температура: свежее измерение станции ≤ 30 км, иначе модель; источник и возраст — под температурой
            val nowS0 = System.currentTimeMillis() / 1000
            val st = prefs.station(nowS0)
            val place = prefs.placeName() ?: ctx.getString(R.string.narva)
            v.setTextViewText(R.id.w_temp, fmtTemp(st?.t ?: fc.temp))
            v.setTextViewText(R.id.w_place, if (st != null)
                ctx.getString(R.string.st_line, place, st.name, Math.round(st.km).toInt(), Math.max(0L, (nowS0 - st.at) / 60).toInt())
                else ctx.getString(R.string.model_line, place))
            v.setTextViewText(R.id.w_hilo, if (fc.tmax != null && fc.tmin != null) "↑ ${fmtTemp(fc.tmax)} ↓ ${fmtTemp(fc.tmin)}" else "")
            // строка об осадках: свежая оценка радаров точнее модели на ближайшие 2 часа (интервал, как на сайте)
            val nowS = System.currentTimeMillis() / 1000
            val now = nowS
            val rad = prefs.nowcast()
            val summary = when {
                rad != null && rad.st == "wet" -> ctx.getString(R.string.radar_now)
                rad != null && rad.st == "arr" && rad.arrTo > nowS ->
                    if (rad.open) ctx.getString(R.string.radar_range_open, hm.format(Date(maxOf(rad.arrFrom, nowS) * 1000)))
                    else ctx.getString(R.string.radar_range, hm.format(Date(maxOf(rad.arrFrom, nowS) * 1000)), hm.format(Date(rad.arrTo * 1000)))
                else -> fc.summary { hm.format(Date(it * 1000)) }
            }
            // официальное предупреждение — в начале нижней строки, выделено цветом (так виджет не становится выше)
            val w = prefs.warning()
            v.setViewVisibility(R.id.warn, View.GONE)
            if (w != null) {
                val head = "⚠️ " + EeApi.warnCategory(w.first, Lang.code(ctx)).replaceFirstChar { it.uppercase() }
                val sp = android.text.SpannableString("$head · $summary")
                val col = if (look.light) 0xFFB45309.toInt() else 0xFFFFD57A.toInt()
                sp.setSpan(android.text.style.ForegroundColorSpan(col), 0, head.length, 0)
                sp.setSpan(android.text.style.StyleSpan(android.graphics.Typeface.BOLD), 0, head.length, 0)
                v.setTextViewText(R.id.summary, sp)
            } else {
                v.setTextViewText(R.id.summary, summary)
            }
            v.setTextViewText(R.id.wind, "💨 " + ctx.getString(R.string.wind_ms, Math.round(fc.wind).toInt()))

            if (look.days) {
                // 6 дней: сегодня и следующие — «пн», значок, максимум/минимум
                val dn = SimpleDateFormat("EE", Lang.locale(ctx)).apply { timeZone = tz }
                val today = fc.days.indexOfLast { it.time <= now + 60 }.coerceAtLeast(0)
                for (k in 0 until 6) {
                    val d = fc.days.getOrNull(today + k)
                    if (d == null) { v.setTextViewText(H_T[k], ""); v.setTextViewText(H_I[k], ""); v.setTextViewText(H_V[k], ""); continue }
                    v.setTextViewText(H_T[k], if (k == 0) ctx.getString(R.string.today) else dn.format(Date(d.time * 1000 + 12 * 3600 * 1000L)).trimEnd('.'))
                    v.setTextViewText(H_I[k], wmoIcon(d.code))
                    v.setTextViewText(H_V[k], shortT(d.max) + "/" + shortT(d.min))
                }
                return v
            }
            // 6 часов: «сейчас» и следующие
            var start = 0
            for (i in fc.hours.indices) if (fc.hours[i].first <= now) start = i
            for (k in 0 until 6) {
                val h = fc.hours.getOrNull(start + k)
                if (h == null) { v.setTextViewText(H_T[k], ""); v.setTextViewText(H_I[k], ""); v.setTextViewText(H_V[k], ""); continue }
                v.setTextViewText(H_T[k], if (k == 0) ctx.getString(R.string.now) else hh.format(Date(h.first * 1000)))
                v.setTextViewText(H_I[k], wmoIcon(h.second))
                v.setTextViewText(H_V[k], fmtTemp(if (k == 0) (st?.t ?: fc.temp) else h.third))
            }
            return v
        }
    }
}

/** Внешний вид виджета: прозрачность в процентах, светлый фон, что показывать. */
data class WidgetLook(val alpha: Int, val light: Boolean, val alarm: Boolean, val hours: Boolean, val seconds: Boolean, val days: Boolean = false)
