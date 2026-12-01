"""PIXELDATO · 02 · GTA VI: dónde conseguir el Pegassi Infernus '96 (guía paso a paso, vertical).
Gameplay oficial de Rockstar (pixeldato/clips/gta-vi) de fondo en algunas escenas + mapa oficial de Leonida + esquemas del canal.
uso: python3 pixeldato/videos/gen_02_gta_vi_infernus.py"""
import sys, os, re
R = '/home/user/curiosimundo-animation/'; sys.path.insert(0, R + 'tools')
from corto import corto
D = R + 'pixeldato/videos/02-gta-vi-infernus/'
THEME = {'#FFD23F': '#B6FF3B', '#1565C0, #0B2A5B': '#2a1a52, #120B24', '#1d2a5a, #050a1a': '#2a1a52, #0a0614', 'color-mix(in oklab, #0B2A5B': 'color-mix(in oklab, #120B24'}
SC = [('s0', 0), ('p1', ('uno', 2)), ('p2', 'dos'), ('p3', ('tres', 2)), ('p4', 'cuatro'), ('p5', 'cinco'), ('p6', 'truco')]
CLIP = {'s0': 's1', 'p1': 's2', 'p5': 's4', 'p6': 's0'}   # escena → clip de gameplay
corto(D, 'PIXELDATO · 02 · GTA VI: dónde conseguir el Infernus 96', ['px.js', 'pxlogo.js'], SC,
 [(0, 'PISO <em>7</em>'), ('comisaría', 'EN UNA<br><em>COMISARÍA</em>'), ('infernus', 'PEGASSI<br><em>INFERNUS 96</em>'),
  (('uno', 2), '<em>PASO 1</em><br>CLONADOR DE LLAVES'), ('dos', '<em>PASO 2</em><br>COMISARÍA CROSSTOWN'), (('tres', 2), '<em>PASO 3</em><br>CUÉLATE DETRÁS'),
  ('cuatro', '<em>PASO 4</em><br>SUBE AL PISO 7'), ('cinco', '<em>PASO 5</em><br>CLONA LA LLAVE'), ('truco', '<em>TRUCO</em> FINAL'), ('salta', '¡<em>SALTA</em>!'), ('rastreador', 'QUITA EL<br><em>RASTREADOR</em>')],
 r'''
  const has = id => !!$(id).querySelector('video');
  const pscene = id => { if (has(id)) { const z = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, $(id)); $(id).style.background = '#120B24';
      const b = band(z); mk('rect', { width: 1920, height: 1080, fill: '#120B24', opacity: .25 }, b); return b; } return scene(id, PX.BG); };
  const car = (s, x, y, sc = 1, col = '#ff4fa3') => PX.sprite(s, x, y, 12 * sc, ['.....XXXXXXX........', '...XXwwwwwwwXX......', '.XXXXXXXXXXXXXXXXXX.', 'XXXXXXXXXXXXXXXXXXXX', 'XXkkkXXXXXXXXXXkkkXX', '..kkk..........kkk..'], col);
  const cop = (s, x, y, sc = 1) => { const g = PX.sprite(s, x, y, 10 * sc, ['.....kk.......', '....XwwX......', '.XXXXXXXXXXXX.', 'XXXXXXXXXXXXXX', 'XkkXXXXXXXXkkX', '.kk........kk.'], '#e8eef4'); return g; };
  /* s0: azotea (gameplay) + piso 7 */
  const b0 = pscene('s0'); const f7 = PX.label(b0, 'PISO 7', 1500, 360, 170, '#B6FF3B'); const ic = car(b0, 1320, 520, 1.6);
  tl.fromTo(ic, { opacity: 0 }, { opacity: 1, duration: .3 }, W('infernus') - .3);
  /* p1: clonador de llaves */
  const b1 = pscene('p1'); const phn = mk('g', {}, b1); mk('rect', { x: 760, y: 140, width: 400, height: 760, rx: 50, fill: '#120B24', stroke: '#3BE8FF', 'stroke-width': 10 }, phn);
  PX.sprite(phn, 840, 330, 20, ['...XXX..........', '..X...X.........', '..X...XXXXXXXXXX', '..X...X....X.X.X', '...XXX..........'], '#B6FF3B'); PX.label(phn, 'CLONADOR', 960, 620, 80, '#fff'); PX.label(phn, 'CAPÍTULO 3', 960, 720, 64, '#B6FF3B');
  const rd = PX.label(b1, 'TRABAJO DE RANDY', 960, 1000, 70, '#3BE8FF'); tl.from(phn, { opacity: 0, scale: .7, duration: .4, ease: 'back.out(1.8)', transformOrigin: '960px 520px' }, S.p1 + .2).from(rd, { opacity: 0, duration: .3 }, W('randy') - .2);
  /* p2: mapa oficial con la zona */
  const b2 = scene('p2', '#0b6a8a'); const MZ = mk('g', {}, b2); mk('rect', { width: 1920, height: 1080, fill: '#29a9c9' }, MZ);
  mk('image', { href: 'clips/mapa-leonida-1600.jpg', x: 565, y: 0, width: 789, height: 1080, preserveAspectRatio: 'none' }, MZ);
  const pin = mk('g', {}, MZ); mk('circle', { cx: 1080, cy: 545, r: 46, fill: 'none', stroke: '#B6FF3B', 'stroke-width': 8 }, pin); mk('path', { d: 'M1080 545 l-16 -30 a22 22 0 1 1 32 0z', fill: '#ff4fa3', stroke: '#120B24', 'stroke-width': 4 }, pin);
  tl.from(pin, { opacity: 0, scale: 2.5, duration: .4, ease: 'back.out(2)', transformOrigin: '1080px 530px' }, S.p2 + .4).fromTo(MZ, { scale: 1 }, { scale: 2.4, duration: 3, ease: 'power2.inOut', transformOrigin: '1080px 545px' }, S.p2 + 1);
  const tg = mk('g', {}, b2); mk('rect', { x: 160, y: 760, width: 1600, height: 250, rx: 30, fill: 'rgb(18 11 36 / .9)', stroke: '#B6FF3B', 'stroke-width': 6 }, tg);
  PX.label(tg, 'COMISARÍA DE CROSSTOWN · NW 9TH ST', 960, 860, 72, '#fff'); PX.label(tg, 'AL ESTE DEL HOSPITAL ROCKRIDGE · VICE CITY', 960, 960, 54, '#3BE8FF'); tl.from(tg, { opacity: 0, y: 40, duration: .4 }, W('crosstown') - .3);
  PX.label(b2, 'MAPA OFICIAL · ROCKSTAR GAMES · ZONA APROXIMADA', 960, 60, 36, 'rgb(255 255 255 / .85)');
  /* p3: la puerta del garaje */
  const b3 = scene('p3', PX.BG); mk('rect', { x: 300, y: 200, width: 1320, height: 700, fill: '#2a2440' }, b3); mk('rect', { y: 900, width: 1920, height: 180, fill: '#1a1430' }, b3);
  PX.label(b3, 'GARAJE · POLICÍA', 960, 180, 70, '#3BE8FF'); const gate = mk('rect', { x: 700, y: 520, width: 520, height: 380, fill: '#5a5470', stroke: '#8a84a0', 'stroke-width': 8 }, b3);
  for (let k = 1; k < 8; k++) mk('line', { x1: 700, x2: 1220, y1: 520 + k * 47, y2: 520 + k * 47, stroke: '#8a84a0', 'stroke-width': 4 }, b3);
  const pc = cop(b3, 760, 760, 1.4), me = PX.sprite(b3, 1500, 760, 14, ['.XX.', 'XXXX', '.XX.', 'XXXX', 'X..X'], '#B6FF3B'); const tO = W('patrulla') - .3, tI = W('cuélate');
  gm.onFrame($('p3'), (l, i) => { const t = i.time, up = gm.clamp((t - tO) / .8) * (1 - gm.clamp((t - tI - 1.2) / .8));
    gate.setAttribute('height', 380 * (1 - up)); pc.setAttribute('transform', `translate(${760 - gm.clamp((t - tO - .6) / 1.5) * 1000} 760)`); me.setAttribute('transform', `translate(${1500 - gm.clamp((t - tI + .2) / 1.4) * 600} 760)`); });
  /* p4: estructura de 7 pisos */
  const b4 = scene('p4', PX.BG); const fl = []; for (let k = 0; k < 7; k++) { const y = 940 - k * 125; mk('rect', { x: 420, y, width: 1080, height: 14, fill: '#3BE8FF', opacity: .6 }, b4); PX.label(b4, 'P' + (k + 1), 360, y - 20, 56, k === 6 ? '#B6FF3B' : '#fff');
    if (k < 6) [0, 1, 2].forEach(c => cop(b4, 560 + c * 300 + (k % 2) * 120, y - 62, .9)); fl.push(y); }
  car(b4, 1100, 940 - 6 * 125 - 74, 1.2); const pd = PX.sprite(b4, 0, 0, 10, ['.XX.', 'XXXX', '.XX.', 'XXXX', 'X..X'], '#B6FF3B');
  gm.onFrame($('p4'), (l, i) => { const k = gm.clamp((i.time - S.p4 - .3) / 3.2), lv = k * 6, y = 940 - lv * 125 - 50, x = 1450 - (Math.floor(lv) % 2) * 950 + (lv % 1) * ((Math.floor(lv) % 2) ? 950 : -950) * 0; pd.setAttribute('transform', `translate(${1420 - (lv % 2 < 1 ? (lv % 1) * 900 : (1 - lv % 1) * 900)} ${y})`); });
  /* p5: clonar la llave (gameplay) */
  const b5 = pscene('p5'); mk('rect', { x: 460, y: 440, width: 1000, height: 70, rx: 35, fill: 'rgb(18 11 36 / .8)', stroke: '#B6FF3B', 'stroke-width': 6 }, b5); const kb = mk('rect', { x: 470, y: 450, width: 0, height: 50, rx: 25, fill: '#B6FF3B' }, b5);
  const kp = PX.label(b5, '0 %', 960, 640, 110, '#fff'); gm.onFrame($('p5'), (l, i) => { const k = gm.clamp((i.time - S.p5 - .3) / 2.2); kb.setAttribute('width', 980 * k); kp.textContent = k < 1 ? Math.round(k * 100) + ' %' : 'LLAVE CLONADA'; });
  /* p6: el salto (gameplay) */
  const b6 = pscene('p6'); const rmp = mk('g', {}, b6); PX.label(rmp, 'RAMPA', 420, 300, 90, '#fff'); mk('path', { d: 'M260 220 L580 360 M580 220 L260 360', stroke: '#ff4fa3', 'stroke-width': 18, 'stroke-linecap': 'round' }, rmp);
  const arc = mk('path', { d: 'M760 820 Q1180 120 1700 700', stroke: '#B6FF3B', 'stroke-width': 12, fill: 'none', 'stroke-dasharray': '30 20' }, b6); tl.from(arc, { draw: 0, duration: .9 }, W('salta') - .2);
  const jc = car(b6, 0, 0, 1.1); gm.onFrame($('p6'), (l, i) => { const k = gm.clamp((i.time - W('salta') + .1) / 1.3), x = 760 + k * 940, y = (1 - k) * (1 - k) * 820 + 2 * (1 - k) * k * 120 + k * k * 700; jc.setAttribute('transform', `translate(${x - 120} ${y - 80})`); });
  const stars = [0, 1, 2, 3].map(k => PX.sprite(b6, 1180 + k * 120, 160, 10, ['....X....', '...XXX...', 'XXXXXXXXX', '.XXXXXXX.', '..XX.XX..', '.XX...XX.'], '#ff4fa3')); tl.to(stars, { opacity: 0, duration: .25, stagger: .2 }, W('policía', 2) - .2);
''', 'qué', '¿QUÉ <span style="color:#B6FF3B">SÚPER COCHE</span><br>BUSCAMOS DESPUÉS?',
 [[0, 'cuatro', 'tension_up'], ['cuatro', 'qué', 'tension'], ['qué', 99, 'end']], hits=[('siete', 1), 'salta'], theme=THEME, card=False)
