/* Planos de anime para «De la calle al ring» (usa anime.js). Cada plano se dibuja en su <section> y se anima con gm.onFrame.
   ctx = { tl, LT, t0, t1 } · LT = [[inicio, fin, PERSONAJE], ...] */
(function () {
const SH = window.SH = {}, mk = AN.mk;
const WHO = { DIEGO: 'diego', CHUY: 'chuy', RAYO: 'rayo', ROSA: 'rosa', MORRO: 'morro', 'TOÑO': 'toño' };
const speaking = (LT, who, t) => LT.some(l => WHO[l[2]] === who && t >= l[0] && t <= l[1]);
const BG = { gym: s => AN.bgGym(s), void: s => AN.bgVoid(s), beach: s => AN.bgBeach(s), home: s => AN.bgHome(s), ring: s => AN.bgRing(s), night: s => AN.bgNight(s), junk: s => AN.bgJunk(s), roof: s => AN.bgRoof(s),
  red: s => AN.bgVoid(s, '#3a0608'), blue: s => { AN.bgVoid(s, '#06122a'); }, white: s => { mk('rect', { width: 1920, height: 1080, fill: '#f2efe6' }, s); AN.halftone(s, 0, 0, 1920, 1080, .2); } };
const push = (sec, g, ctx, from = 1, to = 1.08, ox = 960, oy = 540) => gm.onFrame(sec, (l, i) => { const k = gm.clamp((i.time - ctx.t0) / Math.max(.1, ctx.t1 - ctx.t0)); g.setAttribute('transform', `translate(${ox} ${oy}) scale(${from + (to - from) * k}) translate(${-ox} ${-oy})`); });
const label = (sec, txt, sub) => { const d = document.createElement('div'); d.style.cssText = 'position:absolute;left:70px;top:70px;z-index:5;border-left:10px solid #d8202a;padding:10px 26px;background:linear-gradient(90deg,rgba(0,0,0,.75),rgba(0,0,0,0))';
  d.innerHTML = `<div style="font:400 84px/1 Bebas Neue;color:#fff;letter-spacing:.04em">${txt}</div>${sub ? `<div style="font:800 26px Inter;color:#ff5a5a;letter-spacing:.14em;margin-top:6px">${sub}</div>` : ''}`; sec.append(d); return d; };
const talkers = (sec, ctx, list) => gm.onFrame(sec, (l, i) => list.forEach(([F, who]) => F.talk(speaking(ctx.LT, who, i.time) && Math.sin(i.time * 22) > -.2)));
SH.est = function (sec, ctx, { bg = 'gym', txt = '', sub = '' } = {}) { const s = AN.svg(sec, '#000'); const g = mk('g', {}, s); BG[bg](g); push(sec, g, ctx, 1.12, 1); if (txt) { const d = label(sec, txt, sub); ctx.tl.from(d, { x: -60, opacity: 0, duration: .5 }, ctx.t0 + .3); } };
SH.face = function (sec, ctx, { who = 'diego', expr = 'calm', bg = 'gym', rim = null, speed = false, x = 960, sc = 1.35, flip = false, look = 0, zoom = [1, 1.1], ht = false } = {}) {
  const s = AN.svg(sec, '#000'); const g = mk('g', {}, s); BG[bg](g); let R = null; if (speed) R = AN.radial(g, 960, 420, { color: speed === 'red' ? '#ff3a3a' : '#fff', op: .7 });
  const F = AN.face(g, who, x, 600, sc, { expr, rim, flip, look }); if (ht) AN.halftone(g, 0, 0, 1920, 1080, .25); push(sec, g, ctx, zoom[0], zoom[1], x, 460); talkers(sec, ctx, [[F, who]]);
  if (R) gm.onFrame(sec, (l, i) => R.upd(i.time)); return F; };
SH.two = function (sec, ctx, { a = 'diego', b = 'chuy', ea = 'calm', eb = 'calm', bg = 'gym', ra = null, rb = null } = {}) { const s = AN.svg(sec, '#000'); const g = mk('g', {}, s); BG[bg](g);
  const A = AN.face(g, a, 520, 640, 1.15, { expr: ea, rim: ra, look: .6 }), B = AN.face(g, b, 1400, 640, 1.15, { expr: eb, rim: rb, flip: true, look: .6 }); push(sec, g, ctx, 1, 1.05); talkers(sec, ctx, [[A, a], [B, b]]); };
SH.eye = function (sec, ctx, { iris = '#6a3a1a', glow = 'red', at = null } = {}) { const s = AN.svg(sec, '#000'); const g = mk('g', {}, s); const E = AN.eyeCU(g, 960, 560, 1.1, { iris, glow });
  const R = AN.radial(s, 960, 540, { color: glow === 'red' ? '#ff3a3a' : '#7fd6ff', inner: 500, op: .5 }); push(sec, g, ctx, 1.2, 1.35);
  gm.onFrame(sec, (l, i) => { R.upd(i.time); const k = at ? gm.clamp((i.time - at) / .4) : gm.clamp((i.time - ctx.t0) / .8); E.gl.setAttribute('opacity', k * .9); E.ir.setAttribute('transform', `scale(${1 - k * .15})`); }); };
SH.fist = function (sec, ctx, { col = '#d8202a', sfx = '¡BAM!', bg = 'red' } = {}) { const s = AN.svg(sec, '#000'); BG[bg](s); const R = AN.radial(s, 960, 540, { color: '#fff', inner: 200 }); const w = mk('g', {}, s), f = mk('g', {}, w); AN.fistCU(f, 0, 0, 1, col);
  const sx = AN.sfx(s, sfx, 1460, 260, 230, -12); gm.onFrame(sec, (l, i) => { R.upd(i.time); const k = gm.clamp((i.time - ctx.t0) / .5), e = 1 - Math.pow(1 - k, 3); w.setAttribute('transform', `translate(960 600) scale(${.2 + e * 1.1}) rotate(${(1 - e) * -20})`); sx.setAttribute('opacity', k > .6 ? 1 : 0); }); };
SH.impact = function (sec, ctx, { sfx = '¡PAM!', inv = true, splat = true, col = '#d8202a' } = {}) { const s = AN.svg(sec, inv ? '#f2efe6' : '#0b0a0f'); const R = AN.radial(s, 960, 540, { color: inv ? '#0b0a0f' : '#fff', inner: 120, n: 140, op: .9 });
  if (splat) AN.splat(s, 980, 560, 1.4, col, Math.floor(ctx.t0 * 10)); AN.halftone(s, 0, 0, 1920, 1080, .25, !inv); const x = AN.sfx(s, sfx, 960, 620, 300, -10, col, inv ? '#0b0a0f' : '#fff');
  gm.onFrame(sec, (l, i) => { R.upd(i.time); const k = i.time - ctx.t0; s.style.transform = `translate(${Math.sin(k * 90) * 18 * Math.exp(-k * 4)}px, ${Math.cos(k * 70) * 14 * Math.exp(-k * 4)}px)`; x.setAttribute('transform', `translate(960 620) rotate(-10) scale(${1 + Math.exp(-k * 8) * .6}) skewX(-12)`); }); };
SH.bag = function (sec, ctx, { hit = null, breakAt = null } = {}) { const s = AN.svg(sec, '#000'); AN.bgGym(s, { dark: .45 }); const B = AN.boxer(s, 'diego', { sc: 1.35 }); const bag = mk('g', {}, s);
  const chain = mk('line', { x1: 0, y1: -600, x2: 0, y2: -220, stroke: '#aaa', 'stroke-width': 8 }, bag); mk('rect', { x: -95, y: -230, width: 190, height: 470, rx: 70, fill: '#6a1a1a', stroke: '#1a0a0a', 'stroke-width': 10 }, bag); mk('rect', { x: -95, y: -40, width: 190, height: 26, fill: '#2a0a0a' }, bag);
  const sx = AN.sfx(s, '¡CRAC!', 1500, 260, 220, 8); const R = AN.radial(s, 1150, 520, { inner: 160, op: .0 });
  gm.onFrame(sec, (l, i) => { const t = i.time, wind = hit ? gm.clamp((t - hit + .7) / .6) : 0, k = hit ? gm.clamp((t - hit) / .15) : 0; const after = hit ? Math.max(0, t - hit) : 0;
    B.pose({ x: 760, y: 960, rear: k > 0 && after < .5 ? 1 : 0, duck: wind * (1 - k) * .3, lean: wind * -.4 + k * .6, t });
    const br = breakAt && t > breakAt, sw = br ? 0 : Math.sin(after * 6) * Math.exp(-after * 1.5) * 25 * (k > 0 ? 1 : 0), fly = br ? (t - breakAt) : 0;
    bag.setAttribute('transform', `translate(${1180 + fly * 900} ${600 + fly * fly * 900}) rotate(${sw + fly * 120})`); chain.setAttribute('y1', br ? -260 : -600);
    sx.setAttribute('opacity', br && fly < 1.6 ? 1 : 0); R.upd(t); R.g.setAttribute('opacity', after > 0 && after < .35 ? .8 : 0); }); };
SH.fight = function (sec, ctx, { ev = [], bg = 'ring', A = 'diego', B = 'rayo', xa = null, xb = null, close = false, speed = false } = {}) { const s = AN.svg(sec, '#000'); const g = mk('g', {}, s); BG[bg](g);
  const R = speed ? AN.parallel(g, { color: '#fff', op: .35 }) : null;
  const sc = close ? 1.9 : 1.3, y = close ? 1240 : 990; if (xa == null) xa = close ? 600 : 680; if (xb == null) xb = close ? 1320 : 1240;
  const P1 = AN.boxer(g, A, { sc }), P2 = AN.boxer(g, B, { sc, dir: -1, rim: '#7fd6ff', shorts: '#1a3a7a', glove: '#2a5ad8' });
  const pulse = (t, a, d = .3) => { const k = (t - a) / d; return k < 0 || k > 1 ? 0 : Math.sin(k * Math.PI); };
  gm.onFrame(sec, (l, i) => { const t = i.time; if (R) R.upd(t); const st = { a: {}, b: {} };
    ev.forEach(e => { const k = pulse(t, e.t, e.d || .3), me = e.who === 'A' ? st.a : st.b, op = e.who === 'A' ? st.b : st.a;
      if (e.type === 'jab') me.lead = Math.max(me.lead || 0, k); if (e.type === 'cross') me.rear = Math.max(me.rear || 0, k); if (e.type === 'hook') me.hook = Math.max(me.hook || 0, k); if (e.type === 'upper') me.upper = Math.max(me.upper || 0, k); if (e.type === 'body') me.body = Math.max(me.body || 0, k);
      if (e.type === 'dodge') me.duck = Math.max(me.duck || 0, k); if (e.type === 'weave') me.lean = (me.lean || 0) + Math.sin((t - e.t) * 7) * (t > e.t && t < e.t + (e.d || 2) ? .8 : 0);
      if (e.hit) { const kk = pulse(t, e.t + .12, .4); op.hit = Math.max(op.hit || 0, kk); }
      if (e.type === 'down' && t > e.t) { me.down = gm.clamp((t - e.t) / .5); } });
    const sway = Math.sin(t * 1.7) * 30;
    P1.pose(Object.assign({ x: xa + sway, y, t }, st.a)); P2.pose(Object.assign({ x: xb + sway, y: y + (st.b.down || 0) * 0, t: t + 1 }, st.b));
    g.setAttribute('transform', `translate(${Math.sin(t * 40) * 10 * Math.max(st.a.hit || 0, st.b.hit || 0)} 0)`); }); };
SH.train = function (sec, ctx, { kind = 'run' } = {}) { const s = AN.svg(sec, '#000'); const g = mk('g', {}, s);
  if (kind === 'run') { const f = AN.bgBeach(g); const B = AN.boxer(g, 'diego', { sc: 1.2, glove: '#d8c0a0' }); const L = AN.parallel(g, { color: '#fff', op: .25, speed: 1800 });
    gm.onFrame(sec, (l, i) => { const t = i.time; L.upd(t); B.pose({ x: 700, y: 1000 + Math.abs(Math.sin(t * 9)) * -14, t, step: Math.sin(t * 9) * 3, lean: .5, lead: .2 + Math.sin(t * 9) * .2 }); }); }
  if (kind === 'balls') { AN.bgGym(g, { dark: .5 }); const B = AN.boxer(g, 'diego', { sc: 1.35 }); const balls = Array.from({ length: 6 }, (_, k) => mk('circle', { r: 26, fill: '#d8e83a', stroke: '#0b0a0f', 'stroke-width': 5 }, g));
    gm.onFrame(sec, (l, i) => { const t = i.time, dt = t - ctx.t0; B.pose({ x: 760, y: 990, t, lean: Math.sin(dt * 5) * .9, duck: Math.max(0, Math.sin(dt * 2.5)) * .6 }); balls.forEach((b, k) => { const q = ((dt * .8 + k / 6) % 1); b.setAttribute('cx', 1900 - q * 1500); b.setAttribute('cy', 440 + Math.sin(k * 2) * 120 + q * q * 80); }); }); }
  if (kind === 'tires') { AN.bgJunk(g); const B = AN.boxer(g, 'diego', { sc: 1.3, glove: '#d8c0a0' }); const tire = mk('ellipse', { rx: 170, ry: 60, fill: '#0b0a0f', stroke: '#2a2028', 'stroke-width': 26 }, g);
    gm.onFrame(sec, (l, i) => { const t = i.time, k = (Math.sin(t * 2.2) + 1) / 2; B.pose({ x: 760, y: 990, t, duck: 1 - k, lean: .3, upper: k }); tire.setAttribute('cx', 1020); tire.setAttribute('cy', 960 - k * 200); tire.setAttribute('transform', `rotate(${-k * 70} 1020 ${960 - k * 200})`); }); }
  if (kind === 'rope') { AN.bgGym(g, { dark: .5 }); const B = AN.boxer(g, 'diego', { sc: 1.35, glove: 'none' }); const rope = mk('path', { stroke: '#d8c0a0', 'stroke-width': 7, fill: 'none' }, g);
    gm.onFrame(sec, (l, i) => { const t = i.time, j = Math.abs(Math.sin(t * 8)); const r = B.pose({ x: 960, y: 990 - j * 50, t, duck: (1 - j) * .2 }); const ph = t * 8 % (Math.PI * 2), yy = 990 - j * 50 + Math.cos(ph) * 260 - 160;
      rope.setAttribute('d', `M${960 + 120} ${990 - j * 50 - 330} Q${960 + 220} ${yy} ${960 + 50} ${990 - j * 50 + 40} Q${960 - 160} ${yy} ${960 - 60} ${990 - j * 50 - 330}`); }); }
  if (kind === 'shadow') { AN.bgGym(g, { dark: .55 }); mk('rect', { x: 1040, y: 280, width: 640, height: 640, fill: '#9ab0c0', opacity: .25, stroke: '#ddd', 'stroke-width': 8 }, g); mk('path', { d: 'M1040 280 L1360 600 L1680 340', stroke: '#fff', 'stroke-width': 4, opacity: .5, fill: 'none' }, g);
    const B = AN.boxer(g, 'diego', { sc: 1.3 }), M = AN.boxer(g, 'diego', { sc: 1.0, dir: -1, rim: '#ff8a8a' }); M.W.setAttribute('opacity', .5);
    gm.onFrame(sec, (l, i) => { const t = i.time, a = { x: 700, y: 990, t, lead: Math.max(0, Math.sin(t * 6)), rear: Math.max(0, Math.sin(t * 6 + 2)), lean: Math.sin(t * 3) * .5 }; B.pose(a); M.pose(Object.assign({}, a, { x: 1360, y: 900 })); }); }
};
SH.panels = function (sec, ctx, { list = [], bg = 'void' } = {}) { const s = AN.svg(sec, '#0b0a0f'); const n = list.length, w = 1920 / n;
  list.forEach(([who, expr, rim], k) => { const cp = mk('clipPath', { id: 'pn' + Math.random().toString(36).slice(2) }, s); mk('path', { d: `M${k * w + 30} 0 L${(k + 1) * w + 30} 0 L${(k + 1) * w - 30} 1080 L${k * w - 30} 1080Z` }, cp);
    const g = mk('g', { 'clip-path': `url(#${cp.id})` }, s), gi = mk('g', {}, g); BG[bg](gi); AN.radial(gi, k * w + w / 2, 500, { op: .35 }); const F = AN.face(gi, who, k * w + w / 2, 620, .95, { expr, rim });
    talkers(sec, ctx, [[F, who]]); ctx.tl.from(gi, { opacity: 0, duration: .25 }, ctx.t0 + k * .25);
    mk('path', { d: `M${(k + 1) * w + 30} 0 L${(k + 1) * w - 30} 1080`, stroke: '#f2efe6', 'stroke-width': 16 }, s); }); };
SH.photo = function (sec, ctx) { const s = AN.svg(sec, '#000'); const g = mk('g', {}, s); AN.bgHome(g); mk('rect', { x: 560, y: 120, width: 800, height: 860, fill: '#5a3a1a', stroke: '#2a1a0a', 'stroke-width': 18 }, g);
  const ph = mk('g', {}, g); mk('rect', { x: 610, y: 170, width: 700, height: 760, fill: '#c8b48a' }, ph); const gi = mk('g', { style: 'filter: sepia(.8) contrast(.9)' }, ph); AN.face(gi, 'papa', 960, 520, 1.05, { expr: 'smirk' });
  AN.fistCU(gi, 760, 860, .32, '#8a2a2a'); AN.fistCU(gi, 1160, 860, .32, '#8a2a2a'); push(sec, g, ctx, 1.25, 1.05, 960, 520); };
SH.roof = function (sec, ctx) { const s = AN.svg(sec, '#000'); const g = mk('g', {}, s); AN.bgRoof(g); const d = mk('g', { transform: 'translate(820 860)' }, g);
  mk('path', { d: 'M-80 0 Q-90 -160 -40 -200 L40 -200 Q90 -160 80 0Z', fill: '#050508' }, d); mk('circle', { cy: -250, r: 52, fill: '#050508' }, d); mk('path', { d: 'M-54 -260 L-80 -300 L-40 -290 L-50 -340 L-10 -300 L0 -350 L20 -300 L60 -330 L46 -280 L70 -270 L50 -250Z', fill: '#050508' }, d);
  mk('path', { d: 'M-52 -262 L52 -268', stroke: '#d8202a', 'stroke-width': 12 }, d); push(sec, g, ctx, 1.15, 1, 900, 700); };
SH.title = function (sec, ctx, { l1 = 'DE LA CALLE AL RING', l2 = 'EPISODIO 2 · LA FRONTERA' } = {}) { const s = AN.svg(sec, '#0b0a0f'); AN.bgVoid(s, '#1a0406'); const R = AN.radial(s, 960, 500, { color: '#ff3a3a', inner: 300, op: .6 });
  AN.splat(s, 1500, 300, .9, '#d8202a', 11); AN.splat(s, 400, 820, .7, '#d8202a', 12); const t1 = AN.sfx(s, l1, 960, 560, 200, -4, '#f2efe6', '#0b0a0f'); const t2 = mk('text', { x: 960, y: 700, 'text-anchor': 'middle', 'font-family': 'Inter', 'font-weight': 800, 'font-size': 48, fill: '#ff5a5a', 'letter-spacing': 12 }, s); t2.textContent = l2;
  ctx.tl.from(t1, { opacity: 0, duration: .5 }, ctx.t0 + .3).from(t2, { opacity: 0, y: 30, duration: .5 }, ctx.t0 + 1); gm.onFrame(sec, (l, i) => R.upd(i.time)); };
SH.credits = function (sec, ctx, { lines = [] } = {}) { const s = AN.svg(sec, '#0b0a0f'); AN.bgVoid(s, '#0b0a0f'); const g = mk('g', {}, s);
  lines.forEach((t, k) => { const e = mk('text', { x: 960, y: 1200 + k * 110, 'text-anchor': 'middle', 'font-family': k % 2 ? 'Inter' : 'Bebas Neue', 'font-weight': 800, 'font-size': k % 2 ? 40 : 80, fill: k % 2 ? '#bbb' : '#f2efe6' }, g); e.textContent = t; });
  gm.onFrame(sec, (l, i) => g.setAttribute('transform', `translate(0 ${-Math.max(0, i.time - ctx.t0 - 3.8) * 120})`)); };
})();
