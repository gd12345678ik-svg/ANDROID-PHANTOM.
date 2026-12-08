import os
import zipfile

PROJECT = "ANDROID-PHANTOM"
ZIP_NAME = "ANDROID-PHANTOM.zip"

files = {
    "settings.gradle.kts": """
pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "ANDROID-PHANTOM"
include(":app")
""",

    "build.gradle.kts": """
plugins {
    id("com.android.application") version "8.7.3" apply false
    id("org.jetbrains.kotlin.android") version "2.0.21" apply false
}
""",

    "gradle.properties": """
org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
""",

    "app/build.gradle.kts": """
plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.phantom.android"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.phantom.android"
        minSdk = 23
        targetSdk = 35
        versionCode = 1
        versionName = "1.0"
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    kotlinOptions {
        jvmTarget = "17"
    }
}
""",

    "app/src/main/AndroidManifest.xml": """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <application
        android:allowBackup="false"
        android:label="ANDROID PHANTOM"
        android:theme="@android:style/Theme.Material.NoActionBar">
        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>
    </application>
</manifest>
""",

    "app/src/main/java/com/phantom/android/MainActivity.kt": r"""
package com.phantom.android

import android.app.Activity
import android.os.Bundle
import android.graphics.Color
import android.view.Gravity
import android.view.WindowManager
import android.widget.*
import android.view.ViewGroup
import android.net.Uri

class MainActivity : Activity() {

    private val pinCode = "githobtube45646"
    private var video: VideoView? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
        warning()
    }

    private fun screen(): LinearLayout {
        return LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            setPadding(25, 25, 25, 25)
            setBackgroundColor(Color.BLACK)
        }
    }

    private fun addText(
        box: LinearLayout,
        value: String,
        size: Float,
        color: Int
    ) {
        box.addView(TextView(this).apply {
            text = value
            textSize = size
            setTextColor(color)
            gravity = Gravity.CENTER
            setPadding(10, 15, 10, 15)
        })
    }

    private fun addButton(
        box: LinearLayout,
        value: String,
        action: () -> Unit
    ) {
        box.addView(Button(this).apply {
            text = value
            setOnClickListener { action() }
        })
    }

    private fun warning() {
        val box = screen()
        addText(box, "WARNING", 30f, Color.RED)
        addText(
            box,
            "Flashing lights and loud sounds.\n" +
            "Horror scenes and jump scares.\n" +
            "This is a fictional horror experience.\n" +
            "You can exit at any time.",
            18f,
            Color.WHITE
        )
        addButton(box, "I AGREE") { playVideo() }
        addButton(box, "EXIT") { finish() }
        setContentView(box)
    }

    private fun playVideo() {
        val id = resources.getIdentifier(
            "prank", "raw", packageName
        )

        if (id == 0) {
            val box = screen()
            addText(
                box,
                "Видео не найдено.\nДобавь prank.mp4 в app/src/main/res/raw/",
                20f,
                Color.RED
            )
            addButton(box, "ПРОДОЛЖИТЬ") { mainScreen() }
            setContentView(box)
            return
        }

        video = VideoView(this)
        setContentView(video)
        video?.setVideoURI(
            Uri.parse("android.resource://$packageName/$id")
        )
        video?.setOnCompletionListener { mainScreen() }
        video?.setOnErrorListener { _, _, _ ->
            mainScreen()
            true
        }
        video?.start()
    }

    private fun mainScreen() {
        val box = screen()
        addText(box, "ANDROID PHANTOM", 30f, Color.RED)
        addText(box, "HORROR EXPERIENCE", 18f, Color.WHITE)

        val pin = EditText(this).apply {
            hint = "Введите PIN"
            setTextColor(Color.WHITE)
            setHintTextColor(Color.GRAY)
            gravity = Gravity.CENTER
        }
        box.addView(pin)

        addButton(box, "ПРОВЕРИТЬ PIN") {
            val message = if (pin.text.toString() == pinCode) {
                "PIN ПРИНЯТ"
            } else {
                "НЕВЕРНЫЙ PIN"
            }
            addText(box, message, 22f, Color.WHITE)
        }

        addButton(box, "ВЫЙТИ") { finish() }
        setContentView(box)
    }
}
""",

    ".github/workflows/build.yml": """
name: Build Android APK

on:
  workflow_dispatch:
  push:
    branches: [ "main" ]

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Setup Java
        uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: 17

      - name: Setup Gradle
        uses: gradle/actions/setup-gradle@v4

      - name: Build APK
        run: gradle assembleDebug

      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: ANDROID-PHANTOM-APK
          path: app/build/outputs/apk/debug/app-debug.apk
""",

    "README.txt": """
ANDROID PHANTOM
Android horror demo project.

Put your video in:
app/src/main/res/raw/prank.mp4

Then upload the project files to GitHub.
GitHub Actions builds the debug APK.
"""
}

# Create project files
for name, content in files.items():
    path = os.path.join(PROJECT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

# Create ZIP with all project files
with zipfile.ZipFile(ZIP_NAME, "w", zipfile.ZIP_DEFLATED) as archive:
    for root, dirs, filenames in os.walk(PROJECT):
        for filename in filenames:
            path = os.path.join(root, filename)
            archive.write(path, os.path.relpath(path, PROJECT))

# Verify ZIP
with zipfile.ZipFile(ZIP_NAME, "r") as archive:
    names = archive.namelist()
    bad_file = archive.testzip()

print("PROJECT CREATED!")
print("Files inside:", len(names))
print("ZIP size:", os.path.getsize(ZIP_NAME), "bytes")
print("ZIP integrity:", "OK" if bad_file is None else "ERROR")
print("Archive:", ZIP_NAME)
print("Files:")
for name in names:
    print("-", name)