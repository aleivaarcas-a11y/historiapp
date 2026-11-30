#!/usr/bin/env python3
"""Tema 6 (30-11-2026): enlaza las fichas de la Enciclopedia con las del tema (campo tema en la última tanda de cada deporte)
y ejecuta enc_merge.py. Copia previa de las tandas tocadas en tools/_antes_t6_30-11/enc_tandas/."""
import json, glob, os, shutil, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
F = {f['id']: f['title'] for f in json.load(open('data/tema06.json'))['fichas']}
LINKS = {'ulama': ['el-juego-de-pelota', 'las-reglas', 'tlachtli'], 'pelota-purepecha': ['otras-actividades'], 'palo-volador': ['los-voladores'],
 'tinku': ['tinku'], 'hockey-hierba': ['gayado-q-asuy'], 'tiro-con-arco': ['actividades-deportivas', 'huarachico'], 'caza': ['actividades-deportivas'],
 'natacion': ['actividades-deportivas'], 'remo': ['actividades-deportivas'], 'atletismo': ['chasquis', 'huarachico']}
last = {}
for f in sorted(glob.glob('tools/enc_tandas/tanda_*.json')):
    for e in json.load(open(f)):
        if e.get('id') in LINKS: last[e['id']] = f
os.makedirs('tools/_antes_t6_30-11/enc_tandas', exist_ok=True)
for i, fs in LINKS.items():
    if i not in last: print('sin ficha en la Enciclopedia:', i); continue
    assert all(x in F for x in fs), (i, fs)
    f = last[i]
    bk = 'tools/_antes_t6_30-11/enc_tandas/' + os.path.basename(f)
    if not os.path.exists(bk): shutil.copy(f, bk)
    d = json.load(open(f))
    for e in d:
        if e.get('id') == i:
            t = [x for x in (e.get('tema') or []) if x.get('num') != 6]
            t += [{"num": 6, "f": fid, "t": F[fid]} for fid in fs]
            e['tema'] = t
    json.dump(d, open(f, 'w'), ensure_ascii=False, indent=1); print(i, '->', f)
subprocess.run([sys.executable, 'tools/enc_merge.py'], check=True)
