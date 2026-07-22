[app]
title = CM DX
package.name = cmdx
package.domain = org.cmdx
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
icon.filename = %(source.dir)s/icon.png
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

android.permissions = 
android.api = 31
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a

[buildozer]
log_level = 2
warn_on_root = 1
