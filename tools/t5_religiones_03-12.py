#!/usr/bin/env python3
"""Tema 5 en Historiapp, 03-12-2026: ficha y nodo del mapa de la diapositiva nueva 52, «Las religiones de la India».
Texto de pantalla del Tema 5 (castellano) y del Topic 5 (inglés). La ficha va entre «Introducción histórica» (India) y
«La sociedad india»; se renumeran los códigos H5·31-H5·40 y las diapositivas de las fichas posteriores (+1).
Ojo: si se vuelve a ejecutar t5_integrar.py / t5_fichas.py, esta ficha se pierde hasta que t5_slides.json recoja la diapositiva 52.
Uso: python3 tools/t5_religiones_03-12.py"""
import json, os, shutil
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
P = 'data/tema05.json'
d = json.load(open(P, encoding='utf-8'))
if any(f['id'] == 'las-religiones-de-la-india' for f in d['fichas']):
    raise SystemExit('La ficha ya está.')
os.makedirs('tools/_antes_t5_religiones_03-12', exist_ok=True)
shutil.copy(P, 'tools/_antes_t5_religiones_03-12/tema05.json')

ficha = {
 'id': 'las-religiones-de-la-india', 'sec': '5.3.1',
 'title': {'es': 'Las religiones de la India', 'en': 'The religions of India'},
 'slides': [52],
 'images': [{'src': 'img/t5/s52r_1.jpg', 'caption': {'es': 'Ghats de Benarés sobre el Ganges · India', 'en': 'Ghats of Varanasi on the Ganges · India'}}],
 'source': 'diapositiva', 'essay': {'es': [], 'en': []},
 'body': {
  'es': [
   'La India es la cuna de varias religiones que todavía se practican, y de ellas dependían el lugar de cada persona en la sociedad y la forma de entender el cuerpo. Hoy cerca del 80 % de la población es hindú y algo más del 14 %, musulmana, mientras que los sijs rondan el 2 %.',
   'Hinduismo. No tiene fundador y nació de las creencias recogidas en los Vedas. Enseña que el alma renace una y otra vez según sus actos (karma) y que cada persona debe cumplir el deber de su casta (dharma), de modo que la religión sostenía el orden social. Su meta es liberarse de los renacimientos (moksha), por medio del rito, la devoción o la disciplina del cuerpo y de la mente.',
   'Budismo. Nació en el siglo V a. C. en el valle del Ganges con Siddhartha Gautama, el Buda («el despierto»), que enseñó a liberarse del sufrimiento con la meditación y una vida moderada, sin necesidad de los ritos de los brahmanes. Ashoka lo difundió por Asia, aunque en la India decayó y casi había desaparecido en el siglo XIII d. C.',
   'Islam. Llegó con los conquistadores musulmanes y se asentó con el sultanato de Delhi. Enseña un solo Dios y la igualdad de los creyentes, aunque en la India convivió con las castas. Sus cortes llevaron la cultura física persa, y la convivencia entre hindúes y musulmanes marcó el país hasta su división en 1947 d. C.',
   'Sijismo. Nació en el Punjab, en el noroeste, a comienzos del siglo XVI d. C., con Guru Nanak, que predicó la fe en un solo Dios por encima de hindúes y musulmanes y rechazó las castas. Perseguidos por los mogoles, los sijs se organizaron en 1699 d. C. como una comunidad armada, la khalsa, cuyos miembros llevan siempre una espada corta, y después fueron soldados muy apreciados por los británicos.'],
  'en': [
   'India is the cradle of several religions still practised today, and on them depended each person’s place in society and the way the body was understood. Today about 80 % of the population is Hindu and just over 14 % Muslim, while Sikhs account for around 2 %.',
   'Hinduism. It has no founder and grew out of the beliefs gathered in the Vedas. It teaches that the soul is reborn again and again according to its deeds (karma) and that each person must fulfil the duty of their caste (dharma), so religion upheld the social order. Its goal is release from rebirth (moksha), through ritual, devotion or the discipline of body and mind.',
   'Buddhism. It arose in the 5th century BC in the Ganges valley with Siddhartha Gautama, the Buddha (‘the awakened one’), who taught release from suffering through meditation and a moderate life, without the rites of the Brahmins. Ashoka spread it across Asia, although in India it declined and had almost disappeared by the 13th century AD.',
   'Islam. It arrived with the Muslim conquerors and took root with the Delhi sultanate. It teaches one God and the equality of believers, although in India it coexisted with the castes. Its courts brought Persian physical culture, and coexistence between Hindus and Muslims shaped the country until its partition in AD 1947.',
   'Sikhism. It arose in the Punjab, in the north-west, in the early 16th century AD, with Guru Nanak, who preached faith in one God above Hindus and Muslims and rejected caste. Persecuted by the Mughals, the Sikhs organised themselves in AD 1699 as an armed community, the khalsa, whose members always carry a short sword, and later became soldiers highly prized by the British.']},
 'slide': {'es': [], 'en': []},
 'refs': ['Flood, G. (1996). An introduction to Hinduism. Cambridge University Press.',
          'Kulke, H., y Rothermund, D. (2004). A history of India (4.ª ed.). Routledge.'],
 'refs_en': ['Flood, G. (1996). An introduction to Hinduism. Cambridge University Press.',
             'Kulke, H., & Rothermund, D. (2004). A history of India (4th ed.). Routledge.'],
}

