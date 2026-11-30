#!/usr/bin/env bash
# Ejecuta las pruebas en el emulador y recoge capturas y registro aunque fallen.
set +e
gradle :app:connectedDebugAndroidTest --no-daemon
status=$?
mkdir -p ../device-out
cp -r app/build/outputs/connected_android_test_additional_output ../device-out/shots 2>/dev/null
adb logcat -d > ../device-out/logcat.txt
echo "===== LOGCAT (filtrado) ====="
grep -E "AndroidRuntime|FATAL|LINGUA|lingua|TestRunner" ../device-out/logcat.txt | tail -150
cp -r app/build/outputs/androidTest-results ../device-out/results 2>/dev/null
exit $status
