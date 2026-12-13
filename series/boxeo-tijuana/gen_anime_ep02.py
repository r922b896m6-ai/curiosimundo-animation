"""DE LA CALLE AL RING · Episodio 2 «La Frontera» (anime, 16:9, ~9-10 min). 6 bloques (c0…c5) que se renderizan y se unen.
Voces: python3 tools/dialogo.py series/boxeo-tijuana/anime-ep02/cN   ·   Vídeo: python3 series/boxeo-tijuana/gen_anime_ep02.py"""
import json, os, subprocess, sys
R = '/home/user/curiosimundo-animation/'; D = R + 'series/boxeo-tijuana/anime-ep02/'
MUSIC = R + 'tools/musica_historia.py'

def chapter(c, shots, moods, extra=None, tail=1.0):
    d = D + c + '/'; LT = json.load(open(d + 'lineas.json'))
    s = lambda i, o=0: round(LT[i]['start'] + o, 2)
    e = lambda i, o=0: round(LT[i]['end'] + o, 2)
    sh = shots(s, e)
    # duración: fin de la última línea + su pausa (la pausa está en el guion) + cola
    gl = [l for l in open(d + 'guion.txt', encoding='utf-8') if '|' in l and not l.startswith(('@', '#'))]
    dur = round(LT[-1]['end'] + float(gl[-1].split('|')[3]) + tail, 2)
    secs, calls = [], []
    for k, (t, fn, opts) in enumerate(sh):
        t1 = sh[k + 1][0] if k + 1 < len(sh) else dur
        assert t1 > t, (c, k, t, t1)
        secs.append(f'<section class="scene" id="sh{k}" data-start="{t}" data-duration="{round(t1 - t + .04, 2)}"></section>')
        calls.append(f"  SH.{fn}($('sh{k}'), {{ tl, LT, t0: {t}, t1: {round(t1, 2)} }}, {json.dumps(opts, ensure_ascii=False)});")
    LTj = json.dumps([[l['start'], l['end'], l['spk']] for l in LT], ensure_ascii=False)
    html = f'''<!doctype html>
<!-- De la calle al ring · Episodio 2 (anime) · bloque {c} -->
<html data-width="1920" data-height="1080" data-fps="30" data-duration="{dur}">
<head><link rel="stylesheet" href="lib/cm.css"><script src="lib/cm.js"></script><script src="lib/anime.js"></script><script src="lib/animeshots.js"></script>
<style>body{{background:#000}} .cap{{top:930px}} #bars:before,#bars:after{{content:"";position:absolute;left:0;right:0;height:46px;background:#000;z-index:7}} #bars:before{{top:0}} #bars:after{{bottom:0}}
#spk{{position:absolute;left:50%;transform:translateX(-50%);top:862px;padding:6px 26px;background:rgba(0,0,0,.85);border-radius:8px;z-index:9;text-align:center;font:800 30px Inter;letter-spacing:.14em;text-shadow:0 3px 12px #000;opacity:0}}</style></head>
<body>
<audio src="voz.mp3"></audio>
<audio src="musica.mp3" data-volume="0.45" data-duck="0.4" data-fade-out="1"></audio>
<audio src="sfx.mp3" data-volume="0.6"></audio>
{chr(10).join(secs)}
<div id="bars"></div><div id="spk"></div><div id="caps"></div>
<script>
const LT = {LTj};
gm.wait(fetch('voz.json').then(r => r.json()).then(words => {{
  const tl = gm.timeline(null, {{ global: true }}), $ = id => document.getElementById(id);
{chr(10).join(calls)}
  const NAMES = {{ DIEGO: ['DIEGO', '#ff5a5a'], CHUY: ['DON CHUY', '#e8e2d0'], RAYO: ['RAYO SALAZAR', '#7fd6ff'], ROSA: ['ROSA · SU MADRE', '#ff9ac6'], MORRO: ['EL MORRO', '#8ad04a'], 'TOÑO': ['TOÑO', '#ffb030'], NARRA: ['NARRADOR', '#bbbbbb'] }};
  gm.onFrame(document.body, (l, i) => {{ const ln = LT.find(x => i.time >= x[0] - .05 && i.time <= x[1] + .1), el = $('spk'); if (ln) {{ el.textContent = NAMES[ln[2]][0]; el.style.color = NAMES[ln[2]][1]; el.style.opacity = 1; }} else el.style.opacity = 0; }});
  return CM.captions(words, 0);
}}));
</script>
</body>
</html>
'''
    open(d + 'video.html', 'w').write(html)
    if not os.path.islink(d + 'lib'): os.symlink('../../../../youtube/segunda-guerra-mundial/lib', d + 'lib')
    A = {'dur': dur, 'sec': [[a, min(b, dur), m] for a, b, m in moods(s, e, dur)]}
    if extra: A.update(extra(s, e))
    new = json.dumps(A)
    if not os.path.exists(d + 'audio.json') or open(d + 'audio.json').read() != new or not os.path.exists(d + 'musica.mp3'):
        open(d + 'audio.json', 'w').write(new); subprocess.run(['python3', MUSIC, d], check=True, capture_output=True)
        for k in ('musica', 'sfx'): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', d + k + '.wav', '-b:a', '192k', d + k + '.mp3'], check=True); os.remove(d + k + '.wav')
    print(c, dur, len(sh), 'planos')

