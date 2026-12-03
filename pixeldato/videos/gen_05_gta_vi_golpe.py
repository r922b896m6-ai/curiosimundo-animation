"""PIXELDATO · 05 · GTA VI: el golpe al banco Sinfrontera (capítulo 3), resumen con spoilers.
Gameplay oficial de combate (Rockstar, «An Extended Look») + escenas pixeladas del banco: rehenes, tiroteo (sangre mínima, pixelada), cámara, finales.
uso: python3 pixeldato/videos/gen_05_gta_vi_golpe.py"""
import sys, os, re
R = '/home/user/curiosimundo-animation/'; sys.path.insert(0, R + 'tools')
from corto import corto
D = R + 'pixeldato/videos/05-gta-vi-golpe/'
THEME = {'#FFD23F': '#B6FF3B', '#1565C0, #0B2A5B': '#2a1a52, #120B24', '#1d2a5a, #050a1a': '#2a1a52, #0a0614', 'color-mix(in oklab, #0B2A5B': 'color-mix(in oklab, #120B24'}
SC = [('s0', 0), ('p1', 'plan'), ('p2', 'jason'), ('p3', 'abajo'), ('p4', 'arriba'), ('p5', 'luego'), ('p6', 'logras'), ('p7', 'swat')]
CLIP = {'s0': 'h3', 'p3': 'h4', 'p4': 'h2', 'p7': 's0'}
corto(D, 'PIXELDATO · 05 · GTA VI: el golpe al banco del capítulo 3', ['px.js', 'pxlogo.js'], SC,
 [(0, '<em>11</em> MINUTOS'), ('spoilers', '<em>SPOILERS</em><br>CAPÍTULO 3'), ('raúl', 'EL PLAN<br>DE <em>RAÚL</em>'), ('torres', '<em>3</em> TORRES'),
  ('jason', 'LOS <em>REHENES</em>'), ('escondido', 'GUARDIA<br><em>ESCONDIDO</em>'), ('abajo', 'LUCÍA<br>Y <em>LEX</em>'), ('alarma', '¡NO LO NOQUEES<br><em>ANTES</em>!'),
  ('arriba', 'A <em>TIROS</em><br>HASTA LA AZOTEA'), ('luego', 'LA <em>CÁMARA</em>'), ('diez', '<em>10</em> FAJOS'), ('logras', 'FINAL<br><em>PERFECTO</em>'), ('swat', 'SI NO…<br><em>SWAT</em>'), ('autobús', 'PERSECUCIÓN<br>EN <em>AUTOBÚS</em>')],
 r'''
  const has = id => !!$(id).querySelector('video');
  const pscene = id => { if (has(id)) { const z = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, $(id)); $(id).style.background = '#120B24';
      const b = band(z); mk('rect', { width: 1920, height: 1080, fill: '#120B24', opacity: .2 }, b); return b; } return scene(id, 'linear-gradient(#120B24, #1a1430)'); };
  const man = (s, col, gun = false, sc = 30) => PX.sprite(s, 0, 0, sc, gun ? ['.XX....', 'XXXX...', '.XXkkkk', 'XXXX...', 'X..X...'] : ['.XX.', 'XXXX', '.XX.', 'XXXX', 'X..X'], col);
  const kneel = (s, col) => PX.sprite(s, 0, 0, 30, ['.XX.', 'XXXX', 'XXXX', 'XXX.'], col);
  const blood = (s, x, y) => { const g = mk('g', { opacity: 0 }, s); [[0, 0], [14, 6], [-10, 10], [6, 16], [22, -4]].forEach(([dx, dy]) => mk('rect', { x: x + dx, y: y + dy, width: 10, height: 10, fill: '#b3121b' }, g)); return g; };
  const flash = (s, x, y) => mk('circle', { cx: x, cy: y, r: 22, fill: '#fff6a0', opacity: 0 }, s);
  const bank = (s) => { mk('rect', { width: 1920, height: 1080, fill: '#1a1430' }, s); mk('rect', { y: 860, width: 1920, height: 220, fill: '#3a2f4a' }, s); for (let i = 0; i < 6; i++) mk('rect', { x: 120 + i * 320, y: 120, width: 60, height: 740, fill: '#2a2440' }, s);
    mk('rect', { x: 1380, y: 560, width: 480, height: 300, fill: '#4a3f5a' }, s); PX.label(s, 'SINFRONTERA', 960, 110, 70, '#3BE8FF'); };
  /* s0: gancho con gameplay de combate + reloj */
  const b0 = pscene('s0'); const t0 = PX.label(b0, '11:00', 1560, 200, 150, '#B6FF3B');
  gm.onFrame($('s0'), (l, i) => { const s = Math.max(0, 660 - Math.floor(i.time * 9)); t0.textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); });
  const sp = mk('g', {}, b0); mk('rect', { x: 120, y: 120, width: 520, height: 120, rx: 20, fill: '#ff4fa3' }, sp); PX.label(sp, '⚠ SPOILERS', 380, 205, 80, '#fff'); tl.from(sp, { opacity: 0, scale: 1.4, duration: .3, transformOrigin: '380px 180px' }, W('spoilers') - .3);
  /* p1: torres y cuenta atrás */
  const b1 = pscene('p1'); const tw = [460, 960, 1460].map(x => { const g = mk('g', {}, b1); PX.sprite(g, x - 40, 300, 20, ['..XX..', '.X..X.', '..XX..', '..XX..', '.XXXX.', '.X..X.', 'XX..XX', 'X....X', 'X....X', 'X....X'], '#8a84a0'); return g; });
  const bo = [460, 960, 1460].map(x => mk('circle', { cx: x + 20, cy: 380, r: 10, fill: '#ffb030', opacity: 0 }, b1)); const tB = W('torres') - .2;
  bo.forEach((c, k) => tl.to(c, { attr: { r: 160 }, opacity: .9, duration: .2 }, tB + k * .25).to(c, { opacity: 0, duration: .5 }, tB + k * .25 + .25)); tw.forEach((g, k) => tl.to(g, { opacity: .25, duration: .3 }, tB + k * .25 + .2));
  const t1 = PX.label(b1, '11:00', 960, 900, 160, '#B6FF3B'); gm.onFrame($('p1'), (l, i) => { const s = i.time < W('cuenta') ? 660 : Math.max(0, 660 - Math.floor((i.time - W('cuenta')) * 3)); t1.textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); });
  /* p2: vestíbulo, rehenes, guardia escondido */
  const b2 = pscene('p2'); bank(b2); const J = man(b2, '#B6FF3B', true); J.setAttribute('transform', 'translate(200 710)');
  const gd = man(mk('g', { transform: 'translate(500 710)' }, b2), '#3BE8FF'); tl.to(gd, { rotate: 90, duration: .3, transformOrigin: '60px 150px' }, W('noquea') - .1);
  const H = Array.from({ length: 7 }, (_, k) => { const h = kneel(b2, ['#e8dcc0', '#c9a46a', '#d8c8e8', '#f0b0a0'][k % 4]); return { h, x0: 700 + (k % 4) * 260 + (k > 3 ? 120 : 0), y: 740 + (k > 3 ? 10 : 0) }; });
  const tH = W('reúne') - .2; gm.onFrame($('p2'), (l, i) => H.forEach((o, k) => { const q = gm.clamp((i.time - tH - k * .08) / 1.2); o.h.setAttribute('transform', `translate(${o.x0 + (820 + (k % 4) * 135 - o.x0) * q} ${o.y})`); }));
  const hg = man(mk('g', { transform: 'translate(1700 710) scale(-1 1)' }, b2), '#ff4fa3', true); hg.setAttribute('opacity', 0); tl.to(hg, { opacity: 1, duration: .2 }, W('escondido') - .2);
  const ex = PX.label(b2, '!', 1640, 680, 140, '#ff4fa3'); tl.from(ex, { opacity: 0, duration: .1 }, W('arma') - .2);
  /* p3: Lucía y Lex (gameplay del ascensor) */
  const b3 = pscene('p3'); const pan = mk('g', {}, b3); mk('rect', { x: 1240, y: 200, width: 520, height: 360, rx: 24, fill: 'rgb(18 11 36 / .9)', stroke: '#3BE8FF', 'stroke-width': 6 }, pan); PX.label(pan, 'SEGURIDAD', 1500, 300, 70);
  const st = PX.label(pan, 'ON', 1500, 470, 150, '#ff4fa3'); tl.from(pan, { opacity: 0, x: 60, duration: .3 }, W('seguridad') - .4); tl.to(st, { opacity: 0, duration: .1 }, W('seguridad') + .4);
  const off = PX.label(pan, 'OFF', 1500, 470, 150, '#B6FF3B'); off.setAttribute('opacity', 0); tl.to(off, { opacity: 1, duration: .1 }, W('seguridad') + .45);
  /* p4: tiroteo (gameplay de combate + capa pixelada con impactos y algo de sangre) */
  const b4 = pscene('p4'); const J4 = man(b4, '#B6FF3B', true, 30); J4.setAttribute('transform', 'translate(160 710)'); const fJ = flash(b4, 400, 790);
  const G4 = [1000, 1300, 1600].map((x, k) => { const g = man(mk('g', { transform: `translate(${x} 710) scale(-1 1)` }, b4), '#3BE8FF', true, 30); return { g, x, bl: blood(b4, x - 160, 845), tr: mk('line', { x1: 420, y1: 790, x2: x - 150, y2: 780, stroke: '#fff6a0', 'stroke-width': 6, opacity: 0 }, b4) }; });
  const tF = W('tiros') - .1; G4.forEach((o, k) => { const at = tF + .5 + k * .7; tl.to(fJ, { opacity: 1, duration: .04 }, at).to(fJ, { opacity: 0, duration: .08 }, at + .06).to(o.tr, { opacity: 1, duration: .03 }, at).to(o.tr, { opacity: 0, duration: .1 }, at + .1)
    .to(o.g, { rotate: -90, y: 70, duration: .25, transformOrigin: '50% 100%' }, at + .08).to(o.bl, { opacity: 1, duration: .15 }, at + .15); });
  const term = mk('g', {}, b4); mk('rect', { x: 1600, y: 160, width: 200, height: 160, fill: '#5a5470' }, term); tl.to(term, { opacity: 0, duration: .2 }, W('revienta') + .1); const bm = mk('circle', { cx: 1700, cy: 240, r: 10, fill: '#ffb030', opacity: 0 }, b4);
  tl.to(bm, { attr: { r: 180 }, opacity: 1, duration: .2 }, W('revienta')).to(bm, { opacity: 0, duration: .5 }, W('revienta') + .2);
  /* p5: la cámara acorazada: taladro, cable y 10 fajos */
  const b5 = pscene('p5'); mk('circle', { cx: 520, cy: 540, r: 330, fill: '#4a4f5a', stroke: '#8a8f9a', 'stroke-width': 24 }, b5); const wh = mk('g', {}, b5); for (let k = 0; k < 6; k++) mk('rect', { x: 510, y: 300, width: 20, height: 240, fill: '#8a8f9a', transform: `rotate(${k * 60} 520 540)` }, wh);
  gm.onFrame($('p5'), (l, i) => wh.setAttribute('transform', `rotate(${(i.time - S.p5) * 90} 520 540)`)); const cash = []; for (let k = 0; k < 10; k++) cash.push(PX.sprite(b5, 1020 + (k % 5) * 160, 330 + Math.floor(k / 5) * 160, 16, ['XXXXXXX', 'XkXXXkX', 'XXXXXXX'], '#5bd08a'));
  const cn = PX.label(b5, '0 / 10', 1400, 820, 120, '#B6FF3B'); const tD = W('diez') - .2; gm.onFrame($('p5'), (l, i) => { const n = Math.min(10, Math.max(0, Math.floor((i.time - tD) / .35))); cn.textContent = n + ' / 10'; cash.forEach((c, k) => c.setAttribute('opacity', k < n ? .2 : 1)); });
  /* p6: final perfecto */
  const b6 = pscene('p6'); mk('rect', { y: 860, width: 1920, height: 220, fill: '#2a2a30' }, b6); const trk = PX.sprite(b6, 0, 0, 16, ['XXXXXXXXXXX.....', 'XXXXXXXXXXXXXX..', 'XXXXXXXXXXXXXXXX', 'XXXXXXXXXXXXXXXX', '.kk.......kk.kk.'], '#e8eef4'); trk.querySelectorAll('rect').forEach(r => { r.setAttribute('x', r.getAttribute('x') * 30 / 16); r.setAttribute('y', r.getAttribute('y') * 30 / 16); r.setAttribute('width', 31); r.setAttribute('height', 31); });
  gm.onFrame($('p6'), (l, i) => trk.setAttribute('transform', `translate(${200 + (i.time - S.p6) * 260} 700)`)); const ok = PX.label(b6, 'NICOLE SOBREVIVE ✓', 960, 300, 100, '#B6FF3B'); tl.from(ok, { opacity: 0, y: 30, duration: .3 }, W('sobrevive') - .3);
  /* p7: SWAT, aturdidoras y persecución (gameplay de autopista) */
  const b7 = pscene('p7'); const fb = mk('rect', { width: 1920, height: 1080, fill: '#fff', opacity: 0 }, b7); tl.to(fb, { opacity: .9, duration: .05 }, W('granadas') - .1).to(fb, { opacity: 0, duration: .8 }, W('granadas'));
  const bus = PX.sprite(b7, 0, 0, 26, ['XXXXXXXXXXXXXXXXXX', 'XwwXwwXwwXwwXwwXXX', 'XXXXXXXXXXXXXXXXXX', '.kk..........kk...'], '#FFB030'); const pol = [0, 1].map(k => PX.sprite(b7, 0, 0, 22, ['...kXk......', '.XXXXXXXX...', 'XXXXXXXXXXXX', '.kk......kk.'], '#e8eef4'));
  gm.onFrame($('p7'), (l, i) => { const t = i.time - S.p7; bus.setAttribute('transform', `translate(${1000 + Math.sin(t * 2) * 30} 720)`); pol.forEach((p, k) => p.setAttribute('transform', `translate(${560 - k * 320 + Math.sin(t * 3 + k) * 40} ${770 + k * 20})`)); });
''', 'tú', '¿TÚ CONSEGUISTE EL<br><span style="color:#B6FF3B">FINAL PERFECTO</span>?',
 [[0, 'arriba', 'tension_up'], ['arriba', 'logras', 'battle'], ['logras', 'tú', 'tension'], ['tú', 99, 'end']], tail=1.0, hits=['torres', 'noquea', 'revienta', 'granadas'], theme=THEME, card=False)
