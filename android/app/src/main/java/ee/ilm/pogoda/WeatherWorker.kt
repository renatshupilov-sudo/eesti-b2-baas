package ee.ilm.pogoda

import android.content.Context
import androidx.work.Constraints
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.ExistingWorkPolicy
import androidx.work.NetworkType
import androidx.work.OneTimeWorkRequestBuilder
import androidx.work.PeriodicWorkRequestBuilder
import androidx.work.WorkManager
import androidx.work.Worker
import androidx.work.WorkerParameters
import java.util.concurrent.TimeUnit

/** Фоновое обновление прогноза раз в 30 минут (когда есть интернет). */
class WeatherWorker(ctx: Context, params: WorkerParameters) : Worker(ctx, params) {

    override fun doWork(): Result {
        val prefs = Prefs(applicationContext)
        return try {
            prefs.dropLegacy()
            val lat = prefs.lat(); val lon = prefs.lon()
            prefs.forecastJson = WeatherApi.fetch(lat, lon)
            // Эстония: официальное предупреждение Keskkonnaagentuur (ошибки здесь не мешают прогнозу)
            if (EeApi.inEstonia(lat, lon)) {
                try { prefs.saveWarning(EeApi.warning(lat, lon)) } catch (e: Exception) { }
            } else prefs.clearEe()
            // метеостанция для температуры «сейчас»; при ошибке сети остаётся прежнее измерение (виджет сам проверит его возраст)
            try { prefs.saveStation(Stations.fetch(lat, lon)) } catch (e: Exception) { }
            // радары Эстонии и Финляндии — тот же расчёт, что на сайте (Nowcast сам отмечает ошибки источников)
            try {
                val nc = Nowcast.run(lat, lon, cacheDir = java.io.File(applicationContext.cacheDir, "radar"))
                prefs.saveNowcast(Nowcast.toJson(nc))
                val k = String.format(java.util.Locale.US, "%.2f,%.2f", lat, lon)
                prefs.diag = Nowcast.diagUpdate(prefs.diag, k, prefs.placeName() ?: if (prefs.useGps) null else "Narva", nc)
            } catch (e: Exception) { }
            WeatherWidget.renderAll(applicationContext)
            try { Notifier.check(applicationContext, org.json.JSONObject(prefs.forecastJson ?: "{}").optString("timezone", null)) } catch (e: Exception) { }
            Result.success()
        } catch (e: Exception) {
            WeatherWidget.renderAll(applicationContext)
            if (runAttemptCount < 3) Result.retry() else Result.failure()
        }
    }

    companion object {
        private const val PERIODIC = "weather-periodic"
        private const val ONCE = "weather-now"
        private val NET = Constraints.Builder().setRequiredNetworkType(NetworkType.CONNECTED).build()

        fun schedule(ctx: Context) {
            val req = PeriodicWorkRequestBuilder<WeatherWorker>(30, TimeUnit.MINUTES).setConstraints(NET).build()
            WorkManager.getInstance(ctx).enqueueUniquePeriodicWork(PERIODIC, ExistingPeriodicWorkPolicy.KEEP, req)
        }

        fun runNow(ctx: Context) {
            val req = OneTimeWorkRequestBuilder<WeatherWorker>().setConstraints(NET).build()
            WorkManager.getInstance(ctx).enqueueUniqueWork(ONCE, ExistingWorkPolicy.REPLACE, req)
        }

        fun cancel(ctx: Context) {
            WorkManager.getInstance(ctx).cancelUniqueWork(PERIODIC)
        }
    }
}
