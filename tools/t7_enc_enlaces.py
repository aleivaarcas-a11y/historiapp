#!/usr/bin/env python3
"""Tema 7 (10-12-2026): enlaza las fichas de la Enciclopedia con las del tema (campo tema en la última tanda de cada deporte)
y ejecuta enc_merge.py. Copia previa de las tandas tocadas en tools/_antes_t7_10-12/enc_tandas/."""
import json, glob, os, shutil, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
F = {f['id']: f['title'] for f in json.load(open('data/tema07.json'))['fichas']}
LINKS = {'torneos-y-justas': ['los-torneos', 'los-torneos-corteses', 'las-justas', 'la-puntuacion-de-la-justa'],
 'carrera-de-sortija': ['pruebas-de-habilidad-hipica-en-los-torne'], 'ringen': ['ringen'], 'schwingen': ['schwingen'],
 'lucha-de-cumberland-y-westmorland': ['lucha-libre-de-cumberland-y-westmorland'], 'scottish-backhold': ['scottish-backhold'],
 'soule': ['soule'], 'harpastum': ['soule'], 'jeu-de-paume': ['jeu-de-paume'], 'tenis': ['jeu-de-paume'], 'ajedrez': ['ajedrez'],
 'highland-games': ['hubo-educacion-fisica-en-la-edad-media'], 'deporte-rural-vasco': ['hubo-educacion-fisica-en-la-edad-media'],
 'sokatira-tira-y-afloja': ['hubo-educacion-fisica-en-la-edad-media'], 'esgrima': ['la-educacion-caballeresca', 'la-mujer-y-el-ejercicio-fisico'],
 'hipica': ['la-educacion-caballeresca', 'pruebas-de-habilidad-hipica-en-los-torne'], 'caza': ['una-practica-de-cada-orden'],
 'tiro-con-arco': ['hubo-educacion-fisica-en-la-edad-media', 'la-educacion-caballeresca'], 'natacion': ['la-educacion-caballeresca'],
 'cetreria': ['la-educacion-caballeresca'], 'atletismo': ['hubo-educacion-fisica-en-la-edad-media', 'la-mujer-y-el-ejercicio-fisico'],
 'beisbol': ['juego-de-ferir-la-pelota']}
last = {}
for f in sorted(glob.glob('tools/enc_tandas/tanda_*.json')):
    for e in json.load(open(f)):
        if e.get('id') in LINKS: last[e['id']] = f
os.makedirs('tools/_antes_t7_10-12/enc_tandas', exist_ok=True)
for i, fs in LINKS.items():
    if i not in last: print('sin ficha en la Enciclopedia:', i); continue
    assert all(x in F for x in fs), (i, fs)
    f = last[i]
    bk = 'tools/_antes_t7_10-12/enc_tandas/' + os.path.basename(f)
    if not os.path.exists(bk): shutil.copy(f, bk)
    d = json.load(open(f))
    for e in d:
        if e.get('id') == i:
            t = [x for x in (e.get('tema') or []) if x.get('num') != 7]
            t += [{"num": 7, "f": fid, "t": F[fid]} for fid in fs]
            e['tema'] = t
    json.dump(d, open(f, 'w'), ensure_ascii=False, indent=1); print(i, '->', f)
subprocess.run([sys.executable, 'tools/enc_merge.py'], check=True)
