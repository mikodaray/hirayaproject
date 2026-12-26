#!/bin/sh
# Take staged pages into the repo and publish at once. Usage: sh tools/take.sh p11-a p04-b ...
U=/mnt/user-data/uploads/Downloads/hiraya-run/out; L=""
for x in "$@"; do i=0; while [ ! -s $U/$x.png ] && [ $i -lt 20 ]; do sleep 1; i=$((i+1)); done
 n=$(echo $x | sed 's/^p//;s/-.*//'); [ -s $U/$x.png ] && cp $U/$x.png art/pages/color/ch1-page-$n.png && L="$L $n"; done
chmod u+w art/pages/color/*.png; sh tools/publish.sh "Color chapter 1: page$L"
