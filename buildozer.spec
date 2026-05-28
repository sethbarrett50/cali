[app]

title = Cali Workout
package.name = caliworkout
package.domain = xyz.sethbarrett

source.dir = .
source.include_exts = py,png,jpg,kv,json,toml,txt,md

version = 1.1.0

requirements = hostpython3==3.12.7,python3==3.12.7,kivy==2.3.1
android.archs = arm64-v8a
android.api = 35
android.minapi = 23

orientation = portrait
fullscreen = 0

android.permissions =

p4a.branch = master