#!/bin/bash
# Stress suite runner: builds each stage, then measures it. Jar variant is whichever
# thermaducts jar currently sits in mods/. Usage: run-suite.sh <suite>
# suites: grad   = item100 item500 item1000 fluid100 fluid500 fluid1000 energy100 energy500 energy1000
#         cryo   = cryo1 cryo4 cryo7 cryo12
#         all    = both
cd /root/qa-stress-srv
exec > /root/qa-stress-srv/suite-$1.log 2>&1
runs="item100 item500 item1000 fluid100 fluid500 fluid1000 energy100 energy500 energy1000 cryo1 cryo4 cryo7 cryo12"
[ "$1" = "grad" ] && runs="item100 item500 item1000 fluid100 fluid500 fluid1000 energy100 energy500 energy1000"
[ "$1" = "cryo" ] && runs="cryo1 cryo4 cryo7 cryo12"
echo "=== SUITE $1 start $(date -Is); jar: $(sha256sum mods/thermaducts*.jar 2>/dev/null | head -1)"
python3 build-stage.py clean
for st in $runs; do
  echo "--- stage $st build $(date -Is)"
  python3 build-stage.py $st | tail -2
  sleep 6
  echo "--- stage $st measure"
  python3 measure-stage.py $st 60
done
python3 build-stage.py clean
echo "=== SUITE $1 done $(date -Is)"
