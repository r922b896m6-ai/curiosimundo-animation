"""PIXELDATO · 04 · GTA VI: el easter egg del ovni («The Truth Is Out There»). Mapa oficial con zoom y flecha a la zona.
uso: python3 pixeldato/videos/gen_04_gta_vi_ovni.py"""
import sys, os, re
R = '/home/user/curiosimundo-animation/'; sys.path.insert(0, R + 'tools')
from corto import corto
D = R + 'pixeldato/videos/04-gta-vi-ovni/'
THEME = {'#FFD23F': '#B6FF3B', '#1565C0, #0B2A5B': '#2a1a52, #120B24', '#1d2a5a, #050a1a': '#2a1a52, #0a0614', 'color-mix(in oklab, #0B2A5B': 'color-mix(in oklab, #120B24'}
SC = [('s0', 0), ('p1', 'uno'), ('map', ('dos', 3)), ('p3', 'tres'), ('p4', 'cuatro'), ('p5', 'cuando'), ('p6', 'despiertas')]
CLIP = {'s0': 's5', 'p1': 's2', 'p6': 's1'}
corto(D, 'PIXELDATO · 04 · GTA VI: el easter egg del ovni', ['px.js', 'pxlogo.js'], SC,
 [(0, '<em>2:00</em> AM'), ('gellhorn', 'AL ESTE DE<br><em>PORT GELLHORN</em>'),
  ('uno', '<em>PASO 1</em><br>CAPÍTULO 2'), (('dos', 3), '<em>PASO 2</em><br>DE NOCHE Y SOLO'), ('aquí', '<em>AQUÍ</em>'),
  ('tres', '<em>PASO 3</em><br>EL COCHE ABANDONADO'), ('cuatro', '<em>PASO 4</em><br>SIGUE EL RASTRO'), ('rayo', 'UN RAYO DE<br><em>LUZ</em>'),
  ('cuando', 'EL OVNI<br><em>LA SUELTA</em>'), (('vuelve', 2), 'EL OVNI<br><em>VUELVE</em>'), ('despiertas', '<em>3 DÍAS</em><br>DESPUÉS')],
 r'''
  const has = id => !!$(id).querySelector('video');
  const pscene = id => { if (has(id)) { const z = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, $(id)); $(id).style.background = '#120B24';
      const b = band(z); mk('rect', { width: 1920, height: 1080, fill: '#120B24', opacity: .25 }, b); return b; } return scene(id, 'linear-gradient(#05030d, #120B24)'); };
  const ufo = (s) => { const g = mk('g', {}, s); PX.sprite(g, -120, -60, 15, ['.....XXXXXX.....', '...XXwwwwwwXX...', 'XXXXXXXXXXXXXXXX', 'XkXXkXXXXkXXkXXX', '.XXXXXXXXXXXXXX.', '....XXXXXXXX....'], '#3BE8FF'); return g; };
  const beam = (s, x, y0, y1, w = 260) => mk('path', { d: `M${x - 60} ${y0} L${x + 60} ${y0} L${x + w / 2} ${y1} L${x - w / 2} ${y1}Z`, fill: '#B6FF3B', opacity: .35 }, s);
  const person = (s, col = '#fff') => PX.sprite(s, 0, 0, 12, ['.XX.', 'XXXX', '.XX.', 'XXXX', 'X..X'], col);
  const stars = s => { for (let i = 0; i < 90; i++) mk('rect', { x: gm.random('x' + i) * 1920, y: gm.random('y' + i) * 700, width: 6, height: 6, fill: '#fff', opacity: .3 + gm.random('o' + i) * .6 }, s); };
  const trees = (s, y = 900) => { for (let i = 0; i < 16; i++) PX.sprite(s, i * 125 - 20, y - 260 - (i % 3) * 30, 20, ['..XX..', '.XXXX.', 'XXXXXX', '.XXXX.', 'XXXXXX', '..XX..', '..XX..'], '#14301f'); mk('rect', { y, width: 1920, height: 180, fill: '#0c1a12' }, s); };
  /* s0: gancho */
  const b0 = pscene('s0'); const u0 = ufo(b0); const be0 = beam(b0, 960, 330, 1000); gm.onFrame($('s0'), (l, i) => { u0.setAttribute('transform', `translate(${960 + Math.sin(i.time * 1.3) * 160} ${250 + Math.sin(i.time * 2.1) * 20})`); be0.setAttribute('transform', `translate(${Math.sin(i.time * 1.3) * 160} 0)`); be0.setAttribute('opacity', .2 + Math.abs(Math.sin(i.time * 4)) * .25); });
  PX.label(b0, '2:00 AM', 1600, 140, 110, '#B6FF3B');
  /* p1: capítulo 2 */
  const b1 = pscene('p1'); const bd = mk('g', {}, b1); mk('rect', { x: 660, y: 250, width: 600, height: 420, rx: 40, fill: 'rgb(18 11 36 / .85)', stroke: '#B6FF3B', 'stroke-width': 10 }, bd); PX.label(bd, 'CAPÍTULO', 960, 400, 90); PX.label(bd, '2', 960, 620, 220, '#B6FF3B');
  tl.from(bd, { opacity: 0, scale: .6, duration: .4, ease: 'back.out(1.8)', transformOrigin: '960px 460px' }, S.p1 + .2);
  /* MAPA: captura oficial, zoom y flecha (zona rural al este de Port Gellhorn) */
  const m = $('map'); m.style.background = '#29a9c9'; const zs = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, m);
  const MG = mk('g', {}, zs); const sc0 = 1080 / 2805, oy = 230; mk('image', { href: 'clips/mapa-leonida.jpg', x: 0, y: oy, width: 1080, height: 3840 * sc0, preserveAspectRatio: 'none' }, MG);
  const P = [1041 * sc0, oy + 1381 * sc0], C = [540, 980], Z = 4.5, tZ = S.map + 1.2, tA = W('aquí') - .3;
  const ring = mk('circle', { cx: C[0], cy: C[1], r: 60, fill: 'none', stroke: '#ff4fa3', 'stroke-width': 10, opacity: 0 }, zs), ring2 = mk('circle', { cx: C[0], cy: C[1], r: 90, fill: 'none', stroke: '#B6FF3B', 'stroke-width': 12, 'stroke-dasharray': '24 14', opacity: 0 }, zs);
  const arrow = mk('g', { opacity: 0 }, zs); PX.sprite(arrow, C[0] - 80, C[1] - 290, 20, ['..XXXX..', '..XXXX..', '..XXXX..', '..XXXX..', 'XXXXXXXX', '.XXXXXX.', '..XXXX..', '...XX...'], '#B6FF3B');
  const lab = mk('g', { opacity: 0 }, zs); mk('rect', { x: 110, y: 1400, width: 860, height: 150, rx: 24, fill: 'rgb(18 11 36 / .9)', stroke: '#B6FF3B', 'stroke-width': 6 }, lab); PX.label(lab, 'CAMINOS RURALES · CONDADO DE KELLY', 540, 1472, 58); PX.label(lab, 'AL ESTE DE PORT GELLHORN · CERCA DEL MOTEL STARLET', 540, 1528, 36, '#3BE8FF');
  gm.onFrame(m, (l, i) => { const t = i.time, k = gm.clamp((t - tZ) / 1.8), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2, s = 1 + (Z - 1) * e;
    const tx = P[0] + (C[0] - P[0]) * e, ty = P[1] + (C[1] - P[1]) * e; MG.setAttribute('transform', `translate(${tx - P[0] * s} ${ty - P[1] * s}) scale(${s})`);
    const on = gm.clamp((t - tA) / .3); arrow.setAttribute('opacity', on); arrow.setAttribute('transform', `translate(0 ${-Math.abs(Math.sin(t * 5)) * 40})`);
    ring.setAttribute('opacity', on * (1 - ((t * 1.2) % 1))); ring.setAttribute('r', 50 + ((t * 1.2) % 1) * 120); ring2.setAttribute('opacity', on); lab.setAttribute('opacity', gm.clamp((t - tA - .3) / .3)); });
  const mt = mk('text', { x: 540, y: 1860, 'text-anchor': 'middle', 'font-family': 'Inter', 'font-weight': 700, 'font-size': 26, fill: 'rgb(255 255 255 / .85)' }, zs); mt.textContent = 'Captura: mapa oficial de Leonida · Rockstar Games · zona aproximada';
  /* p3: coche abandonado con luces */
  const b3 = pscene('p3'); stars(b3); trees(b3); mk('rect', { y: 860, width: 1920, height: 60, fill: '#2a2a30' }, b3);
  const cr = PX.sprite(b3, 760, 740, 14, ['....XXXXXX......', '...XXwwwwXX.....', 'XXXXXXXXXXXXXXXX', 'XXXXXXXXXXXXXXXX', '.kk.........kk..'], '#5a5470'); const hl = mk('path', { d: 'M990 800 L1400 740 L1400 880Z', fill: '#fff6c0', opacity: .4 }, b3);
  const bl = mk('circle', { cx: 990, cy: 800, r: 16, fill: '#ffb030' }, b3); gm.onFrame($('p3'), (l, i) => { const on = Math.sin(i.time * 8) > 0; bl.setAttribute('opacity', on ? 1 : .2); hl.setAttribute('opacity', on ? .45 : .15); });
  const nx = PX.label(b3, 'SI NO ESTÁ → OTRA NOCHE', 960, 300, 70, '#3BE8FF'); tl.from(nx, { opacity: 0, duration: .3 }, W('noche', 2) - .6);
  /* p4: el rastro y el rayo */
  const b4 = pscene('p4'); stars(b4); trees(b4, 960); const dots = Array.from({ length: 8 }, (_, k) => mk('rect', { x: 240 + k * 120, y: 900 - (k % 2) * 20, width: 20, height: 12, fill: '#ff4fa3' }, b4));
  const pl = person(b4, '#B6FF3B'); const cone = mk('path', { d: 'M0 0 L260 -70 L260 70Z', fill: '#fff6c0', opacity: .3 }, b4);
  const u4 = ufo(b4); u4.setAttribute('transform', 'translate(1500 230)'); u4.setAttribute('opacity', 0); const be4 = beam(b4, 1500, 300, 960, 300); be4.setAttribute('opacity', 0); const wm = person(b4, '#fff');
  const tR = W('rayo') - .4; gm.onFrame($('p4'), (l, i) => { const t = i.time, k = gm.clamp((t - S.p4 - .3) / (tR - S.p4)); const x = 200 + k * 1000; pl.setAttribute('transform', `translate(${x} 900)`); cone.setAttribute('transform', `translate(${x + 50} 930)`);
    dots.forEach((d, j) => d.setAttribute('opacity', (x > 240 + j * 120) ? .3 : 1)); const on = gm.clamp((t - tR) / .4); u4.setAttribute('opacity', on); be4.setAttribute('opacity', on * (.3 + Math.abs(Math.sin(t * 4)) * .2)); wm.setAttribute('opacity', on); wm.setAttribute('transform', `translate(1476 ${640 + Math.sin(t * 3) * 20})`); });
  /* p5: el ovni vuelve, a por ti */
  const b5 = pscene('p5'); stars(b5); trees(b5, 960); const pp = person(b5, '#B6FF3B'); const u5 = ufo(b5); const be5 = beam(b5, 960, 300, 960, 260); const fl = mk('rect', { width: 1920, height: 1080, fill: '#fff', opacity: 0 }, b5);
  const tV = W('vuelve', 2) - .3, tT = W('ti') - .2; gm.onFrame($('p5'), (l, i) => { const t = i.time; const ux = t < tV ? 2300 : 960 + Math.max(0, 1 - (t - tV) / 1) * 1300; u5.setAttribute('transform', `translate(${ux} 230)`);
    be5.setAttribute('opacity', t > tV + 1 ? .25 + Math.abs(Math.sin(t * 5)) * .2 : 0); const up = gm.clamp((t - tT) / 1.2); pp.setAttribute('transform', `translate(${936 - (t < tV ? (tV - t) * 120 : 0)} ${900 - up * 560})`); fl.setAttribute('opacity', gm.clamp((t - tT - .9) / .3) * (1 - gm.clamp((t - tT - 1.5) / .6))); });
  /* p6: trofeo (gameplay de día) */
  const b6 = pscene('p6'); const tro = mk('g', {}, b6); mk('rect', { x: 360, y: 640, width: 1200, height: 220, rx: 30, fill: 'rgb(18 11 36 / .92)', stroke: '#c98a4a', 'stroke-width': 8 }, tro);
  PX.sprite(tro, 400, 680, 15, ['XXXXXXXXX', 'XXXXXXXXX', '.XXXXXXX.', '..XXXXX..', '....X....', '..XXXXX..'], '#c98a4a'); PX.label(tro, 'TROFEO DE BRONCE', 1080, 720, 56, '#c98a4a'); PX.label(tro, 'THE TRUTH IS OUT THERE', 1080, 810, 74, '#fff');
  tl.from(tro, { opacity: 0, y: 120, duration: .5, ease: 'back.out(1.6)' }, W('bronce') - .3); PX.label(b6, 'DÍA 3', 1640, 150, 120, '#B6FF3B');
''', 'tú', '¿TÚ YA TE DEJASTE<br><span style="color:#B6FF3B">ABDUCIR</span>?',
 [[0, 'cuatro', 'tension_up'], ['cuatro', 'tú', 'tension'], ['tú', 99, 'end']], hits=['aquí', 'ti', 'bronce'], theme=THEME, card=False)
