#!/usr/bin/env python3
"""Tema 6: da de alta el episodio 6 del pódcast cuando exista su audio (30-11-2026).
Episodio: «Episodio 6 - Pelotas de hule, cautivos atados a la piedra y corredores del Inca» (EN «Episode 6 - Rubber Balls, Captives Tied
to the Stone and the Inca's Runners»). Hay que dejar antes el audio en audio/t6_ep1.m4a (castellano) y, si existe, audio/t6_ep1_en.m4a
(inglés), como los del Tema 5. Lee la entrada preparada en tools/t6_podcast_pendiente.json, mide la duración con afinfo (Mac) o ffprobe,
la guarda en tools/podcast.json (clave "6") y en data/tema06.json, y después hay que subir la versión de sw.js.
Uso: python3 tools/t6_podcast_integrar.py"""
import json, os, re, shutil, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
def dur(p):
    if shutil.which('afinfo'):
        o = subprocess.run(['afinfo', p], capture_output=True, text=True).stdout
        m = re.search(r'estimated duration:\s*([\d.]+)', o)
        if m: return round(float(m.group(1)))
    if shutil.which('ffprobe'):
        o = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout
        return round(float(o.strip()))
    raise SystemExit('No encuentro afinfo ni ffprobe para medir ' + p)
if not os.path.exists('audio/t6_ep1.m4a'): raise SystemExit('Falta audio/t6_ep1.m4a: el episodio 6 todavía no está.')
e = json.load(open('tools/t6_podcast_pendiente.json'))
e['dur'] = dur('audio/t6_ep1.m4a'); e['durs'] = {'es': e['dur']}
if os.path.exists('audio/t6_ep1_en.m4a'): e['durs']['en'] = dur('audio/t6_ep1_en.m4a')
else:    # como el Tema 5 antes de su versión inglesa (19-11): la entrada EN apunta al audio castellano y lo avisa en la descripción
    e['src']['en'] = e['src']['es']; e['durs']['en'] = e['dur']
    e['desc']['es'] += ' El episodio está en castellano.'; e['desc']['en'] += ' The episode is in Spanish.'
P = json.load(open('tools/podcast.json')); P['6'] = [e]; json.dump(P, open('tools/podcast.json', 'w'), ensure_ascii=False, indent=1)
d = json.load(open('data/tema06.json')); d['podcast'] = [e]; json.dump(d, open('data/tema06.json', 'w'), ensure_ascii=False, indent=1)
print('ok', e['durs'])
