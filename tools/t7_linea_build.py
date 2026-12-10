#!/usr/bin/env python3
"""Tema 7 (10-12-2026): eras e hitos de la Línea en tools/linea_t7.json. La explicación de cada hito copia el texto de pantalla
(tools/fuentes/t7_slides.json y t7_slides_en.json); preguntas con la correcta en primer lugar. Uso: python3 tools/t7_linea_build.py"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
ES = {x['slide']: x['paras'] for x in json.load(open('tools/fuentes/t7_slides.json'))}
EN = {x['slide']: x['paras'] for x in json.load(open('tools/fuentes/t7_slides_en.json'))}
def B(a, b): return {'es': a, 'en': b}
def H(id_, k, y, sl, d, t, xi, q, o):
    x = {'es': ' '.join(ES[sl][i] for i in xi), 'en': ' '.join(EN[sl][i] for i in xi)} if isinstance(xi, (list, tuple)) else xi
    return {'id': 'med-' + id_, 'tema': 7, 'civ': 'med', 'k': k, 'y': y, 'sl': sl,
            'es': {'d': d['es'], 't': t['es'], 'x': x['es'], 'q': q['es'], 'o': o['es']},
            'en': {'d': d['en'], 't': t['en'], 'x': x['en'], 'q': q['en'], 'o': o['en']}}
civs = [{'id': 'med', 'name': B('Europa medieval', 'Medieval Europe')}]
eras = [{'tema': 7, 'civ': 'med', 'from': 476, 'to': 1000, 'n': B('Alta Edad Media', 'Early Middle Ages'), 'f': B('Siglos V-X', '5th-10th centuries'), 'inter': 0},
        {'tema': 7, 'civ': 'med', 'from': 1000, 'to': 1453, 'n': B('Baja Edad Media', 'Late Middle Ages'), 'f': B('Siglos XI-XV', '11th-15th centuries'), 'inter': 0}]
hitos = [
 H('395', 'h', 395, 2, B('395 d. C.', 'AD 395'), B('Teodosio reparte el Imperio', 'Theodosius divides the Empire'), [1],
   B('¿Qué parte del Imperio que Teodosio repartió en 395 sobrevivió a la Edad Media?', 'Which part of the Empire that Theodosius divided in 395 survived into the Middle Ages?'),
   B(['La mitad oriental', 'La mitad occidental', 'Las dos mitades, ya reunidas', 'Ninguna de las dos'], ['The eastern half', 'The western half', 'Both halves, reunited', 'Neither of them'])),
 H('476', 'h', 476, 2, B('476 d. C.', 'AD 476'), B('Cae el Imperio romano de Occidente', 'The Western Roman Empire falls'), [0],
   B('¿Qué dos acontecimientos marcan el principio y el final de la Edad Media?', 'Which two events mark the beginning and the end of the Middle Ages?'),
   B(['La caída de Roma (476) y la toma de Constantinopla (1453)', 'La división del Imperio (395) y la Peste Negra (1348)', 'Las invasiones vikingas y el descubrimiento de América', 'La coronación de Carlomagno y la caída de Granada'],
     ['The fall of Rome (476) and the capture of Constantinople (1453)', 'The division of the Empire (395) and the Black Death (1348)', 'The Viking invasions and the discovery of America', "Charlemagne's coronation and the fall of Granada"])),
 H('feudal', 'h', 850, 4, B('Siglos IX-X', '9th-10th centuries'), B('Ataques vikingos y feudalismo', 'Viking raids and feudalism'), [4, 5],
   B('¿Qué se recibía a cambio de servicio militar y fidelidad en el feudalismo?', 'What was received in exchange for military service and loyalty under feudalism?'),
   B(['Tierras, los feudos', 'Un sueldo en monedas de oro', 'El derecho a celebrar torneos', 'La exención de pagar al rey'], ['Lands, the fiefs', 'A wage in gold coins', 'The right to hold tournaments', 'Exemption from paying the king'])),
 H('clermont', 'd', 1130, 16, B('1130', '1130'), B('Clermont condena los torneos', 'Clermont condemns tournaments'), [1],
   B('¿Por qué condenó la Iglesia los torneos desde el concilio de Clermont?', 'Why did the Church condemn tournaments from the Council of Clermont onwards?'),
   B(['Por la brutalidad de los torneos «a melé»', 'Porque se celebraban en días de fiesta', 'Porque en ellos participaban mujeres', 'Porque se apostaba dinero en ellos'], ['Because of the brutality of mêlée tournaments', 'Because they were held on feast days', 'Because women took part in them', 'Because money was wagered on them'])),
 H('partidas', 'd', 1265, 13, B('1265', '1265'), B('Las Siete Partidas', 'The Siete Partidas'), [2, 3, 4, 5],
   B('Según las Siete Partidas, ¿qué podía costarle a un caballero apostar sus armas o su caballo?', 'According to the Siete Partidas, what could betting his weapons or his horse cost a knight?'),
   B(['La expulsión del cuerpo de caballería', 'Una multa de cien maravedíes', 'La prohibición de justar un año', 'La pérdida de su feudo'], ['Expulsion from the order of knighthood', 'A fine of one hundred maravedís', 'A one-year ban on jousting', 'The loss of his fief'])),
 H('cantigas', 'd', 1270, 31, B('H. 1270-1282', 'c. 1270-1282'), B('Las Cantigas y «ferir la pelota»', "The Cantigas and ‘ferir la pelota’"), [0, 1],
   B('¿Qué deja ver la cantiga 42 sobre los juegos de pelota medievales?', 'What does cantiga 42 show about medieval ball games?'),
   B(['Que seguían presentes y los jugaban jóvenes', 'Que solo los jugaban los clérigos', 'Que estaban prohibidos en Castilla', 'Que se jugaban siempre a caballo'], ['That they were still common among young people', 'That only clerics played them', 'That they were banned in Castile', 'That they were always played on horseback'])),
 H('libro', 'd', 1283, 35, B('1283', '1283'), B('Libro de los juegos de Alfonso X', 'Book of Games of Alfonso X'), [1, 2],
   B('¿Por qué obligaba Alfonso X a sus nobles a jugar al ajedrez?', 'Why did Alfonso X oblige his nobles to play chess?'),
   B(['Para mejorar su estrategia en batalla', 'Para recaudar las apuestas de la corte', 'Para alejarlos del juego de dados', 'Para preparar los torneos'], ['To improve their strategy in battle', 'To collect the wagers of the court', 'To keep them away from dice', 'To prepare for tournaments'])),
 H('luisx', 'd', 1316, 33, B('1316', '1316'), B('Luis X y el jeu de paume', 'Louis X and jeu de paume'), [4],
   B('Según la tradición, ¿qué le ocurrió a Luis X de Francia en 1316?', 'According to tradition, what happened to Louis X of France in 1316?'),
   B(['Murió tras jugar y beber mucho vino frío', 'Prohibió el juego en todo su reino', 'Ganó el primer torneo de paume', 'Fundó la primera pista cubierta'], ['He died after playing and drinking much cold wine', 'He banned the game throughout his kingdom', 'He won the first paume tournament', 'He founded the first covered court'])),
 H('banda', 'd', 1330, 19, B('H. 1330', 'c. 1330'), B('Reglas de la justa de Alfonso XI', 'Alfonso XI’s jousting rules'), [1],
   B('¿Qué contaba el sistema de puntuación de las justas corteses?', 'What did the scoring system of courtly jousts count?'),
   B(['Las lanzas, que se sumaban o restaban', 'Los caballos derribados en la liza', 'El tiempo que duraba cada combate', 'Las heridas causadas al rival'], ['Lances, which were added or subtracted', 'The horses brought down in the lists', 'The time each bout lasted', 'The wounds inflicted on the opponent'])),
 H('peste', 'h', 1348, 4, B('1348', '1348'), B('La Peste Negra', 'The Black Death'), [9],
   B('¿Cuánto tardó Europa en recuperarse de los conflictos que siguieron a la Peste Negra?', 'How long did Europe take to recover from the conflicts that followed the Black Death?'),
   B(['Un siglo', 'Una década', 'Tres siglos', 'Nunca se recuperó'], ['A century', 'A decade', 'Three centuries', 'It never recovered'])),
 H('paris', 'd', 1397, 33, B('1397', '1397'), B('París prohíbe la pelota a los trabajadores', 'Paris bans ball games for workers'), [3],
   B('¿Qué prohibió el preboste de París en 1397?', 'What did the provost of Paris forbid in 1397?'),
   B(['Dejar el trabajo para jugar al jeu de paume', 'Jugar a la soule dentro de la ciudad', 'Celebrar torneos en días laborables', 'Apostar en las partidas de ajedrez'], ['Leaving work to play jeu de paume', 'Playing soule inside the city', 'Holding tournaments on working days', 'Betting on games of chess'])),
 H('paso', 'd', 1434, 22, B('1434', '1434'), B('El Paso Honroso', 'The Paso Honroso'), [2],
   B('¿Qué hizo Suero de Quiñones en el Paso Honroso de 1434?', 'What did Suero de Quiñones do in the Paso Honroso of 1434?'),
   B(['Defender un puente durante un mes', 'Ganar la primera justa con tela', 'Escribir un manual de esgrima', 'Prohibir los rieptos en León'], ['Hold a bridge for a month', 'Win the first joust with a tilt', 'Write a fencing manual', 'Ban rieptos in León'])),
 H('1453', 'h', 1453, 2, B('1453', '1453'), B('Los turcos toman Constantinopla', 'The Turks take Constantinople'), [0],
   B('¿De qué imperio era capital Constantinopla cuando la tomaron los turcos?', 'Of which empire was Constantinople the capital when the Turks took it?'),
   B(['Del Imperio bizantino', 'Del Sacro Imperio', 'Del Imperio carolingio', 'Del Imperio otomano'], ['The Byzantine Empire', 'The Holy Roman Empire', 'The Carolingian Empire', 'The Ottoman Empire'])),
 H('rene', 'd', 1460, 17, B('H. 1460', 'c. 1460'), B('René d’Anjou recopila las normas', 'René of Anjou compiles the rules'), [1, 2, 3, 4, 5],
   B('¿Cuál de estas era una norma de los torneos corteses?', 'Which of these was a rule of courtly tournaments?'),
   B(['No herir la montura del rival', 'Golpear solo en las piernas', 'Combatir con armas de hierro', 'Atacar en grupo al más fuerte'], ["Not to wound the opponent's mount", 'To strike only at the legs', 'To fight with iron weapons', 'To attack the strongest in a group'])),
 H('tiptoft', 'd', 1466, 20, B('1466', '1466'), B('Las ordenanzas de Tiptoft', "Tiptoft's ordinances"),
   B('En las ordenanzas inglesas de John Tiptoft, romper la lanza en el cuerpo del rival sumaba una lanza, en el yelmo dos, y derribar o desarmar al rival tres. Romper la lanza en la silla o golpear la tela restaba lanzas, y herir al caballo dejaba sin premio.',
     "In John Tiptoft's English ordinances, breaking the lance on the opponent's body added one lance, on the helm two, and unhorsing or disarming the opponent three. Breaking the lance on the saddle or striking the tilt deducted lances, and striking the horse meant losing the prize."),
   B('En las ordenanzas de Tiptoft, ¿qué jugada sumaba más lanzas?', "In Tiptoft's ordinances, which action added the most lances?"),
   B(['Derribar o desarmar al rival', 'Romper la lanza en el yelmo', 'Romper la lanza en el cuerpo', 'Golpear la tela del rival'], ['Unhorsing or disarming the opponent', 'Breaking the lance on the helm', 'Breaking the lance on the body', "Striking the opponent's tilt"])),
 H('talhoffer', 'd', 1467, 25, B('1467', '1467'), B('El manual de Talhoffer', "Talhoffer's manual"), [4, 5],
   B('¿Qué era el rossfechten?', 'What was rossfechten?'),
   B(['El ringen montado a caballo', 'Una lucha suiza con cinturones', 'Un juego de pelota alemán', 'La esgrima con espada y broquel'], ['Ringen on horseback', 'A Swiss wrestling with belts', 'A German ball game', 'Fencing with sword and buckler'])),
 H('toledo', 'd', 1480, 23, B('1480', '1480'), B('Las Cortes de Toledo prohíben los rieptos', 'The Cortes of Toledo ban rieptos'), [2],
   B('¿Por qué cayeron en desuso los duelos judiciales al final de la Edad Media?', 'Why did judicial duels fall into disuse at the end of the Middle Ages?'),
   B(['Los reyes reservaron la justicia a sus tribunales', 'La Iglesia excomulgó a los duelistas', 'Ya no quedaban caballeros armados', 'Las armas de fuego los hicieron inútiles'], ['Kings reserved justice for their own courts', 'The Church excommunicated duellists', 'There were no armed knights left', 'Firearms made them useless'])),
]
hitos.sort(key=lambda x: x['y'])
json.dump({'civs': civs, 'eras': eras, 'hitos': hitos}, open('tools/linea_t7.json', 'w'), ensure_ascii=False, indent=1)
for h in hitos: print(h['id'], h['y'], h['sl'], h['es']['x'][:60])
