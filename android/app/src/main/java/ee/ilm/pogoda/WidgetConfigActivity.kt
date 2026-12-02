package ee.ilm.pogoda

import android.Manifest
import android.app.Activity
import android.appwidget.AppWidgetManager
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Color
import android.graphics.drawable.GradientDrawable
import android.content.Context
import android.os.Bundle
import android.view.Gravity
import android.view.View
import android.view.ViewGroup.LayoutParams.MATCH_PARENT
import android.view.ViewGroup.LayoutParams.WRAP_CONTENT
import android.widget.Button
import android.widget.FrameLayout
import android.widget.LinearLayout
import android.widget.RadioButton
import android.widget.RadioGroup
import android.widget.ScrollView
import android.widget.SeekBar
import android.widget.Switch
import android.widget.TextView
import android.widget.Toast

/** Настройки виджета: открываются при добавлении и долгим нажатием на виджет. */
class WidgetConfigActivity : Activity() {
    private var widgetId = AppWidgetManager.INVALID_APPWIDGET_ID
    private lateinit var preview: FrameLayout
    private lateinit var alphaLabel: TextView
    private lateinit var seek: SeekBar
    private lateinit var light: RadioButton
    private lateinit var swAlarm: Switch
    private lateinit var swHours: Switch
    private lateinit var swSec: Switch
    private lateinit var rbGps: RadioButton
    private lateinit var rbDays: RadioButton
    private lateinit var swNotify: Switch

