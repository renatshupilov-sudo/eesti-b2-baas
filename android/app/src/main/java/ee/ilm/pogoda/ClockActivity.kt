package ee.ilm.pogoda

import android.app.Activity
import android.app.ActivityOptions
import android.app.AlarmManager
import android.content.Context
import android.content.Intent
import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.provider.AlarmClock
import android.widget.Toast

/**
 * Нажатие на часы виджета. Виджет открывает этот невидимый экран своего приложения (это разрешено везде —
 * так же открываются настройки по ⚙), а он по очереди пробует открыть будильник.
 *
 * Некоторые оболочки (ColorOS/OxygenOS, MIUI) молча не дают открыть чужое приложение: startActivity
 * не падает, но ничего не происходит. Поэтому после каждой попытки ждём: если наш экран не ушёл
 * на задний план — «Часы» не открылись, пробуем следующий способ. Если не сработал ни один — подсказка.
 */
class ClockActivity : Activity() {
    private val h = Handler(Looper.getMainLooper())
    private var left = 0
    private var tries: List<() -> Unit> = emptyList()
    private var gone = false

    override fun attachBaseContext(base: Context) = super.attachBaseContext(Lang.wrap(base))

    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        val am = getSystemService(Context.ALARM_SERVICE) as AlarmManager
        val show = am.nextAlarmClock?.showIntent
        tries = buildList {
            // 1) ссылка, которую сами «Часы» оставили для ближайшего будильника
            if (show != null) add {
                val o = if (Build.VERSION.SDK_INT >= 34) ActivityOptions.makeBasic()
                    .setPendingIntentBackgroundActivityStartMode(ActivityOptions.MODE_BACKGROUND_ACTIVITY_START_ALLOWED).toBundle() else null
                show.send(this@ClockActivity, 0, null, null, null, null, o)
            }
            // 2) стандартное действие «показать будильники»
            add { startActivity(Intent(AlarmClock.ACTION_SHOW_ALARMS).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)) }
            // 3) приложения часов разных производителей — просто открыть
            for (pkg in CLOCK_APPS) packageManager.getLaunchIntentForPackage(pkg)?.let { li ->
                add { startActivity(li.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)) }
            }
        }
        next()
    }

    private fun next() {
        if (gone || isFinishing) return
        if (left >= tries.size) {
            Toast.makeText(applicationContext, getString(R.string.clock_fail, getString(R.string.app_name)), Toast.LENGTH_LONG).show()
            finish(); return
        }
        val t = tries[left++]
        try { t() } catch (e: Exception) { next(); return }
        h.postDelayed({ next() }, 900)
    }

    // «Часы» открылись поверх — дело сделано
    override fun onPause() { super.onPause(); gone = true; h.removeCallbacksAndMessages(null); finish() }

    companion object {
        private val CLOCK_APPS = listOf(
            "com.coloros.alarmclock", "com.oplus.alarmclock", "com.oneplus.deskclock",
            "com.google.android.deskclock", "com.android.deskclock", "com.sec.android.app.clockpackage", "com.miui.clock")
    }
}
