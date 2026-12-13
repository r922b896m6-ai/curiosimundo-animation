/* ANIME · estilo propio de anime de boxeo (alto contraste, siluetas con luz de borde, acentos rojos, líneas de velocidad,
   tramas de puntos, fotogramas de impacto). Dibujo en SVG 1920×1080. Personajes originales de «De la calle al ring». */
(function () {
const NS = 'http://www.w3.org/2000/svg';
const mk = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); p && p.append(e); return e; };
const AN = window.AN = { mk }; let UID = 0; const uid = p => p + (++UID);
let seed = 3; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }; AN.seed = s => { seed = s; };
AN.C = { ink: '#0b0a0f', paper: '#f2efe6', red: '#d8202a', red2: '#ff3a3a', blue: '#7fd6ff', gold: '#ffcf5a', skin: '#c98d62', skinD: '#8f5a3a', skin2: '#e0ae86', skin2D: '#a8724c' };
AN.svg = function (sec, bg) { if (bg) sec.style.background = bg; const s = mk('svg', { viewBox: '0 0 1920 1080', width: 1920, height: 1080, style: 'position:absolute;inset:0' }, sec); AN.defs(s); return s; };
AN.defs = function (s) { const d = mk('defs', {}, s);
  d.innerHTML = `<pattern id="anHT" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="7" cy="7" r="3.2" fill="#000"/></pattern>
  <pattern id="anHTw" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="6" cy="6" r="2.4" fill="#fff"/></pattern>
  <radialGradient id="anGlowR"><stop offset="0" stop-color="#ff3a3a" stop-opacity=".9"/><stop offset="1" stop-color="#ff3a3a" stop-opacity="0"/></radialGradient>
  <radialGradient id="anGlowB"><stop offset="0" stop-color="#7fd6ff" stop-opacity=".9"/><stop offset="1" stop-color="#7fd6ff" stop-opacity="0"/></radialGradient>
  <radialGradient id="anGlowW"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
  <filter id="anRough"><feTurbulence baseFrequency=".03" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="6"/></filter>`; return d; };
const lin = (s, x1, y1, x2, y2, st, w, o = 1) => mk('line', { x1, y1, x2, y2, stroke: st, 'stroke-width': w, opacity: o, 'stroke-linecap': 'round' }, s);
/* líneas de velocidad radiales (parpadean) */
AN.radial = function (s, cx = 960, cy = 540, { n = 90, color = '#fff', inner = 260, outer = 1300, w = [2, 9], op = .85 } = {}) { const g = mk('g', { opacity: op }, s);
  const L = Array.from({ length: n }, () => mk('path', { fill: color }, g));
  const upd = t => { const fr = Math.floor(t * 12); AN.seed(1000 + fr); L.forEach((p, i) => { const a = rnd() * Math.PI * 2, r0 = inner + rnd() * 220, ww = (w[0] + rnd() * (w[1] - w[0])) / 600;
    const x0 = cx + Math.cos(a) * r0, y0 = cy + Math.sin(a) * r0, x1 = cx + Math.cos(a - ww) * outer, y1 = cy + Math.sin(a - ww) * outer, x2 = cx + Math.cos(a + ww) * outer, y2 = cy + Math.sin(a + ww) * outer;
    p.setAttribute('d', `M${x0} ${y0} L${x1} ${y1} L${x2} ${y2}Z`); p.setAttribute('opacity', .4 + rnd() * .6); }); };
  upd(0); return { g, upd }; };
/* líneas paralelas de movimiento */
AN.parallel = function (s, { angle = 0, color = '#fff', n = 40, op = .6, speed = 2600 } = {}) { const g = mk('g', { opacity: op, transform: `rotate(${angle} 960 540)` }, s);
  AN.seed(77); const L = Array.from({ length: n }, () => ({ el: mk('rect', { height: 2 + rnd() * 6, fill: color }, g), y: -300 + rnd() * 1680, len: 200 + rnd() * 700, ph: rnd() }));
  return { g, upd: t => L.forEach(l => { const x = ((t * speed / 2400 + l.ph) % 1) * 3400 - 900; l.el.setAttribute('x', x); l.el.setAttribute('y', l.y); l.el.setAttribute('width', l.len); }) }; };