F = d['fichas']
pos = next(i for i, f in enumerate(F) if f['id'] == 'introduccion-historica-india') + 1
for f in F:
    f['slides'] = [s + 1 if s >= 52 else s for s in f.get('slides', [])]
ficha['code'] = 'H5·xx'
F.insert(pos, ficha)
for i, f in enumerate(F):
    f['code'] = f'H5·{i + 1:02d}'

nodo = {
 't': {'es': 'Las religiones de la India', 'en': 'The religions of India'},
 'd': {'es': 'La India es la cuna de varias religiones que todavía se practican, y de ellas dependían el lugar de cada persona en la sociedad y la forma de entender el cuerpo.',
       'en': 'India is the cradle of several religions still practised today, and on them depended each person’s place in society and the way the body was understood.'},
 'f': 'las-religiones-de-la-india', 'fs': [], 'sec': '5.3.1',
 'x': {
  'es': [
   {'k': 'concepto', 'v': 'El hinduismo no tiene fundador y enseña que el alma renace según sus actos (karma) y que cada persona debe cumplir el deber de su casta (dharma), de modo que la religión sostenía el orden social.'},
   {'k': 'concepto', 'v': 'El budismo nació en el siglo V a. C. con Siddhartha Gautama, el Buda, que enseñó a liberarse del sufrimiento con la meditación y una vida moderada, y Ashoka lo difundió por Asia, aunque en la India casi había desaparecido en el siglo XIII d. C.'},
   {'k': 'concepto', 'v': 'El islam llegó con los conquistadores musulmanes y se asentó con el sultanato de Delhi, y sus cortes llevaron la cultura física persa.'},
   {'k': 'ejemplo', 'v': 'Los sijs, que siguen a Guru Nanak desde el siglo XVI d. C. y rechazan las castas, se organizaron en 1699 d. C. como una comunidad armada, la khalsa, cuyos miembros llevan siempre una espada corta.'}],
  'en': [
   {'k': 'concepto', 'v': 'Hinduism has no founder and teaches that the soul is reborn according to its deeds (karma) and that each person must fulfil the duty of their caste (dharma), so religion upheld the social order.'},
   {'k': 'concepto', 'v': 'Buddhism arose in the 5th century BC with Siddhartha Gautama, the Buddha, who taught release from suffering through meditation and a moderate life, and Ashoka spread it across Asia, although in India it had almost disappeared by the 13th century AD.'},
   {'k': 'concepto', 'v': 'Islam arrived with the Muslim conquerors and took root with the Delhi sultanate, and its courts brought Persian physical culture.'},
   {'k': 'ejemplo', 'v': 'The Sikhs, who have followed Guru Nanak since the 16th century AD and reject caste, organised themselves in AD 1699 as an armed community, the khalsa, whose members always carry a short sword.'}]},
}
rama = next(r for r in d['mapa']['ramas'] if r['code'] == '5.3')
k = next(i for i, n in enumerate(rama['nodos']) if n.get('f') == 'introduccion-historica-india') + 1
rama['nodos'].insert(k, nodo)

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('Ficha', ficha['code'], 'en la posición', pos + 1, 'de', len(F), '; nodo del mapa en la posición', k + 1)
