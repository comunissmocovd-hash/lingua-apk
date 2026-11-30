#!/usr/bin/env bash
# Ejecuta las pruebas en el emulador y recoge capturas y registro aunque fallen.
set +e
gradle :app:connectedDebugAndroidTest --no-daemon --stacktrace
status=$?
mkdir -p ../device-out
adb pull /sdcard/Android/data/com.lingua.app/files/shots ../device-out/shots
adb logcat -d > ../device-out/logcat.txt
cp -r app/build/reports/androidTests ../device-out/report 2>/dev/null
exit $status
