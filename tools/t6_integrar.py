#!/usr/bin/env python3
"""Tema 6 (30-11-2026): vuelca en data/tema06.json los modos de estudio, el mapa, los vídeos, el pódcast y la introducción.
Ejecutar tras tools/t6_fichas.py y tools/t6_modos_build.py. El mapa (tools/t6_mapa.json) cita las diapositivas como «sNN»;
aquí se cambian por la ficha que las contiene. Vídeos: tools/videos_t6.json si existe y están sus ficheros (si no, lista vacía
y se integran después con tools/t6_videos_integrar.py). Pódcast: vacío hasta que exista el episodio 6 (tools/t6_podcast_integrar.py)."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
d = json.load(open('data/tema06.json'))
m = json.load(open('tools/t6_modos.json'))
for k, v in m.items(): d[k] = v
d.setdefault('videos', [])
mapa = json.load(open('tools/t6_mapa.json'))
SL = {n: f['id'] for f in d['fichas'] for n in f['slides']}
def fid(x):
    mm = re.fullmatch(r's(\d+)', x)
    return SL[int(mm.group(1))] if mm else x
for r in mapa['ramas']:
    for n in r['nodos']:
        n['f'] = fid(n['f'])
        n['fs'] = list(dict.fromkeys(fid(x) for x in n.get('fs', []) if fid(x) != n['f']))
d['mapa'] = mapa
M = json.load(open('tools/mapas.json')); M['6'] = mapa; json.dump(M, open('tools/mapas.json', 'w'), ensure_ascii=False, indent=1)
X = {f"{r['code']}.{i}": n['x'] for r in mapa['ramas'] for i, n in enumerate(r['nodos']) if 'x' in n}
json.dump(X, open('tools/mapa_x_tema06.json', 'w'), ensure_ascii=False, indent=1)
d['intro'] = {
 'es': ['El tema estudia la actividad física en la América precolombina a través de dos grandes áreas culturales, Mesoamérica y los Andes, desde las primeras canchas del juego de pelota, hacia 1650 a. C., hasta la conquista española del siglo XVI. Abre el recorrido el juego de pelota mesoamericano, a la vez deporte, apuesta y rito; sigue el imperio mexica, donde la educación, la guerra, el sacrificio y la fiesta daban sentido a carreras, combates, acrobacias y juegos de azar, y termina en el imperio inca, con sus plazas y kallankas, el huarachico de los jóvenes nobles y los chasquis. El hilo es la pregunta de siempre en la asignatura, quién podía ejercitarse, para qué y ante quién, y con qué fuentes lo sabemos, puesto que casi todo procede de canchas, imágenes y cronistas que escribieron después de la conquista.'],
 'en': ["The topic studies physical activity in pre-Columbian America through two great cultural areas, Mesoamerica and the Andes, from the first ballcourts, around 1650 BC, to the Spanish conquest of the 16th century. The Mesoamerican ballgame, at once sport, wager and rite, opens the journey; it continues with the Mexica empire, where education, war, sacrifice and festival gave meaning to races, combats, acrobatics and games of chance, and ends with the Inca empire, with its plazas and kallankas, the huarachico of the young nobles and the chasquis. The thread is the course's perennial question, who could exercise, what for and before whom, and from which sources we know it, since almost everything comes from courts, images and chroniclers who wrote after the conquest."]}
d.setdefault('podcast', [])
ORDER = ['id', 'num', 'title', 'unit', 'cards', 'glossary', 'timeline', 'sources', 'match', 'myths', 'quiz', 'videos', 'intro', 'sections', 'fichas', 'mapa', 'podcast']
d = {k: d[k] for k in ORDER if k in d} | {k: v for k, v in d.items() if k not in ORDER}
json.dump(d, open('data/tema06.json', 'w'), ensure_ascii=False, indent=1)

# ---------------- comprobaciones ----------------
ids = {f['id'] for f in d['fichas']}; secs = {s['code'] for s in d['sections']}
bad = []
def ok_pair(o, where):
    if isinstance(o, dict) and set(o) >= {'es', 'en'}:
        if not (o['es'] and o['en']) and o != {'es': [], 'en': []}: bad.append(('par incompleto', where))
for r in d['mapa']['ramas']:
    for n in r['nodos']:
        for f in [n['f']] + n.get('fs', []):
            if f not in ids: bad.append(('mapa', f))
        if len(n['x']['es']) != len(n['x']['en']): bad.append(('mapa x', n['t']['es']))
for k in ['cards', 'glossary', 'sources', 'myths', 'quiz', 'match', 'timeline', 'videos']:
    for i, it in enumerate(d[k]):
        if it.get('sec') and not any(it['sec'] == s or it['sec'].startswith(s + '.') for s in secs): bad.append((k, i, it['sec']))
        for kk, vv in it.items():
            ok_pair(vv, f'{k}[{i}].{kk}')
            if isinstance(vv, list):
                for j, o in enumerate(vv): ok_pair(o, f'{k}[{i}].{kk}[{j}]')
for k in ('quiz', 'sources'):
    for i, it in enumerate(d[k]):
        if it['answer'] != 0 or len(it['options']) != 4: bad.append((k, i, 'respuesta'))
for c in d['cards']:
    if not os.path.exists(c['img']): bad.append(c['img'])
for f in d['fichas']:
    for im in f['images']:
        if not os.path.exists(im['src']): bad.append(im['src'])
    if bool(f['body']['es']) != bool(f['body']['en']) or len(f['body']['es']) != len(f['body']['en']): bad.append(('cuerpo', f['code']))
s = json.dumps({k: d[k] for k in ['cards', 'glossary', 'timeline', 'sources', 'match', 'myths', 'quiz', 'mapa', 'intro']}, ensure_ascii=False)
for w in re.findall(r'.{40}\b[Mm]ayas?\b.{20}', s): bad.append(('maya', w))
for w in re.findall(r'.{30}[—–].{30}', s): bad.append(('guion', w))
print('errores:', bad)
print({k: len(d[k]) for k in ['fichas', 'cards', 'glossary', 'timeline', 'sources', 'match', 'myths', 'quiz', 'videos', 'podcast']}, 'nodos del mapa:', sum(len(r['nodos']) for r in d['mapa']['ramas']))
