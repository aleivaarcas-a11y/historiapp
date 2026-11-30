#!/usr/bin/env python3
"""Tema 6: integra las píldoras de vídeo en data/tema06.json cuando existan (30-11-2026), como en el Tema 5.
Lee tools/videos_t6.json (lista con id, sec, title, src, poster, more y q, igual que tools/videos_t5.json), comprueba que están
los mp4 y los carteles en videos/t6 y que cada vídeo tiene sus dos lenguas, y los vuelca en el campo videos del tema.
No toca los ficheros de vídeo. Después hay que subir la versión de sw.js. Uso: python3 tools/t6_videos_integrar.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
if not os.path.exists('tools/videos_t6.json'): raise SystemExit('Falta tools/videos_t6.json: las píldoras del Tema 6 todavía no están.')
V = json.load(open('tools/videos_t6.json'))
d = json.load(open('data/tema06.json'))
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
    if 'maya' in json.dumps(v, ensure_ascii=False).lower(): bad.append((v.get('id'), 'menciona a los mayas'))
if bad:
    print('No se integra; revisar:'); [print(' ', b) for b in bad]; raise SystemExit(1)
d['videos'] = V
json.dump(d, open('data/tema06.json', 'w'), ensure_ascii=False, indent=1)
print('ok,', len(V), 'vídeos en data/tema06.json. Falta subir la versión de sw.js.')