# ---------------- c0 · apertura ----------------
chapter('c0', lambda s, e: [
  (0, 'eye', {'glow': 'red', 'at': 1.2}),
  (s(1), 'est', {'bg': 'night', 'txt': 'TIJUANA', 'sub': 'BAJA CALIFORNIA · MÉXICO'}),
  (s(1, 5), 'fight', {'close': True, 'bg': 'red', 'speed': True, 'ev': [{'who': 'A', 'type': 'jab', 't': s(1, 5.6)}, {'who': 'B', 'type': 'cross', 't': s(1, 6.6), 'hit': True}, {'who': 'A', 'type': 'upper', 't': s(1, 8.0), 'hit': True, 'd': .4}]}),
  (s(1, 8.4), 'impact', {'sfx': '¡PAM!'}),
  (s(2), 'face', {'who': 'diego', 'expr': 'grit', 'bg': 'void', 'rim': 'red', 'speed': 'red'}),
  (e(2, -1.2), 'fist', {'sfx': '¡HAMBRE!'}),
  (s(3), 'title', {}),
  (s(3, 6.5), 'panels', {'list': [['diego', 'grit', 'red'], ['rayo', 'smirk', 'blue'], ['chuy', 'calm', None]]}),
  (s(3, 12), 'train', {'kind': 'run'}),
  (s(3, 15.5), 'fight', {'close': False, 'bg': 'ring', 'speed': True, 'ev': [{'who': 'B', 'type': 'jab', 't': s(3, 16)}, {'who': 'A', 'type': 'dodge', 't': s(3, 16), 'd': .5}, {'who': 'A', 'type': 'body', 't': s(3, 17), 'hit': True}]}),
  (s(3, 18.5), 'impact', {'sfx': 'LA FRONTERA'}),
  (s(3, 20.5), 'title', {}),
], lambda s, e, d: [[0, s(3), 'tension_up'], [s(3), d, 'title']], extra=lambda s, e: {'hits': [s(1, 6.7), s(1, 8.1), s(1, 8.4), s(3, 18.5)]})

