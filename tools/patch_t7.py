#!/usr/bin/env python3
"""Tema 7 en Historiapp (10-12-2026): portada del tema, color de la línea del tiempo (Europa medieval), eras e hitos del Tema 7
en data/linea.json y tema disponible en data/temas.json («Alta y Baja Edad Media»). Como en el Tema 6, los juegos de la sala
no se tocan. Copia previa: tools/index_antes_t7.html"""
import os, json, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
import construir_fichas as CF
if not os.path.exists('tools/index_antes_t7.html'): shutil.copy('index.html', 'tools/index_antes_t7.html')
h = open('index.html', encoding='utf-8').read()
if '7:"img/t7/' not in h:
    a = h.index('const TEMA_IMG={'); b = h.index('}', a)
    h = h[:b] + ',7:"img/t7/s15.jpg"' + h[b:]
if '--ln-med' not in h:
    h = h.replace('--ln-inc2:#E3D19A;', '--ln-inc2:#E3D19A;--ln-med:#3F51B5;--ln-med2:#B3BCE8;', 1)
    h = h.replace('html.dark{--ln-mes:#8DB548;', 'html.dark{--ln-med:#7986CB;--ln-med2:#283265;--ln-mes:#8DB548;', 1)
    css = '.ln-era.c-med{background:var(--ln-med)}.ln-era.c-med.alt{background:var(--ln-med2);color:#1d252d}.ln-sw.c-med{background:var(--ln-med)}'
    k = h.index('.ln-sw.c-inc{background:var(--ln-inc)}') + len('.ln-sw.c-inc{background:var(--ln-inc)}')
    h = h[:k] + css + h[k:]
assert '7:"img/t7/s15.jpg"' in h and h.count('--ln-med:') == 2 and 'c-med.alt' in h
open('index.html', 'w', encoding='utf-8').write(h)
sl = {s['slide']: s for s in json.load(open('tools/fuentes/t7_slides.json'))}
def fuente(n):
    out = []
    for p in sl[n]['paras']:
        if CF.is_ref(p):
            m = re.match(r"^(.+?)\s*\((\d{4}[a-z]?|\d{4}-\d{4}|s\. f\.)", p)
            if m:
                au = m.group(1).strip().rstrip(',')
                parts = [x.strip() for x in re.split(r",\s*(?:y\s+)?|\s+y\s+", au) if x.strip()]
                surn = [x for x in parts if not re.fullmatch(r"(?:[A-ZÁÉÍÓÚ]\.[\s-]*)+(?:[A-ZÁÉÍÓÚ]\.)?(?:,?\s*III)?(?:\s+(?:de|del))?", x) and x not in ('et al.', 'III')]
                if len(surn) > 2: a = surn[0] + ' et al.'
                elif len(surn) == 2: a = surn[0] + ' y ' + surn[1]
                else: a = surn[0] if surn else au
                out.append(f"{a} ({m.group(2)})")
    return '; '.join(dict.fromkeys(out))
L = json.load(open('data/linea.json')); T = json.load(open('tools/linea_t7.json'))
L['civs'] = [c for c in L['civs'] if c['id'] != 'med'] + T['civs']
L['eras'] = [e for e in L['eras'] if e.get('tema') != 7] + T['eras']
for x in T['hitos']: x['s'] = fuente(x['sl'])
L['hitos'] = [x for x in L['hitos'] if x.get('tema') != 7] + T['hitos']
json.dump(L, open('data/linea.json', 'w'), ensure_ascii=False, indent=1)
for x in T['hitos']: print(x['id'], x['sl'], '|', x['s'])
t = json.load(open('data/temas.json'))
for e in t['temas']:
    if e['num'] == 7: e.update({'available': True, 'title': {'es': 'Alta y Baja Edad Media', 'en': 'Early and Late Middle Ages'}})
t['version'] = '2026-12-10'
json.dump(t, open('data/temas.json', 'w'), ensure_ascii=False, indent=2)
print('ok')
