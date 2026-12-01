package ee.ilm.pogoda

import android.Manifest
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/**
 * Уведомления без сервера: фоновое обновление (раз в 30 минут) смотрит общую оценку радаров
 * (Keskkonnaagentuur + FMI, как на сайте) и официальные предупреждения и сообщает о новом событии один раз.
 */
object Notifier {
    private const val CH_RAIN = "rain"
    private const val CH_WARN = "warn"
    private const val ID_RAIN = 10
    private const val ID_WARN = 11

    fun allowed(ctx: Context) = Build.VERSION.SDK_INT < 33 ||
        ctx.checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) == PackageManager.PERMISSION_GRANTED

    private fun channels(ctx: Context, nm: NotificationManager) {
        nm.createNotificationChannel(NotificationChannel(CH_RAIN, ctx.getString(R.string.ch_rain), NotificationManager.IMPORTANCE_DEFAULT))
        nm.createNotificationChannel(NotificationChannel(CH_WARN, ctx.getString(R.string.ch_warn), NotificationManager.IMPORTANCE_HIGH))
    }

    private fun post(ctx: Context, ch: String, id: Int, title: String, text: String) {
        val nm = ctx.getSystemService(NotificationManager::class.java) ?: return
        channels(ctx, nm)
        val pi = PendingIntent.getActivity(ctx, 3, Intent(ctx, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        val n = Notification.Builder(ctx, ch)
            .setSmallIcon(R.drawable.ic_notify)
            .setContentTitle(title)
            .setContentText(text)
            .setStyle(Notification.BigTextStyle().bigText(text))
            .setContentIntent(pi)
            .setAutoCancel(true)
            .build()
        try { nm.notify(id, n) } catch (e: SecurityException) { }
    }

    /** После обновления: начало осадков по радару и новое предупреждение. */
    fun check(ctx0: Context, tz: String?) {
        val ctx = Lang.wrap(ctx0)
        val prefs = Prefs(ctx)
        if (!prefs.notify || !allowed(ctx)) return
        val now = System.currentTimeMillis() / 1000
        val place = prefs.placeName() ?: ctx.getString(R.string.narva)

        // осадки начнутся в ближайшие ~1,5 часа (начало интервала); не чаще одного раза в 3 часа (один «эпизод» дождя)
        val rad = prefs.nowcast()
        if (rad != null && rad.st == "arr" && rad.arrTo > now && rad.arrFrom - now <= 90 * 60 && now - prefs.rainNotifiedAt > 3 * 3600) {
            val hm = SimpleDateFormat("HH:mm", Lang.locale(ctx)).apply { tz?.let { timeZone = java.util.TimeZone.getTimeZone(it) } }
            val a = ((rad.arrFrom - now) / 60).coerceAtLeast(0).toInt(); val b = ((rad.arrTo - now) / 60).toInt()
            val t1 = hm.format(Date(maxOf(rad.arrFrom, now) * 1000))
            val text = (if (rad.open) ctx.getString(R.string.n_rain_text_open, t1, a)
                        else ctx.getString(R.string.n_rain_text, t1, hm.format(Date(rad.arrTo * 1000)), a, b)) +
                (if (rad.sure) "" else " " + ctx.getString(R.string.n_rain_unsure))
            post(ctx, CH_RAIN, ID_RAIN, ctx.getString(R.string.n_rain_title, place), text)
            prefs.rainNotifiedAt = now
        }
        // уже идёт — считаем эпизод начавшимся, чтобы не сообщать о нём позже
        if (rad != null && rad.st == "wet") prefs.rainNotifiedAt = maxOf(prefs.rainNotifiedAt, now - 2 * 3600)

        // официальное предупреждение: сообщаем, когда появилось новое (или сменилась категория)
        val w = prefs.warning()
        val key = w?.let { it.first + "|" + it.second }
        if (w != null && key != prefs.warnNotified) {
            val cat = EeApi.warnCategory(w.first, Lang.code(ctx)).replaceFirstChar { it.uppercase() }
            post(ctx, CH_WARN, ID_WARN, ctx.getString(R.string.n_warn_title, cat), ctx.getString(R.string.n_warn_text, w.second))
        }
        prefs.warnNotified = key
    }
}
