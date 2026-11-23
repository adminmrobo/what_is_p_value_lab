#!/usr/bin/env python3
"""특별편 p-value 조립 — parts/*.html 을 이어 붙이고 CSS·캐릭터 그림 묶음을 끼운다 → ../index.html"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ['p1_head.html', 'p2_acts.html', 'p3_lv123.html', 'p4_lv456.html', 'p5_lv7_duel_sum.html',
         'p6_data.html', 'p7_kgexport.html', 'p8_core.html', 'p9_panels.html', 'p10_kg.html']
OUT = os.path.join(ROOT, '..', 'index.html')
subprocess.run([sys.executable, os.path.join(ROOT, 'gen_data.py')], check=True)
css = open(os.path.join(ROOT, 'parts', 'css_base.css'), encoding='utf-8').read() + '\n' + \
      open(os.path.join(ROOT, 'parts', 'css_add.css'), encoding='utf-8').read()
spr = open(os.path.join(ROOT, 'sprites', 'pack96.js'), encoding='utf-8').read()
out = []
for p in PARTS:
    t = open(os.path.join(ROOT, 'parts', p), encoding='utf-8').read()
    t = t.replace('/*CSS_INJECT*/', css).replace('/*SPRITE_INJECT*/', spr)
    out.append(t)
html = '\n'.join(out)
open(OUT, 'w', encoding='utf-8').write(html)
print('조립 완료:', os.path.normpath(OUT), len(html.encode('utf-8')), '바이트')
