import java.util.Properties

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "ee.ilm.pogoda"
    compileSdk = 35

    defaultConfig {
        applicationId = "ee.ilm.pogoda"
        minSdk = 26
        targetSdk = 35
        versionCode = 14
        versionName = "1.13"
    }
    buildFeatures { buildConfig = true }

    // Две версии из одного кода: обычная и «Lite» (сайт открывается сразу в лайт-режиме:
    // только 14 дней и карта). Lite ставится рядом с обычной — свой значок и свой виджет.
    flavorDimensions += "edition"
    productFlavors {
        create("full") {
            dimension = "edition"
            buildConfigField("boolean", "LITE", "false")
        }
        create("lite") {
            dimension = "edition"
            applicationIdSuffix = ".lite"
            buildConfigField("boolean", "LITE", "true")
        }
    }

    // Ключ подписи и пароль хранятся вне репозитория: android/keystore.properties
    // (storeFile, storePassword, keyAlias, keyPassword). Без него собирается неподписанный release.
    val ksProps = Properties().apply {
        val f = rootProject.file("keystore.properties")
        if (f.exists()) f.inputStream().use { load(it) }
    }
    signingConfigs {
        if (ksProps.getProperty("storeFile") != null) create("release") {
            storeFile = rootProject.file(ksProps.getProperty("storeFile"))
            storePassword = ksProps.getProperty("storePassword")
            keyAlias = ksProps.getProperty("keyAlias")
            keyPassword = ksProps.getProperty("keyPassword")
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
            signingConfig = signingConfigs.findByName("release")
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
}

dependencies {
    implementation("androidx.work:work-runtime-ktx:2.9.1")
    testImplementation("junit:junit:4.13.2")
    testImplementation("org.json:json:20240303") // настоящий org.json вместо заглушки android.jar
}
