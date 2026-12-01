package ee.ilm.pogoda

import android.content.Context
import android.content.res.Configuration
import java.util.Locale

/**
 * Язык виджета и уведомлений — тот же, что выбран кнопкой ET/RU на сайте в приложении.
 * Пока выбора не было — язык телефона (эстонский, иначе русский, как раньше).
 */
object Lang {
    fun code(ctx: Context): String = Prefs(ctx).lang ?: if (Locale.getDefault().language == "et") "et" else "ru"
    fun locale(ctx: Context): Locale = Locale(code(ctx))

    /** Context с выбранным языком для строк ресурсов. */
    fun wrap(ctx: Context): Context {
        val loc = locale(ctx)
        if (ctx.resources.configuration.locales[0].language == loc.language) return ctx
        val cfg = Configuration(ctx.resources.configuration)
        cfg.setLocale(loc)
        return ctx.createConfigurationContext(cfg)
    }
}
