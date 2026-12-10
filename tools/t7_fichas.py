#!/usr/bin/env python3
"""Tema 7 (Alta y Baja Edad Media) en Historiapp, 10-12-2026: fichas ES/EN desde el texto de pantalla, como el Tema 6 (tools/t6_fichas.py).
Cuerpo en castellano: «TEMAS NUEVOS/TEMA 7. Alta y Baja Edad Media.pptx» (tools/fuentes/t7_slides.json).
Cuerpo en inglés: «HISTORY OF SPORTS/NEW TOPICS/Topic 7. Early and Late Middle Ages.pptx» (tools/fuentes/t7_slides_en.json).
No se usan las notas del orador. Apartados en tools/secciones_t7.json; imágenes en img/t7 (tools/t7_imgsel.json, tools/t7_imagenes.py).
Las diapositivas consecutivas con el mismo título (Introducción histórica, Los torneos, Las justas, Jeu de Paume) forman una sola ficha.
Uso: python3 tools/t7_fichas.py"""
import json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
import construir_fichas as CF

ES = {x['slide']: x for x in json.load(open('tools/fuentes/t7_slides.json'))}
EN = {x['slide']: x for x in json.load(open('tools/fuentes/t7_slides_en.json'))}
SECS = json.load(open('tools/secciones_t7.json'))
SEL = json.load(open('tools/t7_imgsel.json'))
GRAF_EN = {'s07_1', 's20_1', 's38_1'}
se = json.load(open('tools/secciones_en.json')); se.update({s['code']: s['title']['en'] for s in SECS})
json.dump(se, open('tools/secciones_en.json', 'w'), ensure_ascii=False, indent=1)

DIV = {10, 24, 30}                # portadillas de apartado
SKIP = {1, 39, 40, 41, 42}        # portada, referencias y cierre
TIT = {15: ('Los torneos', 'Tournaments'), 18: ('Las justas', 'Jousts')}   # título en cuadro de texto, no en marcador
CAP = re.compile(r'\s·\s')

def is_ref(p):
    return (CF.is_ref(p) or '(s. f.)' in p or '(n.d.)' in p or p.startswith(('Elaboración propia', "Author's elaboration"))
            or re.search(r'\(\d{4}[ab]?(-\d{4})?(, [^)]*)?\)\. [A-Z«]', p) is not None)
def sec_of(n):
    for s in SECS:
        a, b = s['slides']
        if a <= n <= b: return s['code']
    return '7.1'
def limpio(paras, title):
    out = []
    for p in paras:
        p = p.strip()
        if len(p) < 4 or is_ref(p) or p.isdigit() or p.lower() == (title or '').lower(): continue
        if CAP.search(p) and len(p) < 260: continue                     # pie de imagen
        if len(p) < 70 and not p.endswith(('.', ':', '?')): continue     # subtítulos y rótulos
        out.append(p)
    return out
def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()[:40].strip('-')
def P(n, i, L): return (ES if L == 'es' else EN)[n]['paras'][i]

fichas = []
for n in sorted(ES):
    if n in SKIP or n in DIV: continue
    e, en = ES[n], EN[n]
    assert len(e['paras']) == len(en['paras']), ('diapositiva con párrafos distintos en ES y EN', n)
    t_es, t_en = TIT.get(n, ((e['title'] or '').strip(), (en['title'] or '').strip()))
    imgs = []
    for k, v in SEL.items():
        if int(k[1:3]) != n: continue
        if k in GRAF_EN:
            imgs += [{'src': f"img/t7/{v['img']}.jpg", 'caption': v.get('cap', {}), 'lang': 'es'},
                     {'src': f"img/t7/{v['img']}_en.jpg", 'caption': v.get('cap', {}), 'lang': 'en'}]
        else: imgs.append({'src': f"img/t7/{v['img']}.jpg", 'caption': v.get('cap', {})})
    body_es, body_en = limpio(e['paras'], t_es), limpio(en['paras'], t_en)
    if n == 4:
        body_es = ['Alta Edad Media (siglos V-X). ' + P(4, 4, 'es'), P(4, 5, 'es'), P(4, 6, 'es'), 'Baja Edad Media (siglos XI-XV). ' + P(4, 7, 'es'), P(4, 8, 'es'), P(4, 9, 'es')]
        body_en = ['Early Middle Ages (5th-10th centuries). ' + P(4, 4, 'en'), P(4, 5, 'en'), P(4, 6, 'en'), 'Late Middle Ages (11th-15th centuries). ' + P(4, 7, 'en'), P(4, 8, 'en'), P(4, 9, 'en')]
    if n == 9: body_es, body_en = [], []            # solo pies de foto
    if n == 14:
        lab = {'es': ['Torneo (batalla simulada, fiesta colectiva). ', 'Justa (dos caballeros, combate individual). ',
                      'Paso de armas (desafío voluntario, hazaña personal). ', 'Duelo (juicio por combate, justicia). '],
               'en': ['Tournament (mock battle, collective festival). ', 'Joust (two knights, single combat). ',
                      "Pas d'armes (voluntary challenge, personal feat). ", 'Duel (trial by combat, justice). ']}
        body_es = [P(14, 0, 'es')] + [lab['es'][i] + P(14, 9 + i, 'es') for i in range(4)]
        body_en = [P(14, 0, 'en')] + [lab['en'][i] + P(14, 9 + i, 'en') for i in range(4)]
    refs = [p for p in e['paras'] if is_ref(p) and not p.startswith('Elaboración propia')]
    refs_en = [p for p in en['paras'] if is_ref(p) and not p.startswith("Author's elaboration")]
    if not t_es or (fichas and fichas[-1]['title']['es'] == t_es):
        f = fichas[-1]; f['slides'].append(n); f['images'] += imgs; f['refs'] += refs; f['refs_en'] += refs_en
        f['body']['es'] += body_es; f['body']['en'] += body_en
        continue
    fichas.append({'id': slug(t_es), 'sec': sec_of(n), 'title': {'es': t_es, 'en': t_en}, 'slides': [n], 'images': imgs,
                   'source': 'diapositiva', 'essay': {'es': [], 'en': []}, 'body': {'es': body_es, 'en': body_en},
                   'slide': {'es': [], 'en': []}, 'refs': refs, 'refs_en': refs_en})
seen = {}
for f in fichas:
    assert f['id'] not in seen, f['id']; seen[f['id']] = 1
    for k in ('refs', 'refs_en'): f[k] = list(dict.fromkeys(f[k]))
for k, f in enumerate(fichas, 1): f['code'] = f"H7·{k:02d}"
d = json.load(open('data/tema07.json')) if os.path.exists('data/tema07.json') else {}
d.update({'id': 't7', 'num': 7, 'title': {'es': 'Alta y Baja Edad Media', 'en': 'Early and Late Middle Ages'},
          'unit': {'es': 'Unidad Didáctica IV. El deporte en la Edad Media', 'en': 'Teaching Unit IV. Sport in the Middle Ages'}})
d['sections'] = [{'code': s['code'], 'title': s['title'], 'intro': {'es': [], 'en': []}, 'refs': []} for s in SECS]
d['fichas'] = fichas
json.dump(d, open('data/tema07.json', 'w'), ensure_ascii=False, indent=1)
for f in fichas:
    print(f['code'], f['id'], f['sec'], f['slides'], '|', f['title']['en'][:34], len(f['images']), len(f['body']['es']), len(f['body']['en']), len(f['refs']), len(f['refs_en']))