AN.halftone = (s, x, y, w, h, op = .35, white = false) => mk('rect', { x, y, width: w, height: h, fill: `url(#${white ? 'anHTw' : 'anHT'})`, opacity: op }, s);
AN.splat = function (s, x, y, sc = 1, col = AN.C.red, sd = 5) { AN.seed(sd); const g = mk('g', { transform: `translate(${x} ${y}) scale(${sc})` }, s);
  for (let i = 0; i < 9; i++) { const a = rnd() * 6.28, r = 30 + rnd() * 120; mk('circle', { cx: Math.cos(a) * r, cy: Math.sin(a) * r, r: 6 + rnd() * 26, fill: col }, g); }
  for (let i = 0; i < 7; i++) { const a = rnd() * 6.28, r = 60 + rnd() * 200; mk('path', { d: `M0 0 L${Math.cos(a - .04) * r} ${Math.sin(a - .04) * r} L${Math.cos(a) * (r + 40)} ${Math.sin(a) * (r + 40)} L${Math.cos(a + .04) * r} ${Math.sin(a + .04) * r}Z`, fill: col }, g); }
  mk('circle', { r: 60, fill: col }, g); return g; };
/* onomatopeya de manga */
AN.sfx = function (s, txt, x, y, size = 220, rot = -8, fill = '#fff', stroke = '#0b0a0f') { const g = mk('g', { transform: `translate(${x} ${y}) rotate(${rot}) skewX(-12)` }, s);
  const t1 = mk('text', { 'text-anchor': 'middle', 'font-family': 'Bebas Neue', 'font-size': size, fill: stroke, stroke, 'stroke-width': size * .16, 'stroke-linejoin': 'round' }, g); t1.textContent = txt;
  const t2 = mk('text', { 'text-anchor': 'middle', 'font-family': 'Bebas Neue', 'font-size': size, fill }, g); t2.textContent = txt; return g; };
/* ======================== CARAS (busto frontal) ======================== */
const STY = {
  diego: { skin: '#c48a5e', skinD: '#8a5634', hair: '#16110e', iris: '#6a3a1a', shirt: '#2a2a30', bare: true },
  rayo: { skin: '#e2b48c', skinD: '#a8784e', hair: '#f4f4f0', iris: '#3a9ad8', shirt: '#1a3a7a', bare: true },
  chuy: { skin: '#b07850', skinD: '#7a4a2a', hair: '#bdbdb8', iris: '#3a2a1a', shirt: '#3a3d48' },
  rosa: { skin: '#c08a62', skinD: '#8a5a3a', hair: '#1a1210', iris: '#5a3a20', shirt: '#7a3a5a' },
  toño: { skin: '#9a6440', skinD: '#6a3e22', hair: '#0e0b09', iris: '#3a2210', shirt: '#d88a2a' },
  morro: { skin: '#c99060', skinD: '#8f5c38', hair: '#1a1410', iris: '#4a2a12', shirt: '#2a6a4a' },
  papa: { skin: '#b9845a', skinD: '#82543a', hair: '#1a1410', iris: '#3a2410', shirt: '#5a4a3a', bare: true } };
