#!/usr/bin/env python3
"""Makes light web copies of art/pages/color/*.png and updates the page list the reader shows. Run from the repo root."""
import glob, os, re
from PIL import Image
os.makedirs('art/pages/color/web', exist_ok=True); done = []
for f in sorted(glob.glob('art/pages/color/ch1-page-*.png')):
    n = int(re.search(r'page-(\d+)', f).group(1)); w = 'art/pages/color/web/ch1-page-%02d.jpg' % n
    if not os.path.exists(w) or os.path.getmtime(w) < os.path.getmtime(f): Image.open(f).convert('RGB').save(w, 'JPEG', quality=90, optimize=True)
    done.append(n)
t = open('index.html', encoding='utf-8').read()
t = re.sub(r'var COLOR_PAGES = \[[^\]]*\];', 'var COLOR_PAGES = [%s];' % ', '.join(map(str, done)), t)
t = re.sub(r'var COLOR_V = \d+;', lambda m: 'var COLOR_V = %d;' % (int(re.search(r'\d+', m.group(0)).group(0)) + 1), t)
open('index.html', 'w', encoding='utf-8').write(t); print(done)
