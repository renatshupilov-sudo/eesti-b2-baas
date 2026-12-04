package ee.ilm.pogoda

import android.Manifest
import android.annotation.SuppressLint
import android.app.Activity
import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.webkit.GeolocationPermissions
import android.webkit.WebChromeClient
import android.webkit.WebResourceRequest
import android.webkit.WebView
import android.webkit.WebViewClient

/** Приложение = сайт погоды во весь экран (с работой без интернета через его сервис-воркер). */
class MainActivity : Activity() {
    private lateinit var web: WebView
    private var pendingGeo: Pair<String, GeolocationPermissions.Callback>? = null

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        web = WebView(this)
        web.settings.apply {
            javaScriptEnabled = true
            domStorageEnabled = true
            setGeolocationEnabled(true)
            // сайт узнаёт, что открыт в приложении (и прячет предложение скачать APK)
            val ver = try { packageManager.getPackageInfo(packageName, 0).versionName } catch (e: Exception) { null } ?: "1"
            userAgentString = "$userAgentString EestiIlmR/$ver" + if (BuildConfig.LITE) " EestiIlmRLite" else ""
        }
        // журнал прогнозов фоновых обновлений (для страницы ?diag, только чтение) и язык виджета
        web.addJavascriptInterface(object {
            @android.webkit.JavascriptInterface fun diag(): String = Prefs(this@MainActivity).diag ?: "[]"
            /** Язык, выбранный в настройках виджета ("" — не выбран): сайт берёт его, если сам язык ещё не выбирали. */
            @android.webkit.JavascriptInterface fun lang(): String = Prefs(this@MainActivity).lang ?: ""
            /** Кнопка ET/RU на сайте: тот же язык у виджета и уведомлений. */
            @android.webkit.JavascriptInterface fun setLang(l: String) {
                if (l != "et" && l != "ru") return
                val p = Prefs(this@MainActivity)
                if (p.lang == l) return
                p.lang = l
                WeatherWidget.renderAll(applicationContext)
            }
        }, "EestiIlmR")
        web.webViewClient = object : WebViewClient() {
            // ссылки на другие сайты (Open-Meteo, ilmateenistus.ee) — в браузере
            override fun shouldOverrideUrlLoading(view: WebView, req: WebResourceRequest): Boolean {
                val url = req.url.toString()
                if (url.startsWith(SITE_URL) && !url.endsWith(".apk")) return false
                startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url)))
                return true
            }
        }
        web.webChromeClient = object : WebChromeClient() {
            override fun onGeolocationPermissionsShowPrompt(origin: String, cb: GeolocationPermissions.Callback) {
                if (Loc.hasPermission(this@MainActivity)) cb.invoke(origin, true, false)
                else {
                    pendingGeo = origin to cb
                    requestPermissions(arrayOf(Manifest.permission.ACCESS_COARSE_LOCATION, Manifest.permission.ACCESS_FINE_LOCATION), 2)
                }
            }
        }
        // скачивание (новая версия APK) — через браузер, WebView сам файлы не скачивает
        web.setDownloadListener { url, _, _, _, _ -> startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url))) }
        setContentView(web)
        if (state != null) web.restoreState(state) else web.loadUrl(if (BuildConfig.LITE) "$SITE_URL?lite=1" else SITE_URL)

        // освежить координаты и прогноз для виджета, пока приложение открыто
        val prefs = Prefs(this)
        if (prefs.useGps) Loc.refresh(this)
        WeatherWorker.runNow(this)
        // фоновая проверка радара нужна и без виджета — ради уведомлений
        if (prefs.notify) WeatherWorker.schedule(this)
        // Android 13+: один раз спросить разрешение на уведомления (начало осадков, предупреждения)
        if (android.os.Build.VERSION.SDK_INT >= 33 && !prefs.askedNotify && !Notifier.allowed(this)) {
            prefs.askedNotify = true
            requestPermissions(arrayOf(Manifest.permission.POST_NOTIFICATIONS), 4)
        }
    }

    override fun onRequestPermissionsResult(code: Int, perms: Array<out String>, res: IntArray) {
        if (code == 4) return
        val ok = res.any { it == android.content.pm.PackageManager.PERMISSION_GRANTED }
        pendingGeo?.let { (origin, cb) -> cb.invoke(origin, ok, false) }
        pendingGeo = null
        if (ok) Loc.refresh(this)
    }

    override fun onSaveInstanceState(out: Bundle) {
        super.onSaveInstanceState(out)
        web.saveState(out)
    }

    @Deprecated("Back")
    override fun onBackPressed() {
        if (web.canGoBack()) web.goBack() else @Suppress("DEPRECATION") super.onBackPressed()
    }
}
