#!/bin/sh
# Pack built prompts into one zip for the Mac. Usage: sh tools/pack.sh 19 24 ...
O=/mnt/user-data/outputs/run; rm -rf /tmp/pk; mkdir -p /tmp/pk
for n in "$@"; do mkdir -p /tmp/pk/p$n; cp $O/hiraya-p$n-* /tmp/pk/p$n/; done
rm -f $O/pack.zip; (cd /tmp/pk && python3 -m zipfile -c $O/pack.zip p*); ls -l $O/pack.zip
