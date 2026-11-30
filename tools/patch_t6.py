#!/usr/bin/env python3
"""Tema 6 en Historiapp (30-11-2026): portada del tema, colores de la línea del tiempo (Mesoamérica, mexicas e incas),
eras e hitos del Tema 6 en data/linea.json y tema disponible en data/temas.json (título «Aztecas e Incas», sin los mayas).
Los juegos de la sala no se tocan: en el Tema 5 solo se enlazaron los que ya traían preguntas del tema (Trivium, Arena y Brawl),
y ninguno las tiene todavía del Tema 6. Copia previa: tools/index_antes_t6.html"""
import os, json, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
import construir_fichas as CF
if not os.path.exists('tools/index_antes_t6.html'): shutil.copy('index.html', 'tools/index_antes_t6.html')
h = open('index.html', encoding='utf-8').read()
if '6:"img/t6/' not in h:
    a = h.index('const TEMA_IMG={'); b = h.index('}', a)
    h = h[:b] + ',6:"img/t6/s08.jpg"' + h[b:]
assert '6:"img/t6/s08.jpg"' in h
if '--ln-mex' not in h:
    h = h.replace('--ln-ind2:#F2C99A;', '--ln-ind2:#F2C99A;--ln-mes:#5B7F1E;--ln-mes2:#C9DB9C;--ln-mex:#B0306A;--ln-mex2:#E9A9C6;--ln-inc:#8A6D1C;--ln-inc2:#E3D19A;', 1)
    h = h.replace('html.dark{--ln-chn:#D9534F;', 'html.dark{--ln-mes:#8DB548;--ln-mes2:#344A12;--ln-mex:#D9609A;--ln-mex2:#5A1836;--ln-inc:#C9A43E;--ln-inc2:#4F3F10;--ln-chn:#D9534F;', 1)
    css = ''.join(f'.ln-era.c-{c}{{background:var(--ln-{c})}}.ln-era.c-{c}.alt{{background:var(--ln-{c}2);color:#1d252d}}.ln-sw.c-{c}{{background:var(--ln-{c})}}' for c in ('mes', 'mex', 'inc'))
    k = h.index('.ln-sw.c-ind{background:var(--ln-ind)}') + len('.ln-sw.c-ind{background:var(--ln-ind)}')
    h = h[:k] + css + h[k:]
    assert h.count('--ln-mex') >= 4 and 'c-inc.alt' in h and h.count('--ln-mes2') >= 3
open('index.html', 'w', encoding='utf-8').write(h)
# línea del tiempo: la fuente de cada hito sale de la Fuente de su diapositiva (como en tools/patch_t5.py)
sl = {s['slide']: s for s in json.load(open('tools/fuentes/t6_slides.json'))}
def fuente(n):
    out = []
    for p in sl[n]['paras']:
        if CF.is_ref(p):
            m = re.match(r"^(.+?)\s*\((\d{4}[a-z]?|s\. f\.)", p)
            if m:
                au = m.group(1).strip().rstrip(',')
                parts = [x.strip() for x in re.split(r",\s*(?:y\s+)?|\s+y\s+", au) if x.strip()]
                surn = [x for x in parts if not re.fullmatch(r"(?:[A-ZÁÉÍÓÚ]\.[\s-]*)+(?:[A-ZÁÉÍÓÚ]\.)?(?:,?\s*III)?(?:\s+(?:de|del))?", x) and x not in ('et al.', 'III')]
                if len(surn) > 2: a = surn[0] + ' et al.'
                elif len(surn) == 2: a = surn[0] + ' y ' + surn[1]
                else: a = surn[0] if surn else au
                out.append(f"{a} ({m.group(2)})")
    return '; '.join(dict.fromkeys(out))
L = json.load(open('data/linea.json')); T = json.load(open('tools/linea_t6.json'))
L['civs'] = [c for c in L['civs'] if c['id'] not in ('mes', 'mex', 'inc')] + T['civs']
for e in T['eras']: e['tema'] = 6
L['eras'] = [e for e in L['eras'] if e.get('tema') != 6] + T['eras']
for x in T['hitos']:
    x['tema'] = 6; x['s'] = fuente(x['sl']) if x.get('sl') in sl else ''
L['hitos'] = [x for x in L['hitos'] if x.get('tema') != 6] + T['hitos']
json.dump(L, open('data/linea.json', 'w'), ensure_ascii=False, indent=1)
for x in T['hitos']: print(x['id'], x.get('sl'), '|', x['s'])
t = json.load(open('data/temas.json'))
for e in t['temas']:
    if e['num'] == 6: e.update({'available': True, 'title': {'es': 'Aztecas e Incas', 'en': 'Aztecs and Incas'}})
t['version'] = '2026-11-30'
json.dump(t, open('data/temas.json', 'w'), ensure_ascii=False, indent=2)
print('ok')
