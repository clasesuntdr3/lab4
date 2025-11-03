[app]
title = SmartCalc
package.name = smartcalc
package.domain = org.diana.smartcalc
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
source.include_patterns = assets/*,../utils/*
version = 1.2
requirements = python3,kivy==2.3.0
orientation = portrait
fullscreen = 0
android.permissions = 
android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a
android.logcat_filters = *:S python:D

[buildozer]
log_level = 2
warn_on_root = 1
