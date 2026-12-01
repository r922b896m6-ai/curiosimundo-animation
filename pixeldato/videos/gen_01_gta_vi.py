"""PIXELDATO · 01 · GTA VI (vertical). Si existe pixeldato/clips/gta-vi/<escena>.mp4, esa escena usa el gameplay de fondo
(silenciado) con los datos encima; si no, usa la animación del canal. uso: python3 pixeldato/videos/gen_01_gta_vi.py"""
import sys, os, re
R = '/home/user/curiosimundo-animation/'; sys.path.insert(0, R + 'tools')
from corto import corto
D = R + 'pixeldato/videos/01-gta-vi/'; CL = R + 'pixeldato/clips/gta-vi/'
THEME = {'#FFD23F': '#B6FF3B', '#1565C0, #0B2A5B': '#2a1a52, #120B24', '#1d2a5a, #050a1a': '#2a1a52, #0a0614', 'color-mix(in oklab, #0B2A5B': 'color-mix(in oklab, #120B24'}
SC = [('s0', 0), ('s1', 'según'), ('s2', 'antes'), ('s3', ('gta', 2)), ('s4', 'locura'), ('s5', 'retrasó'), ('s6', 'mapa')]
corto(D, 'PIXELDATO · 01 · GTA VI: el estreno más grande de la historia', ['px.js', 'pxlogo.js'], SC,
 [(0, '<em>$3.790</em><br>MILLONES'), ('día', 'EN UN SOLO <em>DÍA</em>'), ('estreno', 'EL ESTRENO MÁS<br><em>GRANDE</em> DE LA HISTORIA'), ('antes', '<em>32,5 M</em> COPIAS<br>ANTES DE SALIR'),
  (('gta', 2), 'GTA V (2013):<br><em>~$800 M</em>'), (('cinco', 2), 'CASI <em>×5</em>'), ('locura', 'TRÁILER 1:<br><em>90 M</em> EN 24 H'), ('guinness', 'RÉCORD<br><em>GUINNESS</em>'),
  ('retrasó', '<em>2</em> RETRASOS'), ('diecinueve', '<em>19 · 11 · 2026</em>'), ('mapa', 'EL MAPA:<br><em>LEONIDA</em>')],
 r'''
  const has = id => !!$(id).querySelector('video');
  const pscene = (id) => { if (has(id)) { const z = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, $(id)); $(id).style.background = '#120B24';
      const b = band(z); mk('rect', { width: 1920, height: 1080, fill: '#120B24', opacity: .2 }, b); return b; } return scene(id, PX.BG); };
  /* s0: dinero */
  const b0 = pscene('s0'); if (!has('s0')) { const c = PX.city(b0); gm.onFrame($('s0'), (l, i) => c.anim(i.time)); }
  const m0 = PX.counter(b0, 960, 600, 230, v => '$' + PX.num(v)); gm.onFrame($('s0'), (l, i) => m0.set(3790000000 * gm.clamp(.93 + i.time / 6)));
  /* s1: récord */
  const b1 = pscene('s1'); if (!has('s1')) PX.city(b1, { night: true });
  const tro = PX.sprite(b1, 760, 180, 34, ['XXXXXXXXXXXX', 'XkXXXXXXXXkX', 'XkXXXXXXXXkX', '.kXXXXXXXXk.', '..XXXXXXXX..', '...XXXXXX...', '.....XX.....', '.....XX.....', '...XXXXXX...', '..XXXXXXXX..'], '#B6FF3B'); PX.label(b1, '#1', 960, 360, 110, '#120B24');
  [['PELÍCULAS', 'películas', 380], ['DISCOS', 'discos', 960], ['JUEGOS', 'juegos', 1540]].forEach(([t, w, x]) => { const g = mk('g', {}, b1); PX.label(g, t, x, 860, 90, '#fff'); mk('path', { d: `M${x - 150} 820 L${x + 150} 820`, stroke: '#ff4fa3', 'stroke-width': 14 }, g); tl.from(g, { opacity: 0, y: 30, duration: .25 }, W(w) - .2); });
  /* s2: copias reservadas */
  const b2 = pscene('s2'); const boxes = []; for (let r = 0; r < 4; r++) for (let c = 0; c < 10; c++) boxes.push(mk('rect', { x: 260 + c * 142, y: 300 + r * 150, width: 110, height: 130, rx: 10, fill: (r + c) % 2 ? '#3BE8FF' : '#B6FF3B', opacity: .9 }, b2));
  tl.from(boxes, { scale: 0, opacity: 0, duration: .2, stagger: .03, transformOrigin: '50% 50%' }, S.s2 + .2); PX.label(b2, '32.500.000', 960, 960, 130, '#fff');
  /* s3: comparación */
  const b3 = pscene('s3'); const bars = PX.bars(b3, [{ name: 'GTA V · 2013', v: 800, label: '$800 M', c: '#3BE8FF' }, { name: 'GTA VI · 2026', v: 3790, label: '$3.790 M', c: '#B6FF3B' }], { x0: 500, w: 360, gap: 200, h: 640, y0: 900 });
  bars[0].grow(tl, S.s3 + .3); bars[1].grow(tl, W('cinco', 2) - .4, 1.2);
  /* s4: tráiler */
  const b4 = pscene('s4'); const pl = PX.player(b4, 360, 120, 1200, 640); const vc = PX.counter(b4, 960, 960, 150, v => PX.num(v) + ' VISTAS'); const tv = W('vistas') - .6;
  gm.onFrame($('s4'), (l, i) => { const k = gm.clamp((i.time - tv + 1.5) / 2.5); vc.set(90421491 * k); pl.bar.setAttribute('width', (pl.w - 80) * k); });
  const gb = PX.label(b4, 'GUINNESS', 1560, 230, 90, '#B6FF3B'); gb.setAttribute('transform', 'rotate(12 1560 230)'); tl.from(gb, { opacity: 0, scale: 2, duration: .3, transformOrigin: '1560px 200px' }, W('guinness') - .2);
  /* s5: retrasos */
  const b5 = pscene('s5'); const c1 = PX.cal(b5, 420, 330, 'PLAN', '2025', false), c2 = PX.cal(b5, 960, 330, 'MAYO', '26 · 2026', false), c3 = PX.cal(b5, 1500, 330, 'NOVIEMBRE', '19 · 2026', true);
  tl.from(c1.g, { opacity: 0, y: 40, duration: .3 }, S.s5 + .2).from(c1.mark, { draw: 0, duration: .3 }, S.s5 + .5).from(c2.g, { opacity: 0, y: 40, duration: .3 }, S.s5 + .8).from(c2.mark, { draw: 0, duration: .3 }, S.s5 + 1.1)
    .from(c3.g, { opacity: 0, y: 40, scale: 1.2, duration: .4 }, W('diecinueve') - .3).from(c3.mark, { draw: 0, duration: .4 }, W('diecinueve') + .2);
  /* s6: mapa oficial de Leonida (Rockstar Games) con ubicaciones */
  const b6 = scene('s6', '#0b6a8a'); const MZ = mk('g', {}, b6); mk('rect', { width: 1920, height: 1080, fill: '#29a9c9' }, MZ);
  mk('image', { href: 'clips/mapa-leonida-1600.jpg', x: 565, y: 0, width: 789, height: 1080, preserveAspectRatio: 'none' }, MZ);
  const pin = (x, y, t, dy = -70) => { const g = mk('g', {}, MZ); mk('path', { d: `M${x} ${y} l-16 -30 a22 22 0 1 1 32 0z`, fill: '#ff4fa3', stroke: '#120B24', 'stroke-width': 4 }, g); mk('circle', { cx: x, cy: y - 44, r: 7, fill: '#fff' }, g); PX.label(g, t, x, y + dy, 46, '#B6FF3B'); return g; };
  [['VICE CITY', 'vice', 1086, 560], ['LOS CAYOS', 'cayos', 1022, 896], ['GRASSRIVERS', 'grassrivers', 923, 716], ['PORT GELLHORN', 'port', 811, 389]].forEach(([t, w, x, y]) => { const p = pin(x, y, t); tl.from(p, { opacity: 0, y: -40, duration: .35, ease: 'back.out(2)' }, W(w) - .2); });
  tl.fromTo(MZ, { scale: 1 }, { scale: 1.35, duration: 4, ease: 'power1.inOut', transformOrigin: '960px 600px' }, W('vice') - .5);
  PX.label(b6, 'MAPA OFICIAL · ROCKSTAR GAMES', 960, 1060, 40, 'rgb(255 255 255 / .85)');
''', ('ya', 2), '¿YA LO <span style="color:#B6FF3B">JUGASTE</span>?',
 [[0, ('gta', 2), 'tension_up'], [('gta', 2), 'mapa', 'tension'], ['mapa', 99, 'end']], hits=[('cinco', 2), 'guinness', 'diecinueve'],
 final=('qué', '¿QUÉ FUE LO PRIMERO<br>QUE HICISTE EN <span style="color:#B6FF3B">VICE CITY</span>?'), theme=THEME, card=False)
