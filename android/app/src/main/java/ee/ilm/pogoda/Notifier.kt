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
 * Уведомления без сервера: фоновое обновление (раз в 30 минут) смотрит радар Keskkonnaagentuur
 * и официальные предупреждения и сообщает о новом событии один раз.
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
    fun check(ctx: Context, tz: String?) {
        val prefs = Prefs(ctx)
        if (!prefs.notify || !allowed(ctx)) return
        val now = System.currentTimeMillis() / 1000
        val place = prefs.placeName() ?: ctx.getString(R.string.narva)

        // осадки начнутся в ближайшие ~1,5 часа; не чаще одного раза в 3 часа (один «эпизод» дождя)
        val rad = prefs.radar()
        if (rad != null && !rad.first && rad.second > now && rad.second - now <= 95 * 60 && now - prefs.rainNotifiedAt > 3 * 3600) {
            val hm = SimpleDateFormat("HH:mm", Locale.getDefault()).apply { tz?.let { timeZone = java.util.TimeZone.getTimeZone(it) } }
            val min = ((rad.second - now) / 60).coerceAtLeast(5)
            post(ctx, CH_RAIN, ID_RAIN, ctx.getString(R.string.n_rain_title, place),
                ctx.getString(R.string.n_rain_text, hm.format(Date(rad.second * 1000)), min.toInt()))
            prefs.rainNotifiedAt = now
        }
        // уже идёт — считаем эпизод начавшимся, чтобы не сообщать о нём позже
        if (rad != null && rad.first) prefs.rainNotifiedAt = maxOf(prefs.rainNotifiedAt, now - 2 * 3600)

        // официальное предупреждение: сообщаем, когда появилось новое (или сменилась категория)
        val w = prefs.warning()
        val key = w?.let { it.first + "|" + it.second }
        if (w != null && key != prefs.warnNotified) {
            val cat = EeApi.warnCategory(w.first).replaceFirstChar { it.uppercase() }
            post(ctx, CH_WARN, ID_WARN, ctx.getString(R.string.n_warn_title, cat), ctx.getString(R.string.n_warn_text, w.second))
        }
        prefs.warnNotified = key
    }
}
