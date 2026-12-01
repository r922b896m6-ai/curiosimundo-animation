"""PIXELDATO · 03 · GTA VI: dónde conseguir el Truffade Thrax (Boone Speedway). Escena de mapa a pantalla completa:
captura del mapa oficial de Leonida, ZOOM hasta el circuito y flecha a la ubicación. uso: python3 pixeldato/videos/gen_03_gta_vi_thrax.py"""
import sys, os, re
R = '/home/user/curiosimundo-animation/'; sys.path.insert(0, R + 'tools')
from corto import corto
D = R + 'pixeldato/videos/03-gta-vi-thrax/'
THEME = {'#FFD23F': '#B6FF3B', '#1565C0, #0B2A5B': '#2a1a52, #120B24', '#1d2a5a, #050a1a': '#2a1a52, #0a0614', 'color-mix(in oklab, #0B2A5B': 'color-mix(in oklab, #120B24'}
SC = [('s0', 0), ('p1', ('uno', 2)), ('map', 'dos'), ('p3', ('tres', 2)), ('p4', 'cuatro'), ('p5', ('cinco', 2))]
CLIP = {'s0': 's3', 'p1': 's2', 'p3': 's0', 'p5': 's4'}
corto(D, 'PIXELDATO · 03 · GTA VI: dónde conseguir el Truffade Thrax', ['px.js', 'pxlogo.js'], SC,
 [(0, '<em>5</em> PASOS'), ('truffade', 'TRUFFADE<br><em>THRAX</em>'), ('remolque', 'ENCIMA DE UN<br><em>REMOLQUE</em>'),
  (('uno', 2), '<em>PASO 1</em><br>CLONADOR DE LLAVES'), ('dos', '<em>PASO 2</em><br>HAMLET · VICE-DALE'), ('aquí', '<em>BOONE</em><br>SPEEDWAY'),
  (('tres', 2), '<em>PASO 3</em><br>GUARDA LA PARTIDA'), ('cuatro', '<em>PASO 4</em><br>REVISA EL PARKING'), ('carga', 'CARGA Y<br><em>REPITE</em>'),
  (('cinco', 2), '<em>PASO 5</em><br>CLONA LA LLAVE'), ('regístralo', 'REGÍSTRALO O<br><em>VÉNDELO</em>')],
 r'''
  const has = id => !!$(id).querySelector('video');
  const pscene = id => { if (has(id)) { const z = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, $(id)); $(id).style.background = '#120B24';
      const b = band(z); mk('rect', { width: 1920, height: 1080, fill: '#120B24', opacity: .25 }, b); return b; } return scene(id, PX.BG); };
  const car = (s, x, y, sc = 1, col = '#3BE8FF') => PX.sprite(s, x, y, 12 * sc, ['......XXXXXXXX......', '...XXXwwwwwwwwXXX...', '.XXXXXXXXXXXXXXXXXX.', 'XXXXXXXXXXXXXXXXXXXX', 'XXkkkXXXXXXXXXXkkkXX', '..kkk..........kkk..'], col);
  const trailer = (s, x, y, sc = 1) => PX.sprite(s, x, y, 12 * sc, ['XXXXXXXXXXXXXXXXXXXXXXXX', '.kk..................kk.'], '#8a84a0');
  const pickup = (s, x, y, sc = 1) => PX.sprite(s, x, y, 12 * sc, ['....XXXXX.......', '...XXwwwXX......', 'XXXXXXXXXXXXXXXX', 'XXXXXXXXXXXXXXXX', '.kk.........kk..'], '#ff4fa3');
  /* s0: gancho (gameplay) + Thrax en remolque */
  const b0 = pscene('s0'); const rig = mk('g', {}, b0); pickup(rig, 380, 700, 1.4); trailer(rig, 640, 772, 1.4); car(rig, 680, 690, 1.3);
  tl.from(rig, { opacity: 0, x: -300, duration: .6, ease: 'power3.out' }, W('remolque') - .6);
  /* p1: clonador (gameplay) */
  const b1 = pscene('p1'); const phn = mk('g', {}, b1); mk('rect', { x: 760, y: 140, width: 400, height: 760, rx: 50, fill: '#120B24', stroke: '#3BE8FF', 'stroke-width': 10 }, phn);
  PX.sprite(phn, 840, 330, 20, ['...XXX..........', '..X...X.........', '..X...XXXXXXXXXX', '..X...X....X.X.X', '...XXX..........'], '#B6FF3B'); PX.label(phn, 'CLONADOR', 960, 620, 80); PX.label(phn, 'CAPÍTULO 3', 960, 720, 64, '#B6FF3B');
  tl.from(phn, { opacity: 0, scale: .7, duration: .4, ease: 'back.out(1.8)', transformOrigin: '960px 520px' }, S.p1 + .2);
  /* MAPA: captura del mapa oficial a pantalla completa, zoom y flecha */
  const m = $('map'); m.style.background = '#29a9c9'; const zs = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, m);
  const MG = mk('g', {}, zs); const sc0 = 1080 / 2805, oy = 230; mk('image', { href: 'clips/mapa-leonida.jpg', x: 0, y: oy, width: 1080, height: 3840 * sc0, preserveAspectRatio: 'none' }, MG);
  const P = [1500 * sc0, oy + 2690 * sc0], C = [540, 980], Z = 7.5, tZ = S.map + .9, tA = W('aquí') - .3;
  const ring = mk('circle', { cx: C[0], cy: C[1], r: 60, fill: 'none', stroke: '#ff4fa3', 'stroke-width': 10, opacity: 0 }, zs), ring2 = mk('circle', { cx: C[0], cy: C[1], r: 80, fill: 'none', stroke: '#B6FF3B', 'stroke-width': 12, opacity: 0 }, zs);
  const arrow = mk('g', { opacity: 0 }, zs); PX.sprite(arrow, C[0] - 80, C[1] - 290, 20, ['..XXXX..', '..XXXX..', '..XXXX..', '..XXXX..', 'XXXXXXXX', '.XXXXXX.', '..XXXX..', '...XX...'], '#B6FF3B');
  const lab = mk('g', { opacity: 0 }, zs); mk('rect', { x: 150, y: 1400, width: 780, height: 150, rx: 24, fill: 'rgb(18 11 36 / .9)', stroke: '#B6FF3B', 'stroke-width': 6 }, lab); PX.label(lab, 'ESTACIONAMIENTO SUR', 540, 1472, 70); PX.label(lab, 'BOONE SPEEDWAY · HAMLET', 540, 1530, 44, '#3BE8FF');
  gm.onFrame(m, (l, i) => { const t = i.time, k = gm.clamp((t - tZ) / 1.8), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2, s = 1 + (Z - 1) * e;
    const tx = P[0] + (C[0] - P[0]) * e, ty = P[1] + (C[1] - P[1]) * e; MG.setAttribute('transform', `translate(${tx - P[0] * s} ${ty - P[1] * s}) scale(${s})`);
    const on = gm.clamp((t - tA) / .3); arrow.setAttribute('opacity', on); arrow.setAttribute('transform', `translate(0 ${-Math.abs(Math.sin(t * 5)) * 40})`);
    ring.setAttribute('opacity', on * (1 - ((t * 1.2) % 1))); ring2.setAttribute('opacity', on); ring.setAttribute('r', 50 + ((t * 1.2) % 1) * 120); lab.setAttribute('opacity', gm.clamp((t - tA - .5) / .3)); });
  const mt = mk('text', { x: 540, y: 1860, 'text-anchor': 'middle', 'font-family': 'Inter', 'font-weight': 700, 'font-size': 26, fill: 'rgb(255 255 255 / .85)' }, zs); mt.textContent = 'Captura: mapa oficial de Leonida · Rockstar Games';
  /* p3: guardar partida (gameplay) */
  const b3 = pscene('p3'); const sv0 = mk('g', {}, b3); mk('rect', { x: 560, y: 380, width: 800, height: 280, rx: 30, fill: 'rgb(18 11 36 / .85)', stroke: '#B6FF3B', 'stroke-width': 6 }, sv0);
  const spin = mk('circle', { cx: 680, cy: 520, r: 50, fill: 'none', stroke: '#B6FF3B', 'stroke-width': 14, 'stroke-dasharray': '80 240' }, sv0); PX.label(sv0, 'GUARDANDO…', 1040, 545, 90);
  gm.onFrame($('p3'), (l, i) => spin.setAttribute('transform', `rotate(${i.time * 360} 680 520)`)); tl.from(sv0, { opacity: 0, scale: .8, duration: .3, transformOrigin: '960px 520px' }, W('guarda') - .2);
  /* p4: el parking, aparece al azar */
  const b4 = scene('p4', PX.BG); mk('rect', { x: 200, y: 260, width: 1520, height: 640, fill: '#2a2440' }, b4); for (let k = 0; k < 9; k++) mk('rect', { x: 260 + k * 165, y: 300, width: 10, height: 160, fill: '#fff', opacity: .5 }, b4);
  PX.label(b4, 'ESTACIONAMIENTO SUR', 960, 230, 60, '#3BE8FF'); pickup(b4, 420, 640, 1.4); trailer(b4, 680, 712, 1.4); const tc = car(b4, 720, 630, 1.3); const cnt = PX.label(b4, 'INTENTO 1', 1500, 1010, 70, '#fff');
  const tR = W('carga') - .2; gm.onFrame($('p4'), (l, i) => { const n = i.time < tR ? 1 : 1 + Math.min(3, Math.floor((i.time - tR) / .9) + 1); cnt.textContent = n < 4 ? 'INTENTO ' + n : '¡APARECIÓ!'; tc.setAttribute('opacity', n >= 4 ? 1 : 0); cnt.setAttribute('fill', n >= 4 ? '#B6FF3B' : '#fff'); });
  /* p5: llave, registro, rastreador (gameplay) */
  const b5 = pscene('p5'); mk('rect', { x: 460, y: 300, width: 1000, height: 70, rx: 35, fill: 'rgb(18 11 36 / .8)', stroke: '#B6FF3B', 'stroke-width': 6 }, b5); const kb = mk('rect', { x: 470, y: 310, width: 0, height: 50, rx: 25, fill: '#B6FF3B' }, b5);
  gm.onFrame($('p5'), (l, i) => kb.setAttribute('width', 980 * gm.clamp((i.time - S.p5 - .2) / 1.8)));
  const rg = PX.label(b5, 'REGISTRAR $', 640, 600, 90, '#fff'), tr = PX.label(b5, 'RASTREADOR', 1300, 600, 90, '#fff'); const x = mk('path', { d: 'M1110 530 L1490 620', stroke: '#ff4fa3', 'stroke-width': 16, 'stroke-linecap': 'round' }, b5);
  tl.from(rg, { opacity: 0, y: 30, duration: .3 }, W('regístralo') - .2).from(tr, { opacity: 0, y: 30, duration: .3 }, W('rastreador') - .3).from(x, { draw: 0, duration: .3 }, W('rastreador') + .2);
''', 'cuántos', '¿CUÁNTOS <span style="color:#B6FF3B">INTENTOS</span><br>TE COSTÓ?',
 [[0, 'cuatro', 'tension_up'], ['cuatro', 'cuántos', 'tension'], ['cuántos', 99, 'end']], hits=['aquí', 'apareciera'], theme=THEME, card=False)
