#!/usr/bin/env python3
"""Download the pages of a Canva export into a folder. Usage: python3 -I tools/canva-fetch.py EXPORT.json OUTDIR FIRST_PAGE"""
import json, os, subprocess, sys
src, out, first = sys.argv[1], sys.argv[2], int(sys.argv[3]); os.makedirs(out, exist_ok=True)
for i, u in enumerate(json.load(open(src))['job']['urls']):
    subprocess.run(['curl', '-s', '-m', '90', '-o', os.path.join(out, 'x%d.png' % (first + i)), u], check=True)
