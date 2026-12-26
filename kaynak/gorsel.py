#!/usr/bin/env python3
"""Genis goruntulerin telefon icin kucuk (-k) kopyalarini uretir:  python kaynak/gorsel.py   (Pillow gerekir)"""
import glob, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'img')
for f in sorted(glob.glob(D + '/*.webp')):
    if f.endswith('-k.webp') or 'sahne' in f or 'logo' in f: continue
    im = Image.open(f)
    if im.width < 900: continue
    k = f[:-5] + '-k.webp'; im.convert('RGB').resize((720, round(im.height * 720 / im.width)), Image.LANCZOS).save(k, quality=78, method=6)
    if os.path.getsize(k) > .8 * os.path.getsize(f): os.remove(k)
