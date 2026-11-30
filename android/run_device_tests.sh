#!/usr/bin/env bash
# Ejecuta las pruebas en el emulador y recoge capturas y registro aunque fallen.
set +e
gradle :app:connectedDebugAndroidTest --no-daemon
status=$?
mkdir -p ../device-out
adb pull /sdcard/Android/data/com.lingua.app/files/shots ../device-out/shots
adb logcat -d > ../device-out/logcat.txt
echo "===== LOGCAT (filtrado) ====="
grep -E "AndroidRuntime|FATAL|LINGUA|lingua|TestRunner" ../device-out/logcat.txt | tail -150
cp -r app/build/outputs/androidTest-results ../device-out/results 2>/dev/null
exit $status
