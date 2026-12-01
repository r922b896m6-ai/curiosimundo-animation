/* Marca PIXELDATO: bocadillo de cómic hecho de píxeles (un "dato") con un "!" pixelado dentro. Rejilla 12×12 + cola. */
window.MARK = function (svg, cx, cy, size, { col = '#B6FF3B', ink = '#120B24' } = {}) {
  const NS = 'http://www.w3.org/2000/svg', mk = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); p.append(e); return e; };
  const u = size / 12, g = mk('g', { transform: `translate(${cx - size / 2} ${cy - size / 2})` }, svg);
  const rows = ['..XXXXXXXX..', '.XXXXXXXXXX.', 'XXXXXXXXXXXX', 'XXXXXXXXXXXX', 'XXXXXXXXXXXX', 'XXXXXXXXXXXX', 'XXXXXXXXXXXX', 'XXXXXXXXXXXX', '.XXXXXXXXXX.', '..XXXXXXXX..', '..XXX.......', '..XX........'];
  rows.forEach((r, j) => [...r].forEach((c, i) => c === 'X' && mk('rect', { x: i * u, y: j * u, width: u + 1.5, height: u + 1.5, fill: col }, g)));
  [[5, 2], [6, 2], [5, 3], [6, 3], [5, 4], [6, 4], [5, 5], [6, 5], [5, 7], [6, 7]].forEach(([i, j]) => mk('rect', { x: i * u, y: j * u, width: u + .5, height: u + .5, fill: ink }, g));
  return g;
};