h = open(D + 'video.html').read(); used = []
for sid, c in CLIP.items():
    if os.path.exists(R + 'pixeldato/clips/gta-vi/' + c + '.mp4'):
        used.append(sid); h = re.sub(rf'(<section class="scene" id="{sid}"[^>]*>)', rf'\1<video src="clips/{c}.mp4" muted style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></video><div style="position:absolute;inset:0;background:linear-gradient(rgb(18 11 36 / .88), rgb(18 11 36 / .2) 32%, rgb(18 11 36 / .2) 58%, rgb(18 11 36 / .9) 74%)"></div>', h)
h = h.replace('<div id="frame"></div>', '<div id="frame"></div><div style="position:absolute;right:40px;top:1190px;z-index:7;font:400 44px Bebas Neue;letter-spacing:.08em;color:#fff;opacity:.85">PIXEL<span style="color:#B6FF3B">DATO</span></div><div style="position:absolute;left:40px;top:1190px;z-index:7;font:700 26px Inter;color:#c9c2e8;opacity:.8">Según guías de jugadores · puede variar</div>')
h = h.replace('  /* subtítulos verticales', "  { const z = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, pr); MARK(z, 540, 860, 420); tl.from(z, { opacity: 0, scale: .6, duration: .5, ease: 'back.out(1.8)', transformOrigin: '540px 860px' }, S.promo + .2); }\n  /* subtítulos verticales", 1)
open(D + 'video.html', 'w').write(h); print('gameplay en:', used)
