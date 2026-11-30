#!/usr/bin/env python3
"""Tema 6 (Aztecas e Incas) en Historiapp, 30-11-2026: imágenes de las fichas en img/t6.
Saca de los dos PPT las imágenes elegidas en tools/t6_imgsel.json (sNN_K, imagen K de la diapositiva NN contada como en
tools/extraer_ppt.py; sNN_0, la imagen del marcador de posición) y las guarda en JPG de 1600 px de ancho como máximo.
Los seis gráficos con texto (diapositivas 5, 6, 16, 20, 34 y 42) se guardan además en inglés, sacados del Topic 6, como sNN_K_en.jpg.
Registra el tema en tools/imgmap.json. Uso: python3 tools/t6_imagenes.py [PPT castellano] [PPT inglés]"""
import io, json, os, sys
from pptx import Presentation
from pptx.util import Emu
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
H = os.path.expanduser('~/mnt/ASIGNATURAS/')
if not os.path.isdir(H): H = '/Users/leiva/Mi unidad /UCAM/ASIGNATURAS/'
ES = sys.argv[1] if len(sys.argv) > 1 else H + 'HISTORIA DEL DEPORTE/TEMAS NUEVOS/TEMA 6. Aztecas e Incas.pptx'
EN = sys.argv[2] if len(sys.argv) > 2 else H + 'HISTORY OF SPORTS/NEW TOPICS/Topic 6. Aztecs and Incas.pptx'
GRAF_EN = ['s05_1', 's06_1', 's16_1', 's20_2', 's34_1', 's42_1']
SEL = json.load(open('tools/t6_imgsel.json'))

def blobs(path):
    out = {}
    for i, s in enumerate(Presentation(path).slides, 1):
        res = []
        def walk(shs):
            for sh in shs:
                if sh.shape_type == 6: walk(sh.shapes)
                else: res.append(sh)
        walk(s.shapes)
        res.sort(key=lambda sh: ((sh.top or 0) // Emu(400000), (sh.left or 0)))
        k = p = 0
        for sh in res:
            if sh.shape_type == 13:
                k += 1
                try: out[f's{i:02d}_{k}'] = sh.image.blob
                except Exception: pass
            elif sh.shape_type == 14 and p == 0:
                try: out[f's{i:02d}_0'] = sh.image.blob; p = 1
                except Exception: pass
    return out

def save(blob, dst):
    im = Image.open(io.BytesIO(blob))
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[3]); im = bg
    else: im = im.convert('RGB')
    if im.size[0] > 1600: im = im.resize((1600, round(im.size[1] * 1600 / im.size[0])), Image.LANCZOS)
    im.save(dst, quality=85, optimize=True)
    return im.size

os.makedirs('img/t6', exist_ok=True)
B, BE = blobs(ES), blobs(EN)
falta = []
for k, v in SEL.items():
    if k not in B: falta.append(k); continue
    print(k, '->', f"img/t6/{v['img']}.jpg", save(B[k], f"img/t6/{v['img']}.jpg"))
for k in GRAF_EN:
    print(k, '-> en', save(BE[k], f"img/t6/{SEL[k]['img']}_en.jpg"))
im = json.load(open('tools/imgmap.json')); im['t6'] = {k: v['img'] for k, v in SEL.items()}
json.dump(im, open('tools/imgmap.json', 'w'), ensure_ascii=False, indent=1)
print('no encontradas:', falta)