# ---------------- c1 · el gimnasio ----------------
chapter('c1', lambda s, e: [
  (0, 'est', {'bg': 'gym', 'txt': 'GIMNASIO LA FRONTERA', 'sub': '6:00 AM'}),
  (s(1), 'face', {'who': 'morro', 'expr': 'smirk', 'bg': 'gym'}),
  (s(2), 'face', {'who': 'toño', 'expr': 'calm', 'bg': 'gym', 'flip': True}),
  (s(3), 'face', {'who': 'rayo', 'expr': 'smirk', 'bg': 'gym', 'rim': 'blue'}),
  (s(4), 'face', {'who': 'diego', 'expr': 'grit', 'bg': 'gym', 'rim': 'red'}),
  (s(5), 'two', {'a': 'diego', 'b': 'rayo', 'ea': 'calm', 'eb': 'smirk', 'rb': 'blue'}),
  (s(7), 'panels', {'list': [['morro', 'shock', None], ['toño', 'shock', None], ['rayo', 'grit', 'blue']]}),
  (s(8), 'face', {'who': 'diego', 'expr': 'calm', 'bg': 'gym', 'rim': 'red'}),
  (s(9), 'face', {'who': 'chuy', 'expr': 'calm', 'bg': 'void', 'zoom': [1.15, 1]}),
  (s(10), 'two', {'a': 'diego', 'b': 'chuy', 'ea': 'calm', 'eb': 'calm'}),
  (s(11, 4), 'face', {'who': 'chuy', 'expr': 'calm', 'bg': 'gym'}),
  (s(12), 'face', {'who': 'diego', 'expr': 'grit', 'bg': 'red', 'rim': 'red', 'speed': 'red'}),
  (s(12, 4.5), 'bag', {'hit': s(12, 5.6), 'breakAt': s(12, 6.4)}),
  (s(13), 'panels', {'list': [['morro', 'shock', None], ['toño', 'shock', None]]}),
  (s(15), 'face', {'who': 'chuy', 'expr': 'smirk', 'bg': 'gym'}),
  (s(16), 'two', {'a': 'diego', 'b': 'chuy', 'ea': 'grit', 'eb': 'calm', 'ra': 'red'}),
  (s(17), 'face', {'who': 'rayo', 'expr': 'smirk', 'bg': 'blue', 'rim': 'blue', 'speed': True}),
], lambda s, e, d: [[0, s(12), 'tension'], [s(12), s(15), 'tension_up'], [s(15), d, 'tension']], extra=lambda s, e: {'hits': [s(12, 5.65), s(12, 6.4)], 'cheers': [s(13)]})

# ---------------- c2 · entrenamiento ----------------
chapter('c2', lambda s, e: [
  (0, 'face', {'who': 'diego', 'expr': 'calm', 'bg': 'gym', 'rim': 'red', 'zoom': [1, 1.15]}),
  (s(1), 'face', {'who': 'chuy', 'expr': 'grit', 'bg': 'beach'}),
  (s(2), 'train', {'kind': 'run'}),
  (s(2, 6), 'est', {'bg': 'beach', 'txt': 'PLAYAS DE TIJUANA', 'sub': 'DONDE EL MURO ENTRA AL MAR'}),
  (s(3), 'face', {'who': 'chuy', 'expr': 'calm', 'bg': 'beach'}),
  (s(4), 'train', {'kind': 'balls'}),
  (s(5), 'face', {'who': 'toño', 'expr': 'smirk', 'bg': 'gym'}),
  (s(6), 'train', {'kind': 'tires'}),
  (s(6, 3.2), 'train', {'kind': 'rope'}),
  (s(6, 6), 'train', {'kind': 'shadow'}),
  (s(7), 'face', {'who': 'chuy', 'expr': 'grit', 'bg': 'void', 'speed': True}),
  (s(8), 'bag', {'hit': s(8, 1.6)}),
  (s(9), 'train', {'kind': 'shadow'}),
  (s(9, 1.6), 'train', {'kind': 'balls'}),
  (s(9, 3.2), 'train', {'kind': 'run'}),
  (s(10), 'face', {'who': 'chuy', 'expr': 'calm', 'bg': 'gym'}),
  (s(10, 5.5), 'impact', {'sfx': 'HÍGADO', 'inv': True}),
  (s(10, 7), 'face', {'who': 'chuy', 'expr': 'smirk', 'bg': 'gym'}),
  (s(11), 'face', {'who': 'toño', 'expr': 'calm', 'bg': 'gym', 'flip': True}),
  (s(12), 'face', {'who': 'diego', 'expr': 'calm', 'bg': 'gym', 'rim': 'red'}),
], lambda s, e, d: [[0, s(10), 'march'], [s(10), d, 'tension']], extra=lambda s, e: {'hits': [s(8, 1.65), s(10, 5.5)]})