h = open(D + 'video.html').read(); used = []
for sid, c in CLIP.items():
    if os.path.exists(R + 'pixeldato/clips/gta-vi/' + c + '.mp4'):
        used.append(sid); h = re.sub(rf'(<section class="scene" id="{sid}"[^>]*>)', rf'\1<video src="clips/{c}.mp4" muted style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></video><div style="position:absolute;inset:0;background:linear-gradient(rgb(18 11 36 / .88), rgb(18 11 36 / .2) 32%, rgb(18 11 36 / .2) 58%, rgb(18 11 36 / .9) 74%)"></div>', h)
h = h.replace('<div id="frame"></div>', '<div id="frame"></div><div style="position:absolute;right:40px;top:1190px;z-index:7;font:400 44px Bebas Neue;letter-spacing:.08em;color:#fff;opacity:.85">PIXEL<span style="color:#B6FF3B">DATO</span></div><div style="position:absolute;left:40px;top:1190px;z-index:7;font:700 26px Inter;color:#c9c2e8;opacity:.8">Según guías de jugadores · puede variar</div>')
h = h.replace('  /* subtítulos verticales', "  { const z = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, pr); MARK(z, 540, 860, 420); tl.from(z, { opacity: 0, scale: .6, duration: .5, ease: 'back.out(1.8)', transformOrigin: '540px 860px' }, S.promo + .2); }\n  /* subtítulos verticales", 1)
# en la escena del mapa no se dibujan el marco de la banda ni los textos fijos: van por encima (z-index) y estorban
h = h.replace('</style>', '  body.map-on #frame { opacity: 0; }\n</style>', 1)
open(D + 'video.html', 'w').write(h); print('gameplay en:', used)