h = open(D + 'video.html').read(); used = []
for sid, c in CLIP.items():
    if os.path.exists(R + 'pixeldato/clips/gta-vi/' + c + '.mp4'):
        used.append(sid); h = re.sub(rf'(<section class="scene" id="{sid}"[^>]*>)', rf'\1<video src="clips/{c}.mp4" muted style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></video><div style="position:absolute;inset:0;background:linear-gradient(rgb(18 11 36 / .88), rgb(18 11 36 / .2) 32%, rgb(18 11 36 / .2) 58%, rgb(18 11 36 / .9) 74%)"></div>', h)
h = h.replace('<div id="frame"></div>', '<div id="frame"></div><div style="position:absolute;right:40px;top:1190px;z-index:7;font:400 44px Bebas Neue;letter-spacing:.08em;color:#fff;opacity:.85">PIXEL<span style="color:#B6FF3B">DATO</span></div><div style="position:absolute;left:40px;top:1190px;z-index:7;font:700 26px Inter;color:#c9c2e8;opacity:.8">⚠ Spoilers · gameplay oficial de Rockstar</div>')
h = h.replace('  /* subtítulos verticales', "  { const z = mk('svg', { viewBox: '0 0 1080 1920', width: 1080, height: 1920, style: 'position:absolute;inset:0' }, pr); MARK(z, 540, 860, 420); tl.from(z, { opacity: 0, scale: .6, duration: .5, ease: 'back.out(1.8)', transformOrigin: '540px 860px' }, S.promo + .2); }\n  /* subtítulos verticales", 1)
open(D + 'video.html', 'w').write(h); print('gameplay en:', used)
