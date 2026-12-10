#!/usr/bin/env python3
"""Tema 7: palabras del día (wordle) en el bloque WORDS de index.html y copia en tools/wordle_palabras.js (10-12-2026).
Todas las palabras y definiciones salen del texto de pantalla del Tema 7 (castellano) y del Topic 7 (inglés). Solo de 5, 6 o 7 letras,
que son las que usa la app (WD_LENS). Ejecutar solo cuando nadie más esté tocando index.html."""
import os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
ES = [("JUSTA", "Combate entre dos caballeros que cargaban al galope uno contra otro para golpearse con la lanza."),
 ("TORNEO", "Simulación de batalla entre dos bandos de caballeros en la liza, principal festejo de la Edad Media."),
 ("SORTIJA", "Prueba de destreza que consistía en introducir una lanza por un aro yendo al galope."),
 ("BOHORDO", "Prueba en la que se golpeaba al galope un armazón de tablas con una lanza corta, esquivando un saco."),
 ("RIEPTO", "Acusación pública de traición que un hidalgo hacía contra otro ante el rey y que podía rebatirse en combate."),
 ("DUELO", "Combate ante testigos y jueces, a menudo a muerte, que cayó en desuso cuando los reyes reservaron la justicia a sus tribunales."),
 ("FEUDO", "Tierra que los reyes y los grandes señores repartían a cambio de servicio militar y fidelidad."),
 ("YELMO", "En la justa, romper la lanza en el del rival sumaba dos lanzas, y perderlo dos veces dejaba sin premio."),
 ("ESPUELA", "Junto con un collar, la de oro simbolizaba el rango del nuevo caballero tras la investidura."),
 ("RINGEN", "Lucha alemana sin armas, de la Baja Edad Media, con puñetazos, llaves, estrangulamientos y cabezazos."),
 ("SOULE", "Juego de pelota campesino de Normandía y Gran Bretaña, entre pueblos vecinos y casi sin normas."),
 ("PAUME", "«Palma»: el jeu de paume se jugaba al principio con la palma de la mano."),
 ("AJEDREZ", "Juego llegado del mundo árabe al que Alfonso X dedicó 60 de las 97 páginas de su Libro de los juegos."),
 ("PESTE", "La Negra, de 1348, acabó con buena parte de la población y desató conflictos sociales y económicos."),
 ("ESCOCIA", "En sus Highlands se practicaba el backhold para demostrar la superioridad física de unos clanes sobre otros.")]
EN = [("JOUST", "Combat between two knights who charged at each other at the gallop to strike each other with the lance."),
 ("LANCE", "In the courtly joust, each blow added or subtracted these according to a fixed table."),
 ("RIEPTO", "Public accusation of treason that one hidalgo made against another before the king, which could be rebutted in combat."),
 ("DUELS", "Judicial combats before witnesses that fell into disuse as kings reserved justice for their own courts."),
 ("FIEFS", "Lands that kings and great lords granted in exchange for military service and loyalty."),
 ("SQUIRE", "Second stage of chivalric education (ages 14-21), when the young man served a knight and looked after his weapons."),
 ("KNIGHT", "He could be dubbed at 21 if he had a horse of his own and the approval of his lord."),
 ("VASSAL", "A knight had always to answer the call of the lord to whom he had sworn this bond."),
 ("RINGEN", "German wrestling without weapons from the Late Middle Ages, with punches, locks, chokes and headbutts."),
 ("SOULE", "Rough peasant ball game of Normandy and Britain, played between neighbouring villages with hardly any rules."),
 ("PAUME", "‘Palm’: jeu de paume was first played with the palm of the hand."),
 ("CHESS", "Game brought from the Arab world to which Alfonso X devoted 60 of the 97 pages of his Book of Games."),
 ("PLAGUE", "The Black Death of 1348 killed a large part of the population and unleashed social and economic conflicts.")]
h = open('index.html', encoding='utf-8').read()
a = h.index('const WORDS={'); b = h.index(']};', a) + 3
blk = h[a:b]
if ',t:7,' not in blk:
    es = ''.join(f',\n {{w:"{w}",t:7,d:{json.dumps(d, ensure_ascii=False)}}}' for w, d in ES)
    i = blk.index('\n],\nen:[')
    blk = blk[:i].rstrip().rstrip(',') + es + blk[i:]
    en = ''.join(f',\n {{w:"{w}",t:7,d:{json.dumps(d, ensure_ascii=False)}}}' for w, d in EN)
    j = blk.rindex('\n]};')
    blk = blk[:j].rstrip().rstrip(',') + en + blk[j:]
    h = h[:a] + blk + h[b:]
    open('index.html', 'w', encoding='utf-8').write(h)
open('tools/wordle_palabras.js', 'w', encoding='utf-8').write(blk + '\n')
assert all(5 <= len(w) <= 7 for w, _ in ES + EN)
print('ok', blk.count(',t:7,'))