# ---------------- c3 · casa ----------------
chapter('c3', lambda s, e: [
  (0, 'est', {'bg': 'home', 'txt': '11:00 PM', 'sub': 'CASA DE LOS RAMÍREZ'}),
  (s(1), 'face', {'who': 'rosa', 'expr': 'sad', 'bg': 'home'}),
  (s(2), 'two', {'a': 'diego', 'b': 'rosa', 'ea': 'calm', 'eb': 'sad', 'bg': 'home'}),
  (s(4), 'face', {'who': 'diego', 'expr': 'grit', 'bg': 'home', 'rim': 'red'}),
  (s(5), 'face', {'who': 'rosa', 'expr': 'calm', 'bg': 'home', 'zoom': [1.1, 1.2]}),
  (s(6), 'photo', {}),
  (s(7), 'roof', {}),
], lambda s, e, d: [[0, d, 'mourn']])

# ---------------- c4 · sparring ----------------
def c4(s, e):
    F = lambda *ev: [dict(zip(('who', 'type', 't', 'hit', 'd'), x)) for x in ev]
    return [
  (0, 'est', {'bg': 'ring', 'txt': 'DOS MESES DESPUÉS', 'sub': 'SPARRING · 3 ROUNDS'}),
  (s(1), 'face', {'who': 'rayo', 'expr': 'smirk', 'bg': 'ring', 'rim': 'blue'}),
  (s(2), 'face', {'who': 'chuy', 'expr': 'calm', 'bg': 'ring'}),
  (s(3), 'fight', {'ev': F(('B', 'jab', s(3, .5), True, .25), ('B', 'jab', s(3, 1.0), True, .25), ('B', 'cross', s(3, 1.5), True, .3), ('A', 'cross', s(3, 3), False, .3), ('B', 'jab', s(3, 4), True, .25), ('B', 'jab', s(3, 4.4), True, .25), ('B', 'cross', s(3, 4.8), True, .3)), 'speed': True}),
  (s(3, 6.5), 'impact', {'sfx': '¡ZAS!', 'col': '#2a5ad8'}),
  (s(4), 'panels', {'list': [['morro', 'shock', None], ['rayo', 'smirk', 'blue']]}),
  (s(5), 'face', {'who': 'rayo', 'expr': 'smirk', 'bg': 'blue', 'rim': 'blue', 'speed': True}),
  (s(6), 'fight', {'ev': F(('A', 'cross', s(6, .5), False, .3), ('B', 'dodge', s(6, .45), False, .4), ('A', 'hook', s(6, 2), False, .3), ('B', 'dodge', s(6, 1.95), False, .4), ('B', 'jab', s(6, 3), True, .25), ('A', 'cross', s(6, 4.2), False, .3), ('B', 'dodge', s(6, 4.1), False, .4), ('B', 'cross', s(6, 5.4), True, .3))}),
  (s(7), 'face', {'who': 'chuy', 'expr': 'grit', 'bg': 'ring'}),
  (s(8), 'face', {'who': 'diego', 'expr': 'pain', 'bg': 'ring', 'rim': 'red'}),
  (s(9), 'face', {'who': 'chuy', 'expr': 'calm', 'bg': 'void', 'speed': True}),
  (s(10), 'fight', {'ev': F(('A', 'weave', s(10, 1), False, 9), ('B', 'jab', s(10, 2), False, .25), ('B', 'cross', s(10, 3.2), False, .3), ('B', 'jab', s(10, 4.6), False, .25), ('B', 'hook', s(10, 6), False, .3), ('B', 'cross', s(10, 7.5), False, .3)), 'speed': False}),
  (s(10, 9), 'eye', {'glow': 'red'}),
  (s(11), 'face', {'who': 'rayo', 'expr': 'rage', 'bg': 'blue', 'rim': 'blue', 'speed': True}),
  (s(12), 'fight', {'close': True, 'ev': F(('B', 'cross', s(12, 2), False, .35), ('A', 'dodge', s(12, 1.9), False, .6), ('A', 'weave', s(12, 0), False, 4))}),
  (s(13), 'face', {'who': 'toño', 'expr': 'grit', 'bg': 'ring', 'speed': True}),
  (s(14), 'fight', {'close': True, 'speed': True, 'ev': F(('A', 'dodge', s(14, .2), False, .7), ('A', 'body', s(14, 2.6), True, .4))}),
  (s(14, 3.1), 'impact', {'sfx': '¡HÍGADO!'}),
  (s(15), 'panels', {'list': [['morro', 'shock', None], ['rayo', 'pain', 'blue']]}),
  (s(16), 'face', {'who': 'diego', 'expr': 'rage', 'bg': 'red', 'rim': 'red', 'speed': 'red', 'ht': True}),
  (s(16, 5), 'eye', {'glow': 'red'}),
  (s(17, -.2), 'fist', {'sfx': '¡UPPERCUT!'}),
  (s(17, .9), 'impact', {'sfx': '¡BOOM!'}),
  (e(17, 1.4), 'fight', {'ev': F(('A', 'upper', e(17, 1.4), False, .6), ('B', 'down', e(17, 1.6), False, .5))}),
  (s(18), 'panels', {'list': [['toño', 'shock', None], ['morro', 'shock', None], ['chuy', 'grit', None]]}),
  (s(19), 'face', {'who': 'chuy', 'expr': 'grit', 'bg': 'ring'}),
  (s(20), 'face', {'who': 'rayo', 'expr': 'pain', 'bg': 'ring', 'rim': 'blue'}),
  (s(21), 'face', {'who': 'diego', 'expr': 'calm', 'bg': 'ring', 'rim': 'red'}),
  (s(22), 'two', {'a': 'diego', 'b': 'rayo', 'ea': 'calm', 'eb': 'smirk', 'bg': 'ring', 'ra': 'red', 'rb': 'blue'}),
]
chapter('c4', c4, lambda s, e, d: [[0, s(3), 'tension'], [s(3), s(17, 1), 'battle'], [s(17, 1), d, 'tension_up']],
  extra=lambda s, e: {'hits': [s(3, .6), s(3, 1.1), s(3, 1.6), s(3, 4.1), s(3, 4.5), s(3, 4.9), s(6, 3.1), s(6, 5.5), s(14, 2.75), s(14, 3.1), s(17, -.1), s(17, .9)],
                      'ringbell': [s(3, -.6), s(10, -.6), s(19, -.4)], 'crowd': [[s(3), s(19, 2)]], 'cheers': [s(4), s(15), s(18)]})

