[app]

title = RestaurantChat
package.name = restaurantchat
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 0.1

requirements = python3,kivy,requests
orientation = portrait
fullscreen = 0

# INTERNET permission for backend API calls
android.permissions = INTERNET

# Modern Android API + NDK
android.api = 33
android.minapi = 21
android.ndk = 25b
android.enable_androidx = True

# Architectures
android.archs = arm64-v8a, armeabi-v7a

# Allow backup
android.allow_backup = True

# Keep lib files
android.copy_libs = 1


[buildozer]
log_level = 2
warn_on_root = 1
