/* Marca CURIOSIMUNDOS: anillo-órbita amarillo abierto (la C), planeta blanco dentro y un píxel de videojuego en la punta. */
window.MARK = function (svg, cx, cy, R) {
  const NS = 'http://www.w3.org/2000/svg', mk = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); p.append(e); return e; };
  const g = mk('g', { transform: `translate(${cx} ${cy})` }, svg), w = R * .26, r = R - w / 2, a0 = 38 * Math.PI / 180;
  const p = (a) => [Math.cos(a) * r, Math.sin(a) * r];
  const [x1, y1] = p(a0), [x2, y2] = p(-a0);
  mk('path', { d: `M${x1} ${y1} A${r} ${r} 0 1 1 ${x2} ${y2}`, fill: 'none', stroke: '#FFD23F', 'stroke-width': w, 'stroke-linecap': 'round' }, g);
  mk('circle', { cx: -R * .02, cy: 0, r: R * .3, fill: '#fff' }, g);
  const s = R * .15; [[0, 0], [1, 0], [0, 1]].forEach(([i, j]) => mk('rect', { x: x2 + R * .2 + i * s * 1.12, y: y2 - R * .3 + j * s * 1.12, width: s, height: s, rx: s * .12, fill: '#fff' }, g));
  return g;
};
