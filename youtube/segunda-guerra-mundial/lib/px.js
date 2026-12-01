/* PIXELDATO · piezas pixeladas para vídeos de videojuegos (espacio 1920×1080). Paleta: #120B24, #B6FF3B, #3BE8FF, #ff4fa3. */
(function () {
const mk = CM.mk, PX = window.PX = {}; let UID = 0;
PX.C = { bg: '#120B24', bg2: '#2a1a52', lime: '#B6FF3B', cyan: '#3BE8FF', pink: '#ff4fa3', white: '#fff' };
PX.BG = 'radial-gradient(1200px 900px at 50% 45%, #2a1a52, #120B24 75%)';
PX.label = (s, txt, x, y, size = 80, fill = '#fff', anchor = 'middle') => { const t = mk('text', { x, y, 'text-anchor': anchor, 'font-family': 'Bebas Neue', 'font-size': size, fill, stroke: 'rgb(10 5 20 / .7)', 'stroke-width': size / 9, 'paint-order': 'stroke', 'letter-spacing': '2' }, s); t.innerHTML = txt; return t; };
/* pixel sprite from rows of 'X' */
PX.sprite = (s, x, y, u, rows, fill, op = 1) => { const g = mk('g', { transform: `translate(${x} ${y})`, opacity: op }, s); rows.forEach((r, j) => [...r].forEach((c, i) => c !== '.' && mk('rect', { x: i * u, y: j * u, width: u + 1, height: u + 1, fill: c === 'X' ? fill : c === 'w' ? '#fff' : c === 'k' ? '#120B24' : fill }, g))); return g; };
/* neon city at sunset (generic, original) */
PX.city = function (s, { night = false } = {}) {
  const lg = mk('linearGradient', { id: 'pxs' + (++UID), x1: 0, y1: 0, x2: 0, y2: 1 }, s); (night ? [['0', '#0a0618'], ['1', '#2a1a52']] : [['0', '#2a0f4a'], ['.55', '#e0407a'], ['1', '#ffb070']]).forEach(([o, c]) => mk('stop', { offset: o, 'stop-color': c }, lg));
  mk('rect', { width: 1920, height: 1080, fill: `url(#${lg.id})` }, s);
  if (!night) { mk('circle', { cx: 960, cy: 700, r: 230, fill: '#ffd070', opacity: .9 }, s); for (let k = 0; k < 6; k++) mk('rect', { x: 700, y: 640 + k * 26, width: 520, height: 8 + k, fill: '#e0407a' }, s); }
  const city = mk('g', {}, s); for (let k = 0; k < 16; k++) { const w = 90 + (k * 37) % 70, h = 220 + (k * 71) % 330, x = k * 122 - 20, b = mk('g', {}, city); mk('rect', { x, y: 900 - h, width: w, height: h, fill: '#140a2a' }, b);
    for (let r = 0; r < Math.floor(h / 40); r++) for (let c = 0; c < Math.floor(w / 30); c++) if ((r * 7 + c * 3 + k) % 4 === 0) mk('rect', { x: x + 10 + c * 30, y: 900 - h + 16 + r * 40, width: 12, height: 16, fill: (r + c) % 3 ? '#3BE8FF' : '#ff4fa3', opacity: .7 }, b); }
  [150, 420, 1520, 1800].forEach((x, i) => { const p = mk('g', { transform: `translate(${x} 900) scale(${.9 + (i % 2) * .3})` }, s); mk('path', { d: 'M-6 0 Q-14 -160 6 -330 L16 -326 Q0 -160 8 0Z', fill: '#0a0618' }, p);
    for (let k = 0; k < 7; k++) mk('path', { d: `M10 -330 q${(k - 3) * 50} -60 ${(k - 3) * 100} 14`, stroke: '#0a0618', 'stroke-width': 22, fill: 'none', 'stroke-linecap': 'round' }, p); });
  mk('rect', { y: 900, width: 1920, height: 180, fill: '#0a0618' }, s); const road = mk('g', {}, s); for (let k = 0; k < 12; k++) mk('rect', { x: k * 200, y: 980, width: 110, height: 12, fill: '#B6FF3B', opacity: .6 }, road);
  return { road, anim: t => road.setAttribute('transform', `translate(${-(t * 400) % 200} 0)`) };
};
/* panel with a big counting number */
PX.counter = function (s, x, y, size, fmt) { const t = PX.label(s, '', x, y, size, PX.C.lime); return { t, set: v => t.textContent = fmt(v) }; };
PX.num = v => Math.round(v).toLocaleString('es-ES');
/* bar comparison */
PX.bars = function (s, items, { x0 = 260, y0 = 900, w = 260, gap = 220, h = 700 } = {}) { const max = Math.max(...items.map(i => i.v)); return items.map((it, k) => { const x = x0 + k * (w + gap);
  const bg = mk('rect', { x, y: y0 - h, width: w, height: h, fill: 'rgb(255 255 255 / .06)' }, s); const b = mk('rect', { x, y: y0, width: w, height: 0, fill: it.c }, s); const lb = PX.label(s, it.name, x + w / 2, y0 + 80, 70); const vl = PX.label(s, it.label, x + w / 2, y0 - h * it.v / max - 30, 90, it.c);
  return { b, vl, grow: (tl, at, d = .8) => tl.to(b, { attr: { y: y0 - h * it.v / max, height: h * it.v / max }, duration: d, ease: 'power2.out' }, at).from(vl, { opacity: 0, duration: .3 }, at + d * .7) }; }); };
/* play button panel (a video) */
PX.player = function (s, x, y, w, h) { const g = mk('g', {}, s); mk('rect', { x, y, width: w, height: h, rx: 30, fill: 'rgb(10 6 24 / .35)', stroke: '#3BE8FF', 'stroke-width': 8 }, g);
  mk('rect', { x: x + w / 2 - 110, y: y + h / 2 - 76, width: 220, height: 152, rx: 40, fill: '#ff4fa3' }, g); mk('path', { d: `M${x + w / 2 - 30} ${y + h / 2 - 45} L${x + w / 2 + 50} ${y + h / 2} L${x + w / 2 - 30} ${y + h / 2 + 45}Z`, fill: '#fff' }, g);
  const bar = mk('rect', { x: x + 40, y: y + h - 50, width: 0, height: 14, rx: 7, fill: '#ff4fa3' }, g); mk('rect', { x: x + 40, y: y + h - 50, width: w - 80, height: 14, rx: 7, fill: 'rgb(255 255 255 / .2)' }, g); g.append(bar); return { g, bar, w }; };
/* calendar card */
PX.cal = function (s, x, y, top, big, ok) { const g = mk('g', {}, s); mk('rect', { x: x - 200, y, width: 400, height: 380, rx: 24, fill: '#f4efe2' }, g); mk('rect', { x: x - 200, y, width: 400, height: 100, rx: 24, fill: ok ? '#3bbf6a' : '#ff4fa3' }, g);
  PX.label(g, top, x, y + 78, 64, '#fff'); const b = mk('text', { x, y: y + 290, 'text-anchor': 'middle', 'font-family': 'Bebas Neue', 'font-size': 130, fill: '#1a1030' }, g); b.textContent = big;
  const mark = ok ? mk('path', { d: `M${x - 120} ${y + 220} L${x - 30} ${y + 310} L${x + 140} ${y + 130}`, stroke: '#3bbf6a', 'stroke-width': 34, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, g)
    : mk('path', { d: `M${x - 150} ${y + 130} L${x + 150} ${y + 360} M${x + 150} ${y + 130} L${x - 150} ${y + 360}`, stroke: '#ff4fa3', 'stroke-width': 30, 'stroke-linecap': 'round' }, g); return { g, mark }; };
/* schematic map of a peninsula state (drawn by the channel, not the game's map) with pins */
PX.peninsula = function (s) { mk('rect', { width: 1920, height: 1080, fill: '#0d3b66' }, s); const grid = mk('g', { opacity: .12 }, s); for (let i = 0; i < 1920; i += 80) mk('line', { x1: i, x2: i, y1: 0, y2: 1080, stroke: '#fff', 'stroke-width': 2 }, grid); for (let j = 0; j < 1080; j += 80) mk('line', { x1: 0, x2: 1920, y1: j, y2: j, stroke: '#fff', 'stroke-width': 2 }, grid);
  const land = mk('path', { d: 'M260 120 L1500 120 L1560 200 L1420 230 L1380 330 L1440 520 L1460 700 L1400 860 L1300 930 L1220 900 L1180 800 L1060 700 L980 560 L900 460 L860 360 L760 300 L620 280 L480 300 L360 250 L260 200Z', fill: '#3a7a4a', stroke: '#B6FF3B', 'stroke-width': 8, 'stroke-linejoin': 'round' }, s);
  const sw = mk('path', { d: 'M1040 600 Q1180 560 1300 640 Q1340 760 1260 840 Q1160 820 1100 720Z', fill: '#2f6a5a', opacity: .9 }, s); const keys = mk('g', {}, s); [[1180, 980, 40], [1080, 1010, 30], [980, 1030, 26], [880, 1045, 22], [790, 1055, 18]].forEach(([x, y, r]) => mk('ellipse', { cx: x, cy: y, rx: r, ry: r * .5, fill: '#3a7a4a', stroke: '#B6FF3B', 'stroke-width': 5 }, keys));
  const pin = (x, y, txt, dx = 0, dy = -50, col = '#ff4fa3') => { const g = mk('g', {}, s); mk('path', { d: `M${x} ${y} l-22 -40 a30 30 0 1 1 44 0z`, fill: col, stroke: '#120B24', 'stroke-width': 5 }, g); mk('circle', { cx: x, cy: y - 58, r: 10, fill: '#fff' }, g); const l = PX.label(g, txt, x + dx, y + dy - 60, 62); return g; };
  return { land, pin };
};
})();
