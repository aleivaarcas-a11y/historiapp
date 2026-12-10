#!/usr/bin/env python3
"""Tema 7 (10-12-2026): vuelca en data/tema07.json los modos de estudio, el mapa, los vídeos, el pódcast y la introducción.
Ejecutar tras tools/t7_fichas.py y tools/t7_modos_build.py. El mapa (tools/t7_mapa.json) cita las diapositivas como «sNN»;
aquí se cambian por la ficha que las contiene. Modos: tools/t7_modos.json (montado el 10-12 con agentes y revisado). Vídeos: el Tema 7 aún no tiene píldoras (lista vacía
y se integrarán cuando existan). Pódcast: vacío hasta que exista el episodio 7."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
d = json.load(open('data/tema07.json'))
m = json.load(open('tools/t7_modos.json'))
for k, v in m.items(): d[k] = v
d.setdefault('videos', [])
mapa = json.load(open('tools/t7_mapa.json'))
SL = {n: f['id'] for f in d['fichas'] for n in f['slides']}
def fid(x):
    mm = re.fullmatch(r's(\d+)', x)
    return SL[int(mm.group(1))] if mm else x
for r in mapa['ramas']:
    for n in r['nodos']:
        n['f'] = fid(n['f'])
        n['fs'] = list(dict.fromkeys(fid(x) for x in n.get('fs', []) if fid(x) != n['f']))
d['mapa'] = mapa
M = json.load(open('tools/mapas.json')); M['7'] = mapa; json.dump(M, open('tools/mapas.json', 'w'), ensure_ascii=False, indent=1)
X = {f"{r['code']}.{i}": n['x'] for r in mapa['ramas'] for i, n in enumerate(r['nodos']) if 'x' in n}
json.dump(X, open('tools/mapa_x_tema07.json', 'w'), ensure_ascii=False, indent=1)
d['intro'] = {
 'es': ['El tema estudia la actividad física en la Europa medieval, desde la caída del Imperio romano de Occidente (476) hasta la toma de Constantinopla (1453). Parte de una sociedad dividida en tres órdenes, de un cristianismo que desconfiaba del cuerpo y de unas condiciones de vida muy duras, que explican por qué la educación física quedó fuera de la escuela y la cultura corporal se refugió en las fiestas populares. El grueso del tema es la caballería, con la formación del caballero y sus prácticas (torneos, justas, pruebas hípicas, paso de armas y duelo judicial), que se fueron reglamentando para reducir su violencia. Siguen las luchas no caballerescas que han llegado hasta hoy y los juegos del resto de la sociedad, como la pelota, el jeu de paume, la soule, el ajedrez y los toros, con una mirada final a la participación de la mujer. El hilo es la pregunta de siempre en la asignatura, quién podía ejercitarse, para qué y ante quién.'],
 'en': ["The topic studies physical activity in medieval Europe, from the fall of the Western Roman Empire (476) to the capture of Constantinople (1453). It starts from a society divided into three orders, a Christianity that distrusted the body and very harsh living conditions, which explain why physical education was left out of school and bodily culture took refuge in popular festivals. The core of the topic is chivalry, with the training of the knight and his practices (tournaments, jousts, tests of horsemanship, the pas d'armes and the judicial duel), which were gradually regulated to reduce their violence. Then come the non-chivalric forms of wrestling that have survived to the present day and the games of the rest of society, such as ball games, jeu de paume, soule, chess and bullfighting, with a final look at the participation of women. The thread is the course's perennial question, who could exercise, what for and before whom."]}
d.setdefault('podcast', [])
ORDER = ['id', 'num', 'title', 'unit', 'cards', 'glossary', 'timeline', 'sources', 'match', 'myths', 'quiz', 'videos', 'intro', 'sections', 'fichas', 'mapa', 'podcast']
d = {k: d[k] for k in ORDER if k in d} | {k: v for k, v in d.items() if k not in ORDER}
json.dump(d, open('data/tema07.json', 'w'), ensure_ascii=False, indent=1)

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
for w in re.findall(r'.{30}[—–].{30}', s): bad.append(('guion', w))
print('errores:', bad)
print({k: len(d[k]) for k in ['fichas', 'cards', 'glossary', 'timeline', 'sources', 'match', 'myths', 'quiz', 'videos', 'podcast']}, 'nodos del mapa:', sum(len(r['nodos']) for r in d['mapa']['ramas']))
