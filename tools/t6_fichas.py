#!/usr/bin/env python3
"""Tema 6 (Aztecas e Incas) en Historiapp, 30-11-2026: fichas ES/EN desde el texto de pantalla, como el Tema 5 (tools/t5_fichas.py).
Cuerpo en castellano: «TEMAS NUEVOS/TEMA 6. Aztecas e Incas.pptx» (tools/fuentes/t6_slides.json).
Cuerpo en inglés: «HISTORY OF SPORTS/NEW TOPICS/Topic 6. Aztecs and Incas.pptx» (tools/fuentes/t6_slides_en.json).
No se usan las notas del orador. Apartados en tools/secciones_t6.json; imágenes en img/t6 (tools/t6_imgsel.json, tools/t6_imagenes.py).
Hace también lo que en el Tema 5 hacía tools/t5_imagenes_en.py: gráficos ingleses con "lang" y referencias inglesas (refs_en).
Uso: python3 tools/t6_fichas.py"""
import json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
import construir_fichas as CF

ES = {x['slide']: x for x in json.load(open('tools/fuentes/t6_slides.json'))}
EN = {x['slide']: x for x in json.load(open('tools/fuentes/t6_slides_en.json'))}
SECS = json.load(open('tools/secciones_t6.json'))
SEL = json.load(open('tools/t6_imgsel.json'))
GRAF_EN = {'s05_1', 's06_1', 's16_1', 's20_2', 's34_1', 's42_1'}
se = json.load(open('tools/secciones_en.json')); se.update({s['code']: s['title']['en'] for s in SECS})
json.dump(se, open('tools/secciones_en.json', 'w'), ensure_ascii=False, indent=1)

DIV = {7, 18, 32}                 # portadillas de apartado
SKIP = {1, 2, 17, 44, 45, 46}     # portada, índice, diapositiva de vídeos, referencias y cierre
CAP = re.compile(r'\s·\s')
SUF = {'6.3': 'azteca', '6.4': 'inca'}

def is_ref(p):
    return (CF.is_ref(p) or '(s. f.)' in p or '(n.d.)' in p or p.startswith(('Elaboración propia', "Author's elaboration"))
            or re.search(r'\(\d{4}(-\d{4})?(, [^)]*)?\)\. [A-Z«]', p) is not None)
def sec_of(n):
    for s in SECS:
        a, b = s['slides']
        if a <= n <= b: return s['code']
    return '6.1'
def limpio(paras, title):
    out = []
    for p in paras:
        p = p.strip()
        if len(p) < 4 or is_ref(p) or p.isdigit() or p.lower() == (title or '').lower(): continue
        if CAP.search(p) and len(p) < 260: continue                     # pie de imagen
        if len(p) < 70 and not p.endswith(('.', ':', '?')): continue     # subtítulo, lugar y fecha, rótulos
        out.append(p)
    return out
def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()[:40].strip('-')

fichas = []
for n in sorted(ES):
    if n in SKIP or n in DIV: continue
    e, en = ES[n], EN[n]
    assert len(e['paras']) == len(en['paras']), ('diapositiva con párrafos distintos en ES y EN', n)
    title = (e['title'] or '').strip()
    imgs = []
    for k, v in SEL.items():
        if int(k[1:3]) != n: continue
        if k in GRAF_EN:
            imgs += [{'src': f"img/t6/{v['img']}.jpg", 'caption': v.get('cap', {}), 'lang': 'es'},
                     {'src': f"img/t6/{v['img']}_en.jpg", 'caption': v.get('cap', {}), 'lang': 'en'}]
        else: imgs.append({'src': f"img/t6/{v['img']}.jpg", 'caption': v.get('cap', {})})
    body_es, body_en = limpio(e['paras'], title), limpio(en['paras'], en['title'])
    refs = [p for p in e['paras'] if is_ref(p) and not p.startswith('Elaboración propia')]
    refs_en = [p for p in en['paras'] if is_ref(p) and not p.startswith("Author's elaboration")]
    if not title:                 # 11 y 12 van con «Las canchas»; 38, con «Actividades físicas de los incas»
        f = fichas[-1]; f['slides'].append(n); f['images'] += imgs; f['refs'] += refs; f['refs_en'] += refs_en
        f['body']['es'] += body_es; f['body']['en'] += body_en
        continue
    sec = sec_of(n)
    fichas.append({'id': slug(title), 'sec': sec, 'title': {'es': title, 'en': en['title'].strip()}, 'slides': [n], 'images': imgs,
                   'source': 'diapositiva', 'essay': {'es': [], 'en': []}, 'body': {'es': body_es, 'en': body_en},
                   'slide': {'es': [], 'en': []}, 'refs': refs, 'refs_en': refs_en})

# cuerpos especiales: listas con rótulo sin punto (9) y lista de infracciones (13)
def P(n, i, L): return (ES if L == 'es' else EN)[n]['paras'][i]
def low(s): return s[0].lower() + s[1:]
for f in fichas:
    if f['slides'] == [9]:
        f['body'] = {L: [('Características comunes. ' if L == 'es' else 'Common features. ') + P(9, 2, L)] + [P(9, i, L) for i in (3, 4, 5, 6)]
                     + [('Características variables. ' if L == 'es' else 'Variable features. ') + P(9, 8, L)] + [P(9, i, L) for i in (9, 10, 11)]
                     for L in ('es', 'en')}
    if f['slides'] == [13]:
        f['body'] = {L: [P(13, 1, L), P(13, 3, L), P(13, 4, L), P(13, 5, L),
                         P(13, 6, L) + ' ' + '; '.join(low(P(13, i, L)) for i in (7, 8, 9, 10)) + '.'] for L in ('es', 'en')}
seen = {}
for f in fichas:
    if f['id'] in seen: f['id'] += '-' + SUF[f['sec']]
    assert f['id'] not in seen, f['id']; seen[f['id']] = 1
    for k in ('refs', 'refs_en'): f[k] = list(dict.fromkeys(f[k]))
for k, f in enumerate(fichas, 1): f['code'] = f"H6·{k:02d}"
d = json.load(open('data/tema06.json')) if os.path.exists('data/tema06.json') else {}
d.update({'id': 't6', 'num': 6, 'title': {'es': 'Aztecas e Incas', 'en': 'Aztecs and Incas'},
          'unit': {'es': 'Unidad Didáctica III. El deporte en las civilizaciones orientales y de la América Precolombina',
                   'en': 'Teaching Unit III. Sport in the Eastern civilisations and pre-Columbian America'}})
d['sections'] = [{'code': s['code'], 'title': s['title'], 'intro': {'es': [], 'en': []}, 'refs': []} for s in SECS]
d['fichas'] = fichas
json.dump(d, open('data/tema06.json', 'w'), ensure_ascii=False, indent=1)
for f in fichas:
    print(f['code'], f['id'], f['sec'], f['slides'], '|', f['title']['en'][:34], len(f['images']), len(f['body']['es']), len(f['body']['en']), len(f['refs']), len(f['refs_en']))