AN.STY = STY;
AN.face = function (s, who, x, y, sc = 1, { expr = 'calm', rim = null, look = 0, flip = false } = {}) { const S = STY[who];
  const W = mk('g', { transform: `translate(${x} ${y}) scale(${flip ? -sc : sc} ${sc})` }, s), g = mk('g', {}, W);
  /* hombros/torso */
  const torso = mk('path', { d: 'M-215 420 Q-205 250 -100 205 L-58 178 L58 178 L100 205 Q205 250 215 420Z', fill: S.bare ? S.skin : S.shirt }, g);
  if (S.bare) { mk('path', { d: 'M-90 260 Q-40 290 0 262 Q40 290 90 260', stroke: S.skinD, 'stroke-width': 7, fill: 'none' }, g); mk('path', { d: 'M0 262 L0 420', stroke: S.skinD, 'stroke-width': 5 }, g); mk('path', { d: 'M110 200 Q250 240 260 420 L150 420 Q170 280 110 200Z', fill: S.skinD, opacity: .7 }, g); }
  else { mk('path', { d: 'M-60 175 L0 250 L60 175', stroke: '#0008', 'stroke-width': 8, fill: 'none' }, g); mk('path', { d: 'M110 200 Q250 240 260 420 L150 420 Q170 280 110 200Z', fill: '#000', opacity: .3 }, g); }
  mk('path', { d: 'M-48 110 L-46 200 L46 200 L48 110Z', fill: S.skin }, g); mk('path', { d: 'M10 110 L48 110 L46 200 L20 200Z', fill: S.skinD, opacity: .8 }, g);
  /* cara */
  const fp = 'M-100 -70 C-104 30 -70 110 0 150 C70 110 104 30 100 -70 C90 -170 -90 -170 -100 -70Z';
  const clip = mk('clipPath', { id: uid('anF') }, g); mk('path', { d: fp }, clip);
  mk('path', { d: fp, fill: S.skin, stroke: AN.C.ink, 'stroke-width': 6 }, g);
  const sh = mk('g', { 'clip-path': `url(#${clip.id})` }, g); mk('path', { d: 'M30 -200 Q80 0 20 170 L200 170 L200 -200Z', fill: S.skinD, opacity: .75 }, sh);
  mk('path', { d: 'M-104 -10 Q-126 0 -116 40 Q-108 60 -96 54', fill: S.skin, stroke: AN.C.ink, 'stroke-width': 5 }, g); mk('path', { d: 'M104 -10 Q126 0 116 40 Q108 60 96 54', fill: S.skinD, stroke: AN.C.ink, 'stroke-width': 5 }, g);
  /* ojos */
  const eyes = mk('g', {}, g), ang = { calm: 0, grit: 14, smirk: 6, shock: -8, pain: 18, sad: -16, rage: 22 }[expr] || 0;
  [-1, 1].forEach(k => { const e = mk('g', { transform: `translate(${k * 44 + look * 6} 8)` }, eyes);
    if (who === 'chuy') { mk('path', { d: 'M-36 -14 L36 -14 L32 12 Q0 22 -32 12Z', fill: '#111', stroke: '#000', 'stroke-width': 4 }, e); mk('path', { d: 'M-24 -8 L-6 -8', stroke: '#fff', 'stroke-width': 4, opacity: .7 }, e); return; }
    mk('path', { d: `M-32 ${expr === 'shock' ? -6 : 0} Q0 ${-22 - (expr === 'shock' ? 10 : 0)} 32 -4 Q0 14 -32 0Z`, fill: '#fff' }, e);
    const ir = mk('g', { transform: `translate(${look * 8} -3)` }, e); mk('circle', { r: expr === 'shock' ? 9 : 14, fill: S.iris }, ir); mk('circle', { r: expr === 'shock' ? 4 : 7, fill: '#050505' }, ir); mk('circle', { cx: -5, cy: -6, r: 4, fill: '#fff' }, ir);
    mk('path', { d: `M${-36} ${2 + k * ang * .25} Q0 ${-26 + Math.abs(ang) * .3} 36 ${-6 - k * ang * .25}`, stroke: AN.C.ink, 'stroke-width': 8, fill: 'none', 'stroke-linecap': 'round', transform: `rotate(${k * -ang * .6})` }, e);
    mk('path', { d: `M${-38} ${-38 + k * ang} Q0 ${-50} 40 ${-40 - k * ang * 1.4}`, stroke: who === 'rayo' ? '#d8d8d0' : AN.C.ink, 'stroke-width': 13, fill: 'none', 'stroke-linecap': 'round', transform: k > 0 ? '' : 'scale(-1 1)' }, e);
    if (rim) mk('circle', { r: 30, fill: `url(#${rim === 'red' ? 'anGlowR' : 'anGlowB'})`, opacity: .0, class: 'eyeglow' }, e); });
  mk('path', { d: `M${6 + look * 6} 30 L${14 + look * 6} 62 L${0 + look * 6} 66`, stroke: S.skinD, 'stroke-width': 5, fill: 'none', 'stroke-linecap': 'round' }, g);
  /* boca */
  const mouth = mk('g', { transform: `translate(${look * 5} 100)` }, g), mClosed = mk('g', {}, mouth), mOpen = mk('g', { opacity: 0 }, mouth);
  const md = { calm: 'M-26 0 Q0 6 26 0', smirk: 'M-24 4 Q8 6 30 -10', sad: 'M-24 6 Q0 -6 24 6', grit: null, pain: null, rage: null, shock: null }[expr];
  if (md) mk('path', { d: md, stroke: AN.C.ink, 'stroke-width': 6, fill: 'none', 'stroke-linecap': 'round' }, mClosed);
  else { mk('rect', { x: -40, y: -14, width: 80, height: 28, rx: 8, fill: '#fff', stroke: AN.C.ink, 'stroke-width': 6 }, mClosed); for (let i = -2; i <= 2; i++) mk('line', { x1: i * 15, y1: -14, x2: i * 15, y2: 14, stroke: AN.C.ink, 'stroke-width': 3 }, mClosed); mk('line', { x1: -40, y1: 0, x2: 40, y2: 0, stroke: AN.C.ink, 'stroke-width': 3 }, mClosed); }
  mk('path', { d: 'M-30 -8 Q0 -14 30 -8 Q24 30 0 34 Q-24 30 -30 -8Z', fill: '#3a0a0a', stroke: AN.C.ink, 'stroke-width': 6 }, mOpen); mk('path', { d: 'M-22 -8 Q0 -12 22 -8 L20 2 L-20 2Z', fill: '#fff' }, mOpen);
  if (who === 'chuy') { mk('path', { d: 'M-62 -2 Q-30 -20 0 -8 Q30 -20 62 -2 Q40 14 0 4 Q-40 14 -62 -2Z', fill: '#d8d8d2', stroke: AN.C.ink, 'stroke-width': 4 }, mouth); mk('line', { x1: 24, y1: 8, x2: 80, y2: 22, stroke: '#c9a46a', 'stroke-width': 5 }, mouth); }
  /* pelo */
  const hair = mk('g', {}, g), H = S.hair;
  const P = d => mk('path', { d, fill: H, stroke: AN.C.ink, 'stroke-width': 6, 'stroke-linejoin': 'round' }, hair);
  if (who === 'diego') { P('M-118 -30 L-130 -110 L-100 -90 L-112 -180 L-60 -140 L-50 -220 L-10 -160 L30 -230 L50 -150 L110 -200 L96 -120 L140 -120 L110 -60 L120 -10 L80 -70 L60 -40 L40 -90 L10 -50 L-10 -100 L-40 -40 L-60 -90 L-80 -30 L-96 -70Z'); mk('rect', { x: -112, y: -80, width: 224, height: 22, fill: AN.C.red, transform: 'rotate(-4)' }, hair); }
  if (who === 'rayo') P('M-120 -10 L-150 -120 L-100 -100 L-130 -210 L-50 -150 L-40 -250 L10 -170 L60 -260 L70 -160 L150 -210 L110 -110 L160 -80 L110 -50 L118 10 L80 -60 L50 -10 L40 -80 L0 -20 L-20 -90 L-50 -20 L-70 -80 L-100 -10Z');
  if (who === 'chuy') { P('M-104 -60 Q-104 -130 0 -136 Q104 -130 104 -60 L92 -40 Q60 -80 0 -82 Q-60 -80 -92 -40Z'); mk('path', { d: 'M-120 -80 Q0 -170 120 -80 L128 -60 L-128 -60Z', fill: '#2a2a2e', stroke: AN.C.ink, 'stroke-width': 6 }, hair); mk('path', { d: 'M-128 -62 L150 -62 L130 -40 L-110 -48Z', fill: '#1c1c20', stroke: AN.C.ink, 'stroke-width': 5 }, hair); }
  if (who === 'rosa') { P('M-110 60 Q-130 -60 -80 -130 Q0 -175 80 -130 Q130 -60 110 60 L90 0 Q80 -80 0 -96 Q-80 -80 -90 0Z'); P('M-110 60 Q-120 200 -150 260 L-90 230 Q-110 140 -96 60Z'); }
  if (who === 'toño') P('M-100 -60 Q-100 -140 0 -146 Q100 -140 100 -60 L86 -70 Q60 -110 0 -112 Q-60 -110 -86 -70Z');
  if (who === 'morro') { P('M-100 -60 Q-100 -130 0 -136 Q100 -130 100 -60Z'); mk('path', { d: 'M-108 -70 Q0 -160 108 -70 L100 -50 L-100 -50Z', fill: '#2a6a4a', stroke: AN.C.ink, 'stroke-width': 6 }, hair); mk('path', { d: 'M-100 -60 L-170 -56 L-150 -40 L-96 -46Z', fill: '#1e4e36', stroke: AN.C.ink, 'stroke-width': 5 }, hair); }
  if (who === 'papa') P('M-104 -50 Q-100 -140 0 -148 Q100 -140 104 -50 L80 -90 L40 -70 L0 -100 L-40 -70 L-80 -90Z');
  /* luz de borde */
  if (rim) mk('path', { d: fp, fill: 'none', stroke: rim === 'red' ? AN.C.red2 : AN.C.blue, 'stroke-width': 7, opacity: .9, transform: 'translate(-5 -3)', 'clip-path': '' }, g);
  /* sudor y moretón según expresión */
  const sweat = mk('g', { opacity: expr === 'pain' || expr === 'grit' || expr === 'rage' ? 1 : 0 }, g); [[-120, -40], [118, 10], [-90, 70]].forEach(([a, b]) => mk('path', { d: `M${a} ${b} q8 18 0 26 q-8 -8 0 -26z`, fill: '#bfe8ff', stroke: AN.C.ink, 'stroke-width': 3 }, sweat));
  return { W, g, mOpen, mClosed, eyes, talk: on => { mOpen.setAttribute('opacity', on ? 1 : 0); mClosed.setAttribute('opacity', on ? 0 : 1); } };
};
/* ojo en primerísimo plano */
AN.eyeCU = function (s, x, y, sc = 1, { iris = '#6a3a1a', glow = 'red', angry = true } = {}) { const g = mk('g', { transform: `translate(${x} ${y}) scale(${sc})` }, s);
  mk('rect', { x: -900, y: -300, width: 1800, height: 600, fill: AN.C.skin }, g); mk('path', { d: 'M-900 120 Q0 200 900 60 L900 300 L-900 300Z', fill: AN.C.skinD, opacity: .7 }, g);
  mk('path', { d: 'M-560 30 Q-40 -300 560 -40 Q40 230 -560 30Z', fill: '#fff', stroke: AN.C.ink, 'stroke-width': 26 }, g);
  const ir = mk('g', {}, g); mk('circle', { r: 190, fill: iris }, ir); mk('circle', { r: 150, fill: 'none', stroke: '#000', 'stroke-width': 12, opacity: .3 }, ir); mk('circle', { r: 92, fill: '#050505' }, ir); mk('circle', { cx: -70, cy: -80, r: 46, fill: '#fff' }, ir); mk('circle', { cx: 60, cy: 50, r: 18, fill: '#fff', opacity: .7 }, ir);
  const gl = mk('circle', { r: 420, fill: `url(#${glow === 'red' ? 'anGlowR' : 'anGlowB'})`, opacity: 0 }, g);
  mk('path', { d: 'M-600 40 Q-60 -330 600 -50', stroke: AN.C.ink, 'stroke-width': 60, fill: 'none', 'stroke-linecap': 'round' }, g);
  mk('path', { d: `M-640 ${angry ? -260 : -330} Q0 ${angry ? -420 : -470} 640 ${angry ? -360 : -330}`, stroke: AN.C.ink, 'stroke-width': 90, fill: 'none', 'stroke-linecap': 'round' }, g); return { g, ir, gl }; };
