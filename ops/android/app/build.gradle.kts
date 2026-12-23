plugins { id("com.android.application") }
android {
    namespace = "kr.gipax.app"
    compileSdk = 36
    defaultConfig {
        minSdk = 24
        targetSdk = 36
        versionCode = 1
        versionName = "1.0.0"
        manifestPlaceholders["host"] = "www.gipax.kr"
    }
    flavorDimensions += "app"
    productFlavors {
        create("boss") { dimension = "app"; applicationId = "kr.gipax.boss"; manifestPlaceholders["url"] = "https://www.gipax.kr/boss/?from=play"; manifestPlaceholders["path"] = "/boss" }
        create("superapp") { dimension = "app"; applicationId = "kr.gipax.superapp"; manifestPlaceholders["url"] = "https://www.gipax.kr/app/?from=play"; manifestPlaceholders["path"] = "/app" }
    }
    buildTypes { getByName("release") { isMinifyEnabled = true; isShrinkResources = true; proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt")) } }
    compileOptions { sourceCompatibility = JavaVersion.VERSION_17; targetCompatibility = JavaVersion.VERSION_17 }
}
dependencies { implementation("com.google.androidbrowserhelper:androidbrowserhelper:2.6.2") }
