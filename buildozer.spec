[app]
title = Diava
package.name = diava
package.domain = com.dauovi
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
version = 3.0.0
requirements = python3==3.12.10,hostpython3==3.12.10,kivy
orientation = portrait
fullscreen = 0
android.permissions =
android.api = 35
android.minapi = 26
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.build_tools_version = 35.0.0
android.accept_sdk_license = True
android.allow_backup = False
icon.filename = %(source.dir)s/icon.png
p4a.branch = develop
log_level = 2
warn_on_root = 1

[buildozer]
log_level = 2
warn_on_root = 1
