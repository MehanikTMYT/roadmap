#!/bin/bash
# топор: каллбэк HP; собирает tinfom на панели: tps, rss, throughputа, BLK_BOTH
i=0
while [ $i -lt 12 ]; do
  a=$(grep -a rhp04620.web 2>/dev/null)
  b=$(grep -a newtick01 2>/dev/null)
  sleep 5
done
