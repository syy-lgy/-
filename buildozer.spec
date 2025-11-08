[app]
title = 节日祝福
package.name = jierizhufuapp
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas
source.main = main.py

version = 1.0
requirements = python3,kivy

[buildozer]
log_level = 2

[android]
permissions = WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
api = 28
minapi = 21
ndk = 20b