h = open(D + 'video.html').read(); used = []
for sid, c in CLIP.items():
    if os.path.exists(R + 'pixeldato/clips/gta-vi/' + c + '.mp4'):
        used.append(sid); h = re.sub(rf'(<section class="scene" id="{sid}"[^>]*>)', rf'\1<video src="clips/{c}.mp4" muted style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></video><div style="position:absolute;inset:0;background:linear-gradient(rgb(18 11 36 / .88), rgb(18 11 36 / .2) 32%, rgb(18 11 36 / .2) 58%, rgb(18 11 36 / .9) 74%)"></div>', h)
h = h.replace('<div id="frame"></div>', '<div id="frame"></div><div style="position:absolute;right:40px;top:1190px;z-index:7;font:400 44px Bebas Neue;letter-spacing:.08em;color:#fff;opacity:.85">PIXEL<span style="color:#B6FF3B">DATO</span></div><div style="position:absolute;left:40px;top:1190px;z-index:7;font:700 26px Inter;color:#c9c2e8;opacity:.8">Según guías de jugadores · puede variar</div>')
h = h.replace('  /* subtítulos verticales', "  { const z = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, pr); MARK(z, 540, 860, 420); tl.from(z, { opacity: 0, scale: .6, duration: .5, ease: 'back.out(1.8)', transformOrigin: '540px 860px' }, S.promo + .2); }\n  /* subtítulos verticales", 1)
open(D + 'video.html', 'w').write(h); print('gameplay en:', used)
