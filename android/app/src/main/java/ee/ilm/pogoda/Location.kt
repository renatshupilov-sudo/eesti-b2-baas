package ee.ilm.pogoda

import android.Manifest
import android.content.Context
import android.content.pm.PackageManager
import android.location.Geocoder
import android.location.Location
import android.location.LocationManager
import android.os.Build
import java.util.Locale

/**
 * Местоположение берётся только когда приложение или настройки открыты (без доступа в фоне):
 * последние координаты сохраняются, и фоновое обновление прогноза использует их.
 */
object Loc {
    fun hasPermission(ctx: Context) =
        ctx.checkSelfPermission(Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED

    fun refresh(ctx: Context, done: (() -> Unit)? = null) {
        if (!hasPermission(ctx)) { done?.invoke(); return }
        val lm = ctx.getSystemService(Context.LOCATION_SERVICE) as LocationManager
        val best = try {
            lm.getProviders(true).mapNotNull { lm.getLastKnownLocation(it) }.maxByOrNull { it.time }
        } catch (e: SecurityException) { null }
        if (best != null) { save(ctx, best); done?.invoke(); return }
        // свежих координат нет — попросить одно определение
        val provider = listOf(LocationManager.NETWORK_PROVIDER, LocationManager.GPS_PROVIDER).firstOrNull { lm.isProviderEnabled(it) }
        if (provider == null || Build.VERSION.SDK_INT < 30) { done?.invoke(); return }
        try {
            lm.getCurrentLocation(provider, null, ctx.mainExecutor) { loc -> if (loc != null) save(ctx, loc); done?.invoke() }
        } catch (e: SecurityException) { done?.invoke() }
    }

    private fun save(ctx: Context, loc: Location) {
        val prefs = Prefs(ctx)
        prefs.saveLocation(loc.latitude, loc.longitude, prefs.placeName())
        // название города — в фоне, Geocoder может ходить в сеть
        Thread {
            val name = try {
                @Suppress("DEPRECATION")
                Geocoder(ctx, Locale.getDefault()).getFromLocation(loc.latitude, loc.longitude, 1)
                    ?.firstOrNull()?.let { it.locality ?: it.subAdminArea ?: it.adminArea }
            } catch (e: Exception) { null }
            if (name != null) {
                prefs.saveLocation(loc.latitude, loc.longitude, name)
                WeatherWidget.renderAll(ctx)
            }
        }.start()
    }
}
