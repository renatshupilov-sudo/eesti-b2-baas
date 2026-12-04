package ee.ilm.pogoda

import android.app.Activity
import android.content.Intent
import android.os.Bundle
import android.provider.AlarmClock

/**
 * Нажатие на часы виджета. Виджет открывает этот невидимый экран своего приложения (это разрешено всегда),
 * а он уже — список будильников. Если «Часы» не отвечают на стандартное действие, пробуем известные
 * приложения часов. Экран сразу закрывается и не остаётся в списке недавних.
 */
class ClockActivity : Activity() {
    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        val tries = buildList {
            add(Intent(AlarmClock.ACTION_SHOW_ALARMS))
            for (pkg in CLOCK_APPS) packageManager.getLaunchIntentForPackage(pkg)?.let { add(it) }
            add(Intent(AlarmClock.ACTION_SET_ALARM))
        }
        for (i in tries) {
            try { startActivity(i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); break } catch (e: Exception) {}
        }
        finish()
    }

    companion object {
        private val CLOCK_APPS = listOf(
            "com.google.android.deskclock", "com.android.deskclock", "com.sec.android.app.clockpackage",
            "com.oneplus.deskclock", "com.coloros.alarmclock", "com.miui.clock")
    }
}
