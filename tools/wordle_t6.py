#!/usr/bin/env python3
"""Tema 6: palabras del día (wordle) en el bloque WORDS de index.html y copia en tools/wordle_palabras.js (30-11-2026).
Todas las palabras y definiciones salen del texto de pantalla del Tema 6 (castellano) y del Topic 6 (inglés). Solo de 5, 6 o 7 letras,
que son las que usa la app (WD_LENS). Ejecutar solo cuando nadie más esté tocando index.html."""
import os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
ES = [("QUIPU", "Cordones de colores con nudos en los que las culturas andinas, sin escritura, registraban cuentas y relatos."),
 ("AYLLU", "Comunidad de parientes que poseía en común sus tierras y pastos, base de la sociedad inca."),
 ("TINKU", "«Encuentro», combate ritual entre los miembros de dos ayllus del norte de Potosí, en Bolivia."),
 ("YUGOS", "Objetos de piedra de 18 a 27 kg que imitan el cinturón del jugador de pelota, aunque eran ofrendas."),
 ("ACLLAS", "«Escogidas», niñas que vivían recluidas, tejían las telas finas y preparaban la chicha de los ritos incas."),
 ("CURACA", "Señor local hereditario que el imperio inca mantuvo al frente de su pueblo a cambio de su obediencia."),
 ("CHICHA", "Cerveza de maíz que preparaban las mujeres incas y las acllas para los ritos."),
 ("HUACAS", "Lugares y objetos sagrados de los incas, como las montañas, las fuentes, las rocas o las momias."),
 ("TAMBOS", "Edificios para el descanso y el avituallamiento a lo largo de los caminos incas."),
 ("AZTLAN", "Lugar del norte del que, según sus relatos, salieron los mexicas, y del que viene el nombre de aztecas."),
 ("CANCHA", "Construida solo para el juego de pelota, con un pasillo central entre dos estructuras paralelas."),
 ("PATOLLI", "Juego de mesa más usado por los mexicas, con un tablero de 52 casillas y siempre con apuestas."),
 ("CHASQUI", "Corredor de relevos del Inca, apostado en casetas a lo largo de los caminos."),
 ("VOLADOR", "Danzante que se lanza atado por los tobillos desde lo alto de un palo y da 13 vueltas en su descenso."),
 ("CAPORAL", "El quinto volador, que toca la flauta y el tambor de pie en la punta del palo.")]
EN = [("QUIPU", "Coloured knotted cords on which the Andean cultures, without writing, recorded accounts and stories."),
 ("AYLLU", "Kin community that held its lands and pastures in common, the base of Inca society."),
 ("TINKU", "'Encounter', a ritual combat between members of two ayllus of northern Potosí, in Bolivia."),
 ("YOKES", "Stone objects of 18 to 27 kg that imitate the ballplayer's belt, although they were offerings."),
 ("ACLLAS", "'Chosen ones', girls who lived secluded, wove the fine cloth and prepared the chicha for Inca rites."),
 ("CURACA", "Hereditary local lord whom the Inca empire kept at the head of his people in exchange for obedience."),
 ("CHICHA", "Maize beer prepared by Inca women and by the acllas for the rites."),
 ("TAMBOS", "Buildings for rest and provisioning along the Inca roads."),
 ("AZTLAN", "Place in the north from which, according to their accounts, the Mexica came, and the origin of the name Aztec."),
 ("PATOLLI", "The most widely played board game among the Mexica, with a board of 52 squares and always with wagers."),
 ("CHASQUI", "The Inca's relay runner, stationed in huts along the roads."),
 ("VOLADOR", "Dancer who launches himself, tied by the ankles, from the top of a pole and makes 13 turns in his descent.")]
h = open('index.html', encoding='utf-8').read()
a = h.index('const WORDS={'); b = h.index(']};', a) + 3
blk = h[a:b]
if ',t:6,' not in blk:
    es = ''.join(f',\n {{w:"{w}",t:6,d:{json.dumps(d, ensure_ascii=False)}}}' for w, d in ES)
    i = blk.index('\n],\nen:[')
    blk = blk[:i].rstrip().rstrip(',') + es + blk[i:]
    en = ''.join(f',\n {{w:"{w}",t:6,d:{json.dumps(d, ensure_ascii=False)}}}' for w, d in EN)
    j = blk.rindex('\n]};')
    blk = blk[:j].rstrip().rstrip(',') + en + blk[j:]
    h = h[:a] + blk + h[b:]
    open('index.html', 'w', encoding='utf-8').write(h)
open('tools/wordle_palabras.js', 'w', encoding='utf-8').write(blk + '\n')
assert all(5 <= len(w) <= 7 for w, _ in ES + EN)
print('ok', blk.count(',t:6,'))
