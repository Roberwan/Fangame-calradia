[app]
title = Calradia
package.name = warbandcalradia
package.domain = com.roberwan
source.dir = .
source.include_exts = py,png,jpg,json,ttf
version = 1.0
requirements = python3,kivy,pyjnius==1.6.1
orientation = portrait
fullscreen = 1
icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/icon.png
presplash.color = #090c10
android.permissions = INTERNET,VIBRATE,SCHEDULE_EXACT_ALARM,RECEIVE_BOOT_COMPLETED,POST_NOTIFICATIONS
android.api = 33
android.minapi = 21
android.build_tools = 34.0.0
android.accept_sdk_license = True
android.archs = arm64-v8a
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 0
