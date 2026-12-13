"""Edit de frases (estilo AMV): clips con su audio original + palabras gigantes en cursiva que entran de golpe.
Uso: python3 tools/frases.py spec.json   →  escribe <dir>/video.html (luego: npx givemotion render video.html -o out/frases.mp4)

spec.json:
{ "dir": "carpeta de salida (los clips deben estar dentro)", "w": 1920, "h": 1080,
  "music": "opcional.mp3", "music_vol": 0.35,
  "clips": [ { "src": "clips/a.mp4", "in": 0, "out": 8.5,
               "words": [["Jamás", 0.4, 0.8], ...]        # tiempos relativos al inicio del clip (in)
               ó "lines": [["Jamás seré el campeón", 0.4, 2.6], ...]  # se reparte por sílabas aprox.
               "zoom": 1.19 para tapar barras negras (letterbox) del clip,
               ó nada: se transcribe solo con faster-whisper ("lang": "es" en el spec; sirve para doblajes latinos)
             } ] }
"""
import json, os, re, sys

def split_line(text, a, b):
    ws = text.split(); wt = [max(2, len(re.sub(r'\W', '', w))) for w in ws]; tot = sum(wt); t = a; out = []
    for w, k in zip(ws, wt):
        d = (b - a) * k / tot; out.append([w, round(t, 3), round(t + d, 3)]); t += d
    return out

_M = None
def transcribe(path, a, b, lang):
    """Sin words/lines: saca las palabras del audio del clip con faster-whisper (tiempos relativos a 'in')."""
    global _M
    from faster_whisper import WhisperModel
    import subprocess
    if _M is None: _M = WhisperModel('small', compute_type='int8')
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-to', str(b), '-i', path, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], check=True, capture_output=True).stdout
    segs, _ = _M.transcribe(np.frombuffer(raw, np.float32), language=lang, word_timestamps=True, vad_filter=True)
    return [[w.word.strip(), round(float(w.start), 3), round(float(w.end), 3)] for s in segs for w in s.words if w.word.strip()]

def groups(words):
    """1-2 palabras por golpe: las cortas (≤3 letras) se pegan a la siguiente; corta en signos de puntuación."""
    G, cur = [], []
    for w, a, b in words:
        cur.append([w, a, b])
        bare = re.sub(r'\W', '', w)
        if re.search(r'[.,;:!?…]$', w) or len(bare) > 3 or len(cur) == 2: G.append(cur); cur = []
    if cur: G.append(cur)
    return [{'t': g[0][1], 'e': g[-1][2], 'txt': ' '.join(x[0] for x in g)} for g in G]

def build(spec_path):
    S = json.load(open(spec_path)); d = S['dir'].rstrip('/') + '/'; W, H = S.get('w', 1920), S.get('h', 1080)
    t, secs, G = 0.0, [], []
    for k, c in enumerate(S['clips']):
        dur = round(c['out'] - c['in'], 3)
        words = c.get('words') or [w for ln in c.get('lines', []) for w in split_line(*ln)] or transcribe(d + c['src'], c['in'], c['out'], S.get('lang', 'es'))
        for g in groups(words):
            g['t'] = round(t + g['t'], 3); g['e'] = round(t + g['e'], 3); g['clip'] = k; G.append(g)
        secs.append(f'<section class="scene" id="c{k}" data-start="{round(t, 3)}" data-duration="{dur}">'
                    f'<video src="{c["src"]}" data-from="{c["in"]}" data-zoom="{c.get("zoom", 1)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></video></section>')
        c['_t'] = t; t += dur
    total = round(t, 3)
    # cada grupo dura hasta que empieza el siguiente del mismo clip (máx 1.6 s después de su última palabra)
    for i, g in enumerate(G):
        nxt = G[i + 1]['t'] if i + 1 < len(G) and G[i + 1]['clip'] == g['clip'] else g['e'] + .5
        g['h'] = round(min(nxt, g['e'] + 1.6), 3)
    music = ''
    if S.get('music'): music = f'<audio src="{S["music"]}" data-volume="{S.get("music_vol", .35)}" data-duck="0.45" data-fade-in="1" data-fade-out="2" loop></audio>'
    cuts = [round(c['_t'], 3) for c in S['clips'][1:]]
    html = f'''<!doctype html>
<html data-width="{W}" data-height="{H}" data-fps="30" data-duration="{total}">
<head><style>
body{{margin:0;background:#000;overflow:hidden}}
#grade{{position:absolute;inset:0;z-index:2;pointer-events:none;background:radial-gradient(ellipse at center,rgba(0,0,0,0) 45%,rgba(0,0,0,.55) 100%)}}
#flash{{position:absolute;inset:0;z-index:4;background:#fff;opacity:0}}
.wd{{position:absolute;left:0;right:0;z-index:3;text-align:center;color:#fff;text-transform:uppercase;line-height:.92;opacity:0;
  text-shadow:0 0 2px #000,0 6px 0 rgba(0,0,0,.55),0 10px 40px rgba(0,0,0,.8);white-space:nowrap}}
.wd.a{{font:italic 900 {int(H * .2)}px 'Playfair Display',serif;letter-spacing:-.01em}}
.wd.b{{font:italic 900 {int(H * .19)}px Inter,sans-serif;letter-spacing:-.04em}}
</style></head>
<body>
{music}
{chr(10).join(secs)}
<div id="grade"></div><div id="flash"></div>
<script>
const GR = {json.dumps(G, ensure_ascii=False)}, CUTS = {json.dumps(cuts)}, H = {H};
const els = GR.map((g, i) => {{ const e = document.createElement('div'); e.className = 'wd ' + (i % 3 === 2 ? 'b' : (g.txt.length > 9 ? 'b' : 'a'));
  e.textContent = g.txt; const top = [.14, .5, .62, .3][i % 4]; e.style.top = (top * H) + 'px'; document.body.append(e); return e; }});
gm.onFrame(document.body, (l, i) => {{ const t = i.time;
  GR.forEach((g, k) => {{ const e = els[k], a = t - g.t, on = t >= g.t && t < g.h;
    if (!on) {{ e.style.opacity = 0; return; }}
    const kin = Math.min(1, a / .12), out = Math.max(0, Math.min(1, (t - (g.h - .12)) / .12));
    const sc = 1.35 - .35 * kin + Math.min(.06, a * .03), sk = (k % 2 ? -1 : 1) * 2;
    e.style.opacity = kin * (1 - out); e.style.filter = `blur(${{(1 - kin) * 10}}px)`;
    const fit = Math.min(1, ({W} * .92) / Math.max(1, e.scrollWidth));
    e.style.transform = `scale(${{sc * fit}}) skewX(${{sk}}deg) translateX(${{Math.sin(k * 3.1) * 14}}px)`; }});
  const c = CUTS.find(x => t >= x && t < x + .12); document.getElementById('flash').style.opacity = c != null ? (1 - (t - c) / .12) * .85 : 0;
  const lastCut = [0, ...CUTS].filter(x => x <= t).pop(), p = t - lastCut;
  document.querySelectorAll('section video').forEach(v => v.style.transform = `scale(${{(+v.dataset.zoom) * (1.06 + Math.exp(-p * 6) * .08 + p * .004)}})`);
}});
</script>
</body>
</html>
'''
    open(d + 'video.html', 'w').write(html); print(d + 'video.html', total, 's', len(G), 'golpes de texto')

if __name__ == '__main__': build(sys.argv[1])