/* puño que viene hacia la cámara */
AN.fistCU = function (s, x, y, sc = 1, col = AN.C.red) { const g = mk('g', { transform: `translate(${x} ${y}) scale(${sc})` }, s);
  mk('path', { d: 'M-160 260 L-120 600 L120 600 L160 260Z', fill: '#e8e2d2', stroke: AN.C.ink, 'stroke-width': 10 }, g); for (let i = 0; i < 4; i++) mk('line', { x1: -150, y1: 300 + i * 70, x2: 150, y2: 330 + i * 70, stroke: '#b8b2a2', 'stroke-width': 8 }, g);
  mk('ellipse', { rx: 300, ry: 280, fill: col, stroke: AN.C.ink, 'stroke-width': 14 }, g); mk('path', { d: 'M-220 -60 Q-200 -200 -40 -230', stroke: '#fff', 'stroke-width': 30, fill: 'none', opacity: .55, 'stroke-linecap': 'round' }, g);
  mk('path', { d: 'M-260 60 Q0 160 260 60', stroke: AN.C.ink, 'stroke-width': 12, fill: 'none', opacity: .5 }, g); mk('path', { d: 'M40 280 Q200 200 300 0 L300 260Z', fill: '#000', opacity: .3 }, g); return g; };
/* ======================== PÚGIL DE CUERPO ENTERO (perfil, silueta con luz de borde) ======================== */
AN.boxer = function (s, who, { sc = 1, dir = 1, rim = '#ff3a3a', body = '#141218', shorts = '#d8202a', glove = '#d8202a' } = {}) {
  const S = STY[who] || STY.diego, W = mk('g', {}, s), g = mk('g', {}, W);
  const limb = (w, col) => ({ rim: mk('path', { fill: 'none', stroke: rim, 'stroke-width': w + 4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', transform: 'translate(-5 -4)' }, g), main: mk('path', { fill: 'none', stroke: col, 'stroke-width': w, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, g) });
  const legB = limb(60, body), armB = limb(46, body);
  const torsoR = mk('path', { fill: rim, transform: 'translate(-5 -4)' }, g), torso = mk('path', { fill: body }, g); const sh = mk('path', { fill: shorts, stroke: body, 'stroke-width': 4 }, g);
  const legF = limb(62, body); const headR = mk('circle', { r: 50, fill: rim, transform: 'translate(-5 -4)' }, g), head = mk('circle', { r: 50, fill: body }, g);
  const hair = mk('path', { fill: who === 'rayo' ? '#f4f4f0' : body, stroke: who === 'rayo' ? '#fff' : rim, 'stroke-width': 3 }, g);
  const eye = mk('path', { fill: who === 'rayo' ? AN.C.blue : AN.C.red2 }, g); const band = who === 'diego' ? mk('path', { stroke: AN.C.red, 'stroke-width': 12, fill: 'none' }, g) : null;
  const armF = limb(48, body); const gB = mk('circle', { r: 46, fill: glove, stroke: body, 'stroke-width': 6 }, g), gF = mk('circle', { r: 50, fill: glove, stroke: body, 'stroke-width': 6 }, g);
  const P = (a, b) => `M${a[0]} ${a[1]} L${b[0]} ${b[1]}`, P3 = (a, b, c) => `M${a[0]} ${a[1]} L${b[0]} ${b[1]} L${c[0]} ${c[1]}`;
  const set = (L, d) => { L.rim.setAttribute('d', d); L.main.setAttribute('d', d); };
  const pose = ({ x = 0, y = 0, lead = 0, rear = 0, upper = 0, hook = 0, body: bd = 0, duck = 0, lean = 0, hit = 0, down = 0, t = 0, step = 0 } = {}) => {
    W.setAttribute('transform', `translate(${x} ${y}) scale(${dir * sc} ${sc}) rotate(${-down * 80 + hit * -8})`);
    const bob = Math.sin(t * 6) * 4, dk = duck * 70, ln = lean * 30 - hit * 26;
    const hip = [0, -190 + dk * .6 + bob], sho = [18 + ln, -330 + dk + bob], hd = [34 + ln * 1.3 - hit * 18, -392 + dk + bob - hit * 6];
    const fk = [50 + step * 10, -100 + dk * .2], ff = [70 + step * 20, 0], bk = [-40, -100 + dk * .2], bf = [-80 - step * 10, 0];
    set(legB, P3(hip, bk, bf)); set(legF, P3(hip, fk, ff));
    const td = `M${hip[0] - 44} ${hip[1]} L${sho[0] - 66} ${sho[1] - 6} L${sho[0] + 62} ${sho[1] + 4} L${hip[0] + 44} ${hip[1]}Z`; torso.setAttribute('d', td); torsoR.setAttribute('d', td);
    sh.setAttribute('d', `M${hip[0] - 42} ${hip[1] - 20} L${hip[0] + 42} ${hip[1] - 20} L${hip[0] + 56} ${hip[1] + 50} L${hip[0] - 50} ${hip[1] + 50}Z`);
    head.setAttribute('cx', hd[0]); head.setAttribute('cy', hd[1]); headR.setAttribute('cx', hd[0]); headR.setAttribute('cy', hd[1]);
    hair.setAttribute('d', `M${hd[0] - 46} ${hd[1] + 6} L${hd[0] - 70} ${hd[1] - 30} L${hd[0] - 40} ${hd[1] - 30} L${hd[0] - 56} ${hd[1] - 70} L${hd[0] - 10} ${hd[1] - 48} L${hd[0]} ${hd[1] - 90} L${hd[0] + 22} ${hd[1] - 46} L${hd[0] + 56} ${hd[1] - 60} L${hd[0] + 40} ${hd[1] - 20} L${hd[0] + 30} ${hd[1] - 36} L${hd[0] - 10} ${hd[1] - 22}Z`);
    eye.setAttribute('d', `M${hd[0] + 18} ${hd[1] - 6} L${hd[0] + 42} ${hd[1] - 10} L${hd[0] + 40} ${hd[1] - 2}Z`); if (band) band.setAttribute('d', `M${hd[0] - 44} ${hd[1] - 22} L${hd[0] + 44} ${hd[1] - 26}`);
    const g0 = [hd[0] + 40, hd[1] + 40], g1 = [hd[0] + 6, hd[1] + 52];
    const ext = (k, len, yy) => [sho[0] + 30 + k * len, sho[1] + yy];
    let fG = lead > 0 ? ext(lead, 230, 20) : g0, bG = rear > 0 ? ext(rear, 240, 30) : g1;
    if (hook > 0) fG = [sho[0] + 90 + hook * 90, sho[1] + 10 - hook * 10]; if (upper > 0) bG = [sho[0] + 90 + upper * 60, sho[1] + 80 - upper * 190]; if (bd > 0) bG = [sho[0] + 110 + bd * 130, sho[1] + 120];
    if (down > .2) { fG = [sho[0] + 60, sho[1] + 120]; bG = [sho[0] - 20, sho[1] + 140]; }
    const elb = (a, b, k) => [(a[0] + b[0]) / 2 - 10, Math.max(a[1], b[1]) + 30 * k];
    set(armB, P3([sho[0] - 20, sho[1] + 10], elb([sho[0] - 20, sho[1]], bG, 1), bG)); set(armF, P3([sho[0] + 26, sho[1] + 14], elb([sho[0] + 26, sho[1]], fG, 1), fG));
    gF.setAttribute('cx', fG[0]); gF.setAttribute('cy', fG[1]); gB.setAttribute('cx', bG[0]); gB.setAttribute('cy', bG[1]); return { fG, bG, hd }; };
  pose({}); return { W, pose };
};
/* ======================== FONDOS ======================== */
AN.bgGym = function (s, { dark = .3 } = {}) { mk('rect', { width: 1920, height: 1080, fill: '#2a2622' }, s);
  for (let r = 0; r < 18; r++) for (let c = 0; c < 22; c++) mk('rect', { x: c * 90 + (r % 2) * 45 - 40, y: r * 40, width: 86, height: 36, fill: ['#3a2e26', '#33281f', '#40342a'][(r * 7 + c) % 3] }, s);
  [[300, '#ffe9b0'], [1300, '#ffe9b0']].forEach(([x, c]) => { mk('rect', { x, y: 120, width: 260, height: 180, fill: c, opacity: .8 }, s); mk('path', { d: `M${x} 300 L${x - 200} 1080 L${x + 460} 1080 L${x + 260} 300Z`, fill: c, opacity: .08 }, s); mk('line', { x1: x + 130, y1: 120, x2: x + 130, y2: 300, stroke: '#2a2622', 'stroke-width': 10 }, s); });
  const pt = mk('text', { x: 960, y: 420, 'text-anchor': 'middle', 'font-family': 'Bebas Neue', 'font-size': 120, fill: '#c9b48a', opacity: .55, 'letter-spacing': 8 }, s); pt.textContent = 'GIMNASIO LA FRONTERA';
  [[560, 1.1], [860, .9], [1640, 1.2]].forEach(([x, k]) => { mk('line', { x1: x, y1: 0, x2: x, y2: 380 * k, stroke: '#888', 'stroke-width': 6 }, s); mk('rect', { x: x - 60, y: 380 * k, width: 120, height: 330, rx: 50, fill: '#5a1a1a', stroke: '#1a0a0a', 'stroke-width': 8 }, s); });
  mk('rect', { y: 860, width: 1920, height: 220, fill: '#1a1612' }, s); AN.halftone(s, 0, 0, 1920, 1080, .18); mk('rect', { width: 1920, height: 1080, fill: '#000', opacity: dark }, s); };
AN.bgBeach = function (s) { const lg = mk('linearGradient', { id: uid('anS'), x1: 0, y1: 0, x2: 0, y2: 1 }, s); [['0', '#2a1a4a'], ['.45', '#d85a4a'], ['.7', '#ffb070']].forEach(([o, c]) => mk('stop', { offset: o, 'stop-color': c }, lg));
  mk('rect', { width: 1920, height: 1080, fill: `url(#${lg.id})` }, s); mk('circle', { cx: 1400, cy: 640, r: 120, fill: '#ffe0a0' }, s); mk('rect', { y: 640, width: 1920, height: 200, fill: '#3a5a8a' }, s);
  for (let i = 0; i < 12; i++) mk('rect', { x: 1300 + i * 8 - 60, y: 650 + i * 14, width: 160 - i * 6, height: 5, fill: '#ffe0a0', opacity: .6 }, s);
  mk('rect', { y: 820, width: 1920, height: 260, fill: '#c9a070' }, s);
  const fence = mk('g', {}, s); for (let i = 0; i < 46; i++) { const x = 1000 + i * 22, h = 380 - i * 4, y0 = 860 - i * 5; mk('rect', { x, y: y0 - h, width: 9, height: h, fill: '#2a2420' }, fence); }
  mk('rect', { x: 1000, y: 470, width: 1010, height: 10, fill: '#2a2420', transform: 'skewY(-13) translate(0 230)' }, fence); AN.halftone(s, 0, 0, 1920, 640, .1); return fence; };
AN.bgNight = function (s) { mk('rect', { width: 1920, height: 1080, fill: '#0a0a1a' }, s); AN.seed(9);
  for (let i = 0; i < 300; i++) mk('circle', { cx: rnd() * 1920, cy: 600 + rnd() * 300, r: 2 + rnd() * 6, fill: ['#ffcf7a', '#ff8a5a', '#bfe6ff', '#fff'][i % 4], opacity: .4 + rnd() * .6 }, s);
  mk('rect', { x: 0, y: 760, width: 1920, height: 30, fill: '#1a1a24' }, s); for (let i = 0; i < 160; i++) mk('rect', { x: i * 12, y: 700, width: 6, height: 80, fill: '#14141e' }, s);
  for (let i = 0; i < 40; i++) mk('circle', { cx: rnd() * 1920, cy: rnd() * 500, r: 1 + rnd() * 2, fill: '#fff', opacity: .6 }, s); };
AN.bgHome = function (s) { mk('rect', { width: 1920, height: 1080, fill: '#3a2a26' }, s); mk('rect', { y: 760, width: 1920, height: 320, fill: '#2a1e1a' }, s);
  const lamp = mk('g', {}, s); mk('line', { x1: 960, y1: 0, x2: 960, y2: 180, stroke: '#111', 'stroke-width': 4 }, lamp); mk('path', { d: 'M900 180 L1020 180 L990 230 L930 230Z', fill: '#e8c070' }, lamp); mk('path', { d: 'M930 230 L700 1080 L1220 1080 L990 230Z', fill: '#ffd890', opacity: .12 }, lamp);
  mk('rect', { x: 1380, y: 260, width: 220, height: 280, fill: '#6a4a2a', stroke: '#2a1a0a', 'stroke-width': 10 }, s); mk('rect', { x: 1400, y: 280, width: 180, height: 240, fill: '#d8c8a0' }, s);
  mk('rect', { x: 500, y: 700, width: 920, height: 40, fill: '#5a3a24' }, s); AN.halftone(s, 0, 0, 1920, 1080, .15); return lamp; };
AN.bgRing = function (s, { crowd = true, col = '#1a1418' } = {}) { mk('rect', { width: 1920, height: 1080, fill: col }, s); mk('circle', { cx: 960, cy: -100, r: 700, fill: 'url(#anGlowW)', opacity: .35 }, s);
  if (crowd) { AN.seed(21); for (let i = 0; i < 24; i++) { const x = i * 84 + rnd() * 30, h = 120 + rnd() * 60; mk('path', { d: `M${x - 34} 640 L${x - 30} ${640 - h} Q${x} ${600 - h - 50} ${x + 30} ${640 - h} L${x + 34} 640Z`, fill: '#0a080c' }, s); mk('circle', { cx: x, cy: 640 - h - 30, r: 28, fill: '#0a080c' }, s); } }
  mk('path', { d: 'M0 700 L1920 700 L1920 1080 L0 1080Z', fill: '#d8d0c0' }, s); mk('path', { d: 'M0 700 L1920 700 L1920 760 L0 780Z', fill: '#b8b0a0' }, s); AN.halftone(s, 0, 700, 1920, 380, .12);
  [560, 470, 380].forEach((y, k) => mk('path', { d: `M-20 ${y + 40} Q960 ${y + 70} 1940 ${y + 40}`, stroke: ['#d8202a', '#f2efe6', '#1a3a7a'][k], 'stroke-width': 12, fill: 'none' }, s));
  mk('rect', { x: 60, y: 300, width: 40, height: 460, fill: '#888' }, s); mk('rect', { x: 1820, y: 300, width: 40, height: 460, fill: '#888' }, s); };
AN.bgVoid = function (s, col = '#120a0c') { mk('rect', { width: 1920, height: 1080, fill: col }, s); mk('circle', { cx: 960, cy: 540, r: 900, fill: 'url(#anGlowR)', opacity: .35 }, s); AN.halftone(s, 0, 0, 1920, 1080, .25); };
AN.bgJunk = function (s) { const lg = mk('linearGradient', { id: uid('anJ'), x1: 0, y1: 0, x2: 0, y2: 1 }, s); [['0', '#3a1a2a'], ['1', '#e07a3a']].forEach(([o, c]) => mk('stop', { offset: o, 'stop-color': c }, lg));
  mk('rect', { width: 1920, height: 1080, fill: `url(#${lg.id})` }, s); AN.seed(31); for (let i = 0; i < 14; i++) { const x = rnd() * 1920, y = 700 + rnd() * 60; for (let k = 0; k < 4; k++) mk('ellipse', { cx: x, cy: y - k * 46, rx: 90, ry: 26, fill: '#141014', stroke: '#2a2028', 'stroke-width': 10 }, s); }
  mk('rect', { y: 760, width: 1920, height: 320, fill: '#2a1c18' }, s); for (let i = 0; i < 6; i++) mk('path', { d: `M${i * 360} 760 L${i * 360 + 120} 560 L${i * 360 + 260} 760Z`, fill: '#1a1214' }, s); };
AN.bgRoof = function (s) { AN.bgNight(s); mk('rect', { y: 860, width: 1920, height: 220, fill: '#0e0e16' }, s); mk('rect', { x: 1500, y: 640, width: 200, height: 220, fill: '#16161e' }, s); mk('ellipse', { cx: 1600, cy: 640, rx: 110, ry: 30, fill: '#1e1e28' }, s);
  mk('line', { x1: 0, y1: 860, x2: 1920, y2: 860, stroke: '#2a2a3a', 'stroke-width': 6 }, s); };
})();