    override fun attachBaseContext(base: Context) = super.attachBaseContext(Lang.wrap(base))

    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        widgetId = intent?.extras?.getInt(AppWidgetManager.EXTRA_APPWIDGET_ID, AppWidgetManager.INVALID_APPWIDGET_ID)
            ?: AppWidgetManager.INVALID_APPWIDGET_ID
        // если закрыть без «Готово» — виджет не добавляется
        setResult(RESULT_CANCELED, Intent().putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, widgetId))
        if (widgetId == AppWidgetManager.INVALID_APPWIDGET_ID) { finish(); return }

        val prefs = Prefs(this)
        val dp = resources.displayMetrics.density
        // цвета по теме телефона
        val night = (resources.configuration.uiMode and android.content.res.Configuration.UI_MODE_NIGHT_MASK) ==
            android.content.res.Configuration.UI_MODE_NIGHT_YES
        val cBgPage = if (night) 0xFF111214.toInt() else 0xFFF4F5F7.toInt()
        val cCard = if (night) 0xFF1B1C1F.toInt() else Color.WHITE
        val cText = if (night) 0xFFEFEFEF.toInt() else 0xFF191919.toInt()
        val cSub = if (night) 0xFFA3A6AB.toInt() else 0xFF5F6368.toInt()
        val cBtn = if (night) 0xFF2F7FD8.toInt() else 0xFF1757AC.toInt()
        fun px(v: Int) = (v * dp).toInt()
        fun card(): LinearLayout = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(px(16), px(12), px(16), px(12))
            background = GradientDrawable().apply { setColor(cCard); cornerRadius = 14 * dp }
            layoutParams = LinearLayout.LayoutParams(MATCH_PARENT, WRAP_CONTENT).apply { bottomMargin = px(10) }
        }
        fun label(text: String, bold: Boolean = true) = TextView(this).apply {
            this.text = text; textSize = 15f; setTextColor(cText)
            if (bold) setTypeface(typeface, android.graphics.Typeface.BOLD)
        }

        val col = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(px(16), px(28), px(16), px(24))
            setBackgroundColor(cBgPage)
        }
        col.addView(TextView(this).apply {
            text = getString(R.string.config_title); textSize = 22f; setTextColor(cText)
            setTypeface(typeface, android.graphics.Typeface.BOLD); setPadding(0, 0, 0, px(12))
        })

        // язык виджета и уведомлений (подпись на обоих языках — чтобы найти, даже если сейчас «не тот»)
        val cLang = card()
        cLang.addView(label("Keel · Язык"))
        val rgLang = RadioGroup(this).apply { orientation = RadioGroup.HORIZONTAL }
        val rbEt = RadioButton(this).apply { text = "Eesti"; id = View.generateViewId() }
        val rbRu = RadioButton(this).apply { text = "Русский"; id = View.generateViewId() }
        rgLang.addView(rbEt); rgLang.addView(rbRu)
        rgLang.check(if (Lang.code(this) == "et") rbEt.id else rbRu.id)
        cLang.addView(rgLang)
        col.addView(cLang)

        // превью на «обоях»
        preview = FrameLayout(this).apply {
            background = GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM,
                intArrayOf(0xFFF6B26B.toInt(), 0xFFE0707A.toInt(), 0xFF365C8D.toInt())).apply { cornerRadius = 20 * dp }
            setPadding(px(10), px(14), px(10), px(14))
            layoutParams = LinearLayout.LayoutParams(MATCH_PARENT, px(200)).apply { bottomMargin = px(12) }
        }
        col.addView(preview)

        // прозрачность
        val cAlpha = card()
        alphaLabel = label("")
        seek = SeekBar(this).apply { max = 100; progress = prefs.alpha(widgetId); setPadding(px(4), px(10), px(4), px(4)) }
        cAlpha.addView(alphaLabel); cAlpha.addView(seek)
        col.addView(cAlpha)

        // цвет фона
        val cBg = card()
        cBg.addView(label(getString(R.string.cfg_bg)))
        val rgBg = RadioGroup(this).apply { orientation = RadioGroup.HORIZONTAL }
        val dark = RadioButton(this).apply { text = getString(R.string.cfg_dark); id = View.generateViewId() }
        light = RadioButton(this).apply { text = getString(R.string.cfg_light); id = View.generateViewId() }
        rgBg.addView(dark); rgBg.addView(light)
        rgBg.check(if (prefs.light(widgetId)) light.id else dark.id)
        cBg.addView(rgBg)
        col.addView(cBg)

        // что показывать
        val cSw = card()
        swAlarm = Switch(this).apply { text = getString(R.string.cfg_alarm); isChecked = prefs.showAlarm(widgetId); textSize = 15f; minHeight = px(44) }
        swHours = Switch(this).apply { text = getString(R.string.cfg_hours); isChecked = prefs.showHours(widgetId); textSize = 15f; minHeight = px(44) }
        swSec = Switch(this).apply { text = getString(R.string.cfg_seconds); isChecked = prefs.seconds(widgetId); textSize = 15f; minHeight = px(44) }
        // ряд прогноза: по часам или по дням
        val rgFc = RadioGroup(this).apply { orientation = RadioGroup.HORIZONTAL; setPadding(px(4), 0, 0, px(4)) }
        val rbHours = RadioButton(this).apply { text = getString(R.string.cfg_fc_hours); id = View.generateViewId() }
        rbDays = RadioButton(this).apply { text = getString(R.string.cfg_fc_days); id = View.generateViewId() }
        rgFc.addView(rbHours); rgFc.addView(rbDays)
        rgFc.check(if (prefs.byDays(widgetId)) rbDays.id else rbHours.id)
        swNotify = Switch(this).apply { text = getString(R.string.cfg_notify); isChecked = prefs.notify && Notifier.allowed(this@WidgetConfigActivity); textSize = 15f; minHeight = px(44) }
        cSw.addView(swAlarm); cSw.addView(swHours); cSw.addView(rgFc); cSw.addView(swSec); cSw.addView(swNotify)
        col.addView(cSw)

        // место
        val cPlace = card()
        cPlace.addView(label(getString(R.string.cfg_place)))
        val rgPlace = RadioGroup(this)
        rbGps = RadioButton(this).apply { text = getString(R.string.cfg_gps); id = View.generateViewId() }
        val rbNarva = RadioButton(this).apply { text = getString(R.string.cfg_narva); id = View.generateViewId() }
        rgPlace.addView(rbGps); rgPlace.addView(rbNarva)
        rgPlace.check(if (prefs.useGps) rbGps.id else rbNarva.id)
        cPlace.addView(rgPlace)
        col.addView(cPlace)

        col.addView(TextView(this).apply {
            text = getString(R.string.cfg_hint); textSize = 13f; setTextColor(cSub); setPadding(px(4), px(2), px(4), px(12))
        })
        col.addView(Button(this).apply {
            text = getString(R.string.cfg_done); textSize = 16f; setTextColor(Color.WHITE)
            background = GradientDrawable().apply { setColor(cBtn); cornerRadius = 14 * dp }
            layoutParams = LinearLayout.LayoutParams(MATCH_PARENT, px(52))
            setOnClickListener { save() }
        })

        val scroll = ScrollView(this).apply { addView(col); setBackgroundColor(cBgPage); clipToPadding = false }
        setContentView(scroll)
        // Android 15: окно рисуется под строкой состояния и панелью навигации — отступаем на их высоту,
        // иначе кнопку «Готово» закрывают системные кнопки
        if (android.os.Build.VERSION.SDK_INT >= 30) {
            scroll.setOnApplyWindowInsetsListener { v, ins ->
                val b = ins.getInsets(android.view.WindowInsets.Type.systemBars() or android.view.WindowInsets.Type.displayCutout())
                v.setPadding(b.left, b.top, b.right, b.bottom)
                android.view.WindowInsets.CONSUMED
            }
            scroll.requestApplyInsets()
        }
        // текст переключателей и радиокнопок — тоже цветом темы
        listOf<TextView>(rbEt, rbRu, dark, light, swAlarm, swHours, swSec, rbGps, rbNarva, rbHours, rbDays, swNotify).forEach { it.setTextColor(cText) }

        val upd = { updatePreview() }
        seek.setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
            override fun onProgressChanged(s: SeekBar?, v: Int, fromUser: Boolean) = upd()
            override fun onStartTrackingTouch(s: SeekBar?) {}
            override fun onStopTrackingTouch(s: SeekBar?) {}
        })
        rgBg.setOnCheckedChangeListener { _, _ -> upd() }
        rgLang.setOnCheckedChangeListener { _, checked ->
            val l = if (checked == rbEt.id) "et" else "ru"
            if (l != Lang.code(this)) {
                prefs.lang = l
                WeatherWidget.renderAll(applicationContext)
                recreate() // этот экран — сразу на выбранном языке
            }
        }
        rgFc.setOnCheckedChangeListener { _, _ -> upd() }
        swNotify.setOnCheckedChangeListener { _, on ->
            if (on && !Notifier.allowed(this) && android.os.Build.VERSION.SDK_INT >= 33)
                requestPermissions(arrayOf(Manifest.permission.POST_NOTIFICATIONS), 3)
        }
        listOf(swAlarm, swHours, swSec).forEach { it.setOnCheckedChangeListener { _, _ -> upd() } }
        rgPlace.setOnCheckedChangeListener { _, checked ->
            if (checked == rbGps.id && !Loc.hasPermission(this))
                requestPermissions(arrayOf(Manifest.permission.ACCESS_COARSE_LOCATION, Manifest.permission.ACCESS_FINE_LOCATION), 1)
        }
        updatePreview()
        if (prefs.forecastJson == null) WeatherWorker.runNow(this)
    }

    override fun onRequestPermissionsResult(code: Int, perms: Array<out String>, res: IntArray) {
        if (code == 3) { if (res.none { it == PackageManager.PERMISSION_GRANTED }) swNotify.isChecked = false; return }
        if (res.none { it == PackageManager.PERMISSION_GRANTED }) Toast.makeText(this, R.string.cfg_gps_denied, Toast.LENGTH_LONG).show()
        else Loc.refresh(this)
    }

    private fun look() = WidgetLook(seek.progress, light.isChecked, swAlarm.isChecked, swHours.isChecked, swSec.isChecked, rbDays.isChecked)

    private fun updatePreview() {
        alphaLabel.text = getString(R.string.cfg_alpha) + ": " + seek.progress + "%"
        preview.removeAllViews()
        val v = WeatherWidget.build(this, widgetId, look()).apply(this, preview)
        preview.addView(v, FrameLayout.LayoutParams(MATCH_PARENT, WRAP_CONTENT, Gravity.CENTER))
    }

    private fun save() {
        val l = look()
        val prefs = Prefs(this)
        prefs.saveWidget(widgetId, l.alpha, l.light, l.alarm, l.hours, l.seconds, l.days)
        prefs.notify = swNotify.isChecked
        val gpsWanted = rbGps.isChecked && Loc.hasPermission(this)
        val placeChanged = prefs.useGps != gpsWanted
        prefs.useGps = gpsWanted
        val finishUp = {
            WeatherWidget.render(this, AppWidgetManager.getInstance(this), widgetId)
            WeatherWorker.schedule(this)
            if (placeChanged || prefs.forecastJson == null) WeatherWorker.runNow(this)
            setResult(RESULT_OK, Intent().putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, widgetId))
            finish()
        }
        if (gpsWanted) Loc.refresh(this) { runOnUiThread { WeatherWorker.runNow(this); finishUp() } } else finishUp()
    }
}
