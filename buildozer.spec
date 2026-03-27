[app]
title = Cipher Bubble
package.name = cipherbubble
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,json,ttf

version = 0.1

requirements = python3,kivy,arabic-reshaper,python-bidi,pyjnius

orientation = portrait
fullscreen = 0

android.api = 34
android.minapi = 26
android.archs = arm64-v8a, armeabi-v7a

android.permissions = SYSTEM_ALERT_WINDOW,FOREGROUND_SERVICE

services = overlay_service:service/main.py:foreground:sticky

[buildozer]
log_level = 2
warn_on_root = 1