# ---------------- c5 · final ----------------
chapter('c5', lambda s, e: [
  (0, 'face', {'who': 'chuy', 'expr': 'smirk', 'bg': 'gym'}),
  (s(1), 'two', {'a': 'diego', 'b': 'chuy', 'ea': 'shock', 'eb': 'smirk'}),
  (s(3), 'roof', {}),
  (s(3, 6), 'face', {'who': 'diego', 'expr': 'calm', 'bg': 'night', 'rim': 'red'}),
  (s(4), 'panels', {'list': [['diego', 'grit', 'red'], ['rayo', 'grit', 'blue'], ['chuy', 'calm', None]]}),
  (s(4, 5), 'impact', {'sfx': 'TORNEO'}),
  (s(5), 'title', {'l1': 'DE LA CALLE AL RING', 'l2': 'PRÓXIMO EPISODIO · EL TORNEO'}),
  (s(6), 'credits', {'lines': ['DE LA CALLE AL RING', 'Episodio 2 · La Frontera', 'Diego Ramírez', 'Don Chuy · Rayo Salazar · Rosa · Toño · El Morro', 'Historia original de ficción', 'Todos los personajes son inventados', 'GRACIAS POR VER', '¿Quién gana el torneo? Escríbelo en comentarios']}),
], lambda s, e, d: [[0, s(4), 'tension'], [s(4), s(6), 'title'], [s(6), d, 'end']])
