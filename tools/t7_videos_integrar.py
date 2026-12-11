#!/usr/bin/env python3
"""Tema 7: integra las píldoras de vídeo en data/tema07.json (11-12-2026), como en los temas 5 y 6.
Lee tools/videos_t7.json (id, sec, title, src, poster, more y q), comprueba que están los mp4 y los carteles en videos/t7
y que cada vídeo tiene sus dos lenguas, y los vuelca en el campo videos del tema. Además sube a ?m=t6b la caché de la
píldora t6_05 (corregida el 11-12: «hasta los 10 años»). Después hay que subir la versión de sw.js.
Uso: python3 tools/t7_videos_integrar.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
V = json.load(open('tools/videos_t7.json'))
d = json.load(open('data/tema07.json'))
secs = {s['code'] for s in d['sections']}
bad = []
for v in V:
    for k in ('title', 'src', 'poster', 'more'):
        if not (v.get(k, {}).get('es') and v.get(k, {}).get('en')): bad.append((v.get('id'), k, 'falta una lengua'))
    for L in ('es', 'en'):
        for k in ('src', 'poster'):
            p = (v.get(k, {}).get(L) or '').split('?')[0]
            if p and not os.path.exists(p): bad.append((v.get('id'), 'no existe', p))
        q = (v.get('q') or {}).get(L)
        if not q or not (0 <= q.get('a', -1) < len(q.get('opts', []))): bad.append((v.get('id'), 'pregunta', L))
    if not any(v.get('sec') == s or str(v.get('sec', '')).startswith(s + '.') for s in secs): bad.append((v.get('id'), 'apartado', v.get('sec')))
if bad:
    print('No se integra; revisar:'); [print(' ', b) for b in bad]; raise SystemExit(1)
d['videos'] = V
json.dump(d, open('data/tema07.json', 'w'), ensure_ascii=False, indent=1)
d6 = json.load(open('data/tema06.json')); n = 0
for v in d6.get('videos', []):
    if v.get('id') == 't6_05':
        for k in ('src', 'poster'):
            for L in ('es', 'en'): v[k][L] = v[k][L].split('?')[0] + '?m=t6b'; n += 1
json.dump(d6, open('data/tema06.json', 'w'), ensure_ascii=False, indent=1)
print('ok,', len(V), 'vídeos en data/tema07.json;', n, 'rutas de t6_05 con ?m=t6b. Falta subir la versión de sw.js.')