# gameplay: inyecta <video> en las escenas que tengan clip
h = open(D + 'video.html').read(); used = []
for sid, _ in SC:
    f = CL + sid + '.mp4'
    if os.path.exists(f):
        rel = 'clips/' + sid + '.mp4'; used.append(sid)
        h = re.sub(rf'(<section class="scene" id="{sid}"[^>]*>)', rf'\1<video src="{rel}" muted style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></video><div style="position:absolute;inset:0;background:linear-gradient(rgb(18 11 36 / .88), rgb(18 11 36 / .2) 32%, rgb(18 11 36 / .2) 58%, rgb(18 11 36 / .9) 74%)"></div>', h)
h = h.replace('<html ', '<html data-brand="pixeldato" ', 1)
h = h.replace('<div id="frame"></div>', '<div id="frame"></div><div id="logo" style="position:absolute;right:40px;top:1190px;z-index:7;font:400 44px Bebas Neue;letter-spacing:.08em;color:#fff;opacity:.85">PIXEL<span style="color:#B6FF3B">DATO</span></div>')
h = h.replace('  /* subtítulos verticales', "  { const z = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, pr); MARK(z, 540, 860, 420); tl.from(z, { opacity: 0, scale: .6, duration: .5, ease: 'back.out(1.8)', transformOrigin: '540px 860px' }, S.promo + .2); }\n  /* subtítulos verticales", 1)
open(D + 'video.html', 'w').write(h); print('gameplay en:', used or 'ninguna (animación del canal)')
