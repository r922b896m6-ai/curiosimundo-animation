/* 3D low-poly (three.js r157, global THREE) para la serie «De la calle al ring»: ciudad de noche, estacionamiento con público,
   boxeadores articulados, guantes en primera persona, tarjeta. Todo se dibuja en un único <canvas> con preserveDrawingBuffer
   y se anima en gm.onFrame (reloj virtual de givemotion). */
(function () {
const B = window.B3 = {};
const T = () => window.THREE;
B.renderer = function (parent, w = 1080, h = 1920) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; c.style.cssText = `position:absolute;inset:0;width:${w}px;height:${h}px`; parent.append(c);
  const r = new (T().WebGLRenderer)({ canvas: c, antialias: true, preserveDrawingBuffer: true }); r.setPixelRatio(1); r.setSize(w, h, false);
  r.outputColorSpace = T().SRGBColorSpace; r.toneMapping = T().ACESFilmicToneMapping; r.toneMappingExposure = 1.0; r.shadowMap.enabled = true; r.shadowMap.type = T().PCFSoftShadowMap;
  return { r, c };
};
const mat = (color, o = {}) => new (T().MeshStandardMaterial)(Object.assign({ color, flatShading: true, roughness: .8, metalness: .05 }, o));
B.mat = mat;
const box = (w, h, d, m) => { const x = new (T().Mesh)(new (T().BoxGeometry)(w, h, d), m); x.castShadow = true; x.receiveShadow = true; return x; };
B.box = box;
B.canvasTex = function (w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new (T().CanvasTexture)(c); t.colorSpace = T().SRGBColorSpace; t.anisotropy = 4; return t; };
let seed = 1; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
B.seed = s => { seed = s; };
/* boxeador / persona articulada: pies en y=0, mira hacia +z */
B.person = function ({ skin = '#b98260', shirt = null, shorts = '#1d4fa0', gloves = null, hair = '#1a120c', scale = 1, wide = 1, suit = false, longHair = false, hold = null, hat = null } = {}) {
  const g = new (T().Group)(), S = mat(skin), body = new (T().Group)(); g.add(body);
  const top = shirt ? mat(shirt) : S, legM = suit ? mat('#1c1c24') : S, shM = mat(suit ? '#1c1c24' : shorts);
  const hips = box(.36 * wide, .22, .22, shM); hips.position.y = .98; body.add(hips);
  const torso = box(.42 * wide, .56, .24, suit ? mat('#23232e') : top); torso.position.y = 1.36; body.add(torso);
  if (suit) { const sh = box(.12, .4, .01, mat('#f2f2f2')); sh.position.set(0, 1.42, .125); body.add(sh); const tie = box(.05, .32, .012, mat('#a01818')); tie.position.set(0, 1.38, .13); body.add(tie); }
  const neck = box(.12, .08, .12, S); neck.position.y = 1.68; body.add(neck);
  const head = new (T().Group)(); head.position.y = 1.83; body.add(head);
  const hm = new (T().Mesh)(new (T().IcosahedronGeometry)(.16, 1), S); hm.scale.set(1, 1.15, 1.05); hm.castShadow = true; head.add(hm);
  const hr = new (T().Mesh)(new (T().IcosahedronGeometry)(.165, 1), mat(hair)); hr.scale.set(1.02, .7, 1.05); hr.position.set(0, .07, -.02); head.add(hr);
  [-.06, .06].forEach(x => { const e = box(.035, .02, .01, mat('#111')); e.position.set(x, .02, .165); head.add(e); });
  const legs = [-1, 1].map(k => { const p = new (T().Group)(); p.position.set(k * .1 * wide, .9, 0); body.add(p); const th = box(.15, .46, .17, suit ? legM : shM); th.position.y = -.2; p.add(th);
    const kn = new (T().Group)(); kn.position.y = -.44; p.add(kn); const sh = box(.13, .44, .14, legM); sh.position.y = -.22; kn.add(sh); const ft = box(.15, .08, .26, mat(suit ? '#0a0a0a' : '#e8e8e8')); ft.position.set(0, -.44, .05); kn.add(ft); return { p, kn }; });
  const arms = [-1, 1].map(k => { const p = new (T().Group)(); p.position.set(k * .27 * wide, 1.58, 0); body.add(p); const up = box(.13, .32, .13, suit ? mat('#23232e') : top === S ? S : top); up.position.y = -.15; p.add(up);
    const el = new (T().Group)(); el.position.y = -.3; p.add(el); const fo = box(.11, .3, .11, suit ? mat('#23232e') : S); fo.position.y = -.14; el.add(fo);
    const hand = gloves ? new (T().Mesh)(new (T().IcosahedronGeometry)(.11, 1), mat(gloves, { roughness: .4 })) : new (T().Mesh)(new (T().IcosahedronGeometry)(.06, 0), S); hand.position.y = -.32; hand.castShadow = true; el.add(hand); return { p, el, hand }; });
  if (longHair) { const lh = box(.3, .34, .1, mat(hair)); lh.position.set(0, -.08, -.12); head.add(lh); }
  if (hat) { const hb = new (T().Mesh)(new (T().CylinderGeometry)(.17, .19, .1, 10), mat(hat)); hb.position.y = .16; head.add(hb); const br = box(.3, .02, .14, mat(hat)); br.position.set(0, .12, .12); head.add(br); }
  if (hold === 'mic') { const m = new (T().Mesh)(new (T().CylinderGeometry)(.025, .02, .2, 8), mat('#222')); m.position.set(0, -.36, .05); m.rotation.x = .3; arms[1].el.add(m); const bb = new (T().Mesh)(new (T().SphereGeometry)(.045, 8, 6), mat('#999', { metalness: .6 })); bb.position.set(0, -.25, .08); arms[1].el.add(bb); }
  if (hold === 'bottle') { const b = new (T().Mesh)(new (T().CylinderGeometry)(.035, .045, .24, 8), mat('#6a4a18', { roughness: .2 })); b.position.set(0, -.4, 0); arms[1].el.add(b); }
  g.scale.setScalar(scale); return { g, body, head, torso, arms, legs };
};
/* pose de guardia; punch: 0..1 por brazo (0 guardia, 1 golpe extendido) */
B.guard = function (P, { punchL = 0, punchR = 0, bob = 0, lean = 0 } = {}) {
  [[P.arms[0], punchL, 1], [P.arms[1], punchR, -1]].forEach(([a, k, s]) => { a.p.rotation.x = -.55 - k * 1.0; a.p.rotation.z = s * (.18 - k * .12); a.el.rotation.x = -2.0 + k * 1.9; });
  P.legs[0].p.rotation.x = .15; P.legs[1].p.rotation.x = -.2; P.body.position.y = Math.sin(bob) * .02; P.body.rotation.x = lean;
};
B.walk = function (P, t, amt = 1) { P.legs.forEach((l, i) => { const s = Math.sin(t * 7 + i * Math.PI) * .5 * amt; l.p.rotation.x = s; l.kn.rotation.x = Math.max(0, -s) * .8; }); P.arms.forEach((a, i) => { a.p.rotation.x = -Math.sin(t * 7 + i * Math.PI) * .4 * amt; a.el.rotation.x = -.3; }); };
/* textura de fachada con ventanas */
B.windowTex = function (cols = 6, rows = 12, hue = 'warm') { return B.canvasTex(256, 512, (x, w, h) => { x.fillStyle = '#121019'; x.fillRect(0, 0, w, h);
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const on = rnd() < .45; x.fillStyle = on ? (rnd() < .7 ? (hue === 'warm' ? '#ffcf7a' : '#bfe6ff') : '#ff8a5a') : '#1d1a26'; x.fillRect(16 + c * (w - 32) / cols, 16 + r * (h - 32) / rows, (w - 32) / cols - 12, (h - 32) / rows - 14); } }); };
B.neon = function (txt, color = '#ff3b6b', w = 512, h = 128) { const t = B.canvasTex(w, h, (x) => { x.fillStyle = 'rgba(0,0,0,0)'; x.clearRect(0, 0, w, h); x.font = `bold ${h * .55}px Inter, sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle';
  x.shadowColor = color; x.shadowBlur = 24; x.fillStyle = color; x.fillText(txt, w / 2, h / 2); x.shadowBlur = 0; x.fillStyle = '#fff'; x.globalAlpha = .7; x.fillText(txt, w / 2, h / 2); });
  return new (T().Mesh)(new (T().PlaneGeometry)(w / 128, h / 128), new (T().MeshBasicMaterial)({ map: t, transparent: true, toneMapped: false })); };
/* ciudad de noche (avenida con edificios a ambos lados) */
B.city = function () { const s = new (T().Scene)(); s.background = new (T().Color)('#0a0716'); s.fog = new (T().Fog)('#1a0f2a', 20, 120);
  s.add(new (T().HemisphereLight)('#6a5aa0', '#1a1020', .7)); const road = box(14, .1, 300, mat('#1a1a22')); road.position.set(0, -.05, -100); s.add(road);
  const side = box(60, .08, 300, mat('#24202c')); side.position.set(0, -.08, -100); s.add(side);
  for (let i = 0; i < 40; i++) { const l = box(.3, .02, 3, new (T().MeshBasicMaterial)({ color: '#ffd23f' })); l.position.set(0, .01, 10 - i * 8); s.add(l); }
  const tw = B.windowTex(6, 14, 'warm'), tc = B.windowTex(5, 10, 'cool');
  for (let i = 0; i < 44; i++) { const side = i % 2 ? 1 : -1, h = 6 + rnd() * 26, w = 6 + rnd() * 6, d = 8 + rnd() * 6, t = (rnd() < .6 ? tw : tc).clone(); t.needsUpdate = true; t.wrapS = t.wrapT = T().RepeatWrapping; t.repeat.set(w / 8, h / 10);
    const b = new (T().Mesh)(new (T().BoxGeometry)(w, h, d), new (T().MeshStandardMaterial)({ color: '#2a2436', map: t, emissive: '#ffffff', emissiveMap: t, emissiveIntensity: .9, flatShading: true }));
    b.position.set(side * (11 + w / 2 + rnd() * 4), h / 2, 10 - Math.floor(i / 2) * 13); s.add(b); }
  const signs = [['TACOS', '#ff8a2a'], ['FARMACIA', '#3BE8FF'], ['REVOLUCIÓN', '#ff3b6b'], ['BOX · APUESTAS', '#ffd23f'], ['CAMBIO $', '#5bd08a']];
  signs.forEach(([t, c], i) => { const n = B.neon(t, c); n.position.set((i % 2 ? 1 : -1) * 10.8, 5 + (i % 3) * 2, -6 - i * 16); n.rotation.y = (i % 2 ? -1 : 1) * Math.PI / 2; n.scale.setScalar(1.6); s.add(n);
    const pl = new (T().PointLight)(c, 30, 18); pl.position.set((i % 2 ? 1 : -1) * 9.5, 5.5, -6 - i * 16); s.add(pl); });
  for (let i = 0; i < 10; i++) { const p = box(.15, 6, .15, mat('#444')); p.position.set((i % 2 ? 1 : -1) * 7.5, 3, -i * 18); s.add(p); const pl = new (T().PointLight)('#ffb36a', 25, 16); pl.position.set((i % 2 ? 1 : -1) * 7, 6, -i * 18); s.add(pl); }
  const moon = new (T().Mesh)(new (T().SphereGeometry)(6, 16, 12), new (T().MeshBasicMaterial)({ color: '#fff2d0' })); moon.position.set(-30, 60, -160); s.add(moon);
  return s; };
/* estacionamiento subterráneo con público en círculo */
B.garage = function ({ r0 = 3.8 } = {}) { const s = new (T().Scene)(); s.background = new (T().Color)('#08070c'); s.fog = new (T().Fog)('#0c0a12', 8, 40);
  const ft = B.canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#4a4a52'; x.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { x.fillStyle = `rgba(${rnd() < .5 ? '0,0,0' : '255,255,255'},${rnd() * .08})`; x.fillRect(rnd() * w, rnd() * h, 2, 2); }
    x.strokeStyle = '#d8c04a'; x.lineWidth = 10; for (let i = 0; i < 4; i++) { x.beginPath(); x.moveTo(i * 128 + 20, 0); x.lineTo(i * 128 + 20, 180); x.stroke(); } x.fillStyle = 'rgba(40,20,10,.25)'; x.beginPath(); x.arc(330, 330, 90, 0, 7); x.fill(); });
  ft.wrapS = ft.wrapT = T().RepeatWrapping; ft.repeat.set(6, 6);
  const floor = new (T().Mesh)(new (T().PlaneGeometry)(60, 60), new (T().MeshStandardMaterial)({ map: ft, roughness: .95 })); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; s.add(floor);
  const ceil = box(60, .3, 60, mat('#2a2a30')); ceil.position.y = 3.6; s.add(ceil);
  for (let i = -3; i <= 3; i++) for (let j = -3; j <= 3; j++) { if (Math.abs(i) < 1 && Math.abs(j) < 1) continue; const c = box(.7, 3.6, .7, mat('#5a5a62')); c.position.set(i * 6, 1.8, j * 6); s.add(c); }
  s.add(new (T().HemisphereLight)('#8a7a9a', '#2a2020', 1.6));
  const lamp = new (T().SpotLight)('#ffd8a0', 95, 18, .75, .5, 1.4); lamp.position.set(0, 3.4, 0); lamp.target.position.set(0, 0, 0); lamp.castShadow = true; lamp.shadow.mapSize.set(1024, 1024); s.add(lamp); s.add(lamp.target);
  const bulb = new (T().Mesh)(new (T().CylinderGeometry)(.25, .35, .25, 10), new (T().MeshBasicMaterial)({ color: '#fff0c0' })); bulb.position.set(0, 3.35, 0); s.add(bulb);
  [[-5, -4, '#ff6a3a'], [5, 4, '#3a8aff'], [6, -6, '#ffd23f']].forEach(([x, z, c]) => { const p = new (T().PointLight)(c, 14, 10); p.position.set(x, 3, z); s.add(p); });
  const crowd = []; for (let k = 0; k < 40; k++) { const a = (k / 40) * Math.PI * 2 + rnd() * .1, r = r0 + (k % 3) * .7; if (Math.sin(a) > .8) continue;
    const P = B.person({ skin: ['#b98260', '#8a5a3a', '#d4a07a', '#6a4028'][k % 4], shirt: ['#2a2a34', '#7a1a1a', '#1a3a6a', '#4a4a2a', '#e8e8e8', '#3a2a4a'][k % 6], shorts: '#222', scale: .95 + rnd() * .12 });
    P.g.position.set(Math.cos(a) * r, 0, Math.sin(a) * r); P.g.lookAt(0, 0, 0); s.add(P.g); P.arms.forEach(x => { x.p.rotation.x = -.2; }); crowd.push({ P, ph: rnd() * 6, cheer: rnd() < .5, a, r }); }
  const bills = []; for (let k = 0; k < 14; k++) { const b = box(.16, .01, .08, mat('#5bd08a')); b.position.set((rnd() - .5) * 6, 2.5 + rnd(), (rnd() - .5) * 6); s.add(b); bills.push(b); }
  return { s, crowd, lamp, bills, anim: (t, hype = 0) => { crowd.forEach(c => { const up = c.cheer || hype > .5; c.P.body.position.y = Math.abs(Math.sin(t * (up ? 8 : 3) + c.ph)) * (up ? .08 : .02) * (1 + hype);
      c.P.arms.forEach((a, i) => { a.p.rotation.x = up ? -2.6 - Math.sin(t * 8 + c.ph + i) * .3 : -.2; }); }); bills.forEach((b, i) => { b.position.y = 3 - ((t * .6 + i * .37) % 3); b.rotation.y = t * 3 + i; b.rotation.x = t * 2 + i; b.visible = hype > .3; }); } };
};
/* ring callejero: tarimas de palés, lona manchada, postes chuecos, cuerdas de tendedero que se comban (y una se rompe) */
B.ring = function (scene, { half = 2.4, h = .6 } = {}) { const g = new (T().Group)(); scene.add(g);
  for (let i = -3; i <= 3; i++) for (let j = -3; j <= 3; j++) { const p = box(half * 2 / 7 - .04, h - .06, half * 2 / 7 - .04, mat(['#8a6a44', '#7a5c3a', '#9a7a50'][(i + j + 9) % 3])); p.position.set(i * half * 2 / 7, (h - .06) / 2, j * half * 2 / 7); g.add(p); }
  const lt = B.canvasTex(512, 512, (x, w, H) => { x.fillStyle = '#cfc4a8'; x.fillRect(0, 0, w, H); for (let k = 0; k < 26; k++) { x.fillStyle = `rgba(${rnd() < .3 ? '90,30,20' : '60,50,40'},${.15 + rnd() * .25})`; x.beginPath(); x.ellipse(rnd() * w, rnd() * H, 10 + rnd() * 50, 6 + rnd() * 30, rnd() * 3, 0, 7); x.fill(); }
    for (let k = 0; k < 4000; k++) { x.fillStyle = `rgba(0,0,0,${rnd() * .06})`; x.fillRect(rnd() * w, rnd() * H, 2, 2); } x.strokeStyle = 'rgba(80,60,40,.5)'; x.lineWidth = 6; x.strokeRect(10, 10, w - 20, H - 20); });
  const canvas = new (T().Mesh)(new (T().BoxGeometry)(half * 2 + .2, .04, half * 2 + .2), new (T().MeshStandardMaterial)({ map: lt, roughness: .95 })); canvas.position.y = h + .01; canvas.receiveShadow = true; g.add(canvas);
  const posts = [[-1, -1, .08], [1, -1, -.05], [1, 1, .12], [-1, 1, -.1]].map(([sx, sz, tilt], k) => { const p = new (T().Mesh)(new (T().CylinderGeometry)(.06, .08, 1.5, 7), mat(['#6a4a2a', '#7a7a7a', '#5a3a1a', '#8a8a6a'][k])); p.position.set(sx * half, h + .7, sz * half); p.rotation.z = tilt; p.rotation.x = tilt * .6; p.castShadow = true; g.add(p); return p; });
  const ropes = []; const rm = mat('#e8e2d0', { roughness: .9 }), rm2 = mat('#3a7ac8');
  [[0, 1], [1, 2], [2, 3], [3, 0]].forEach(([a, b], side) => [.95, 1.35].forEach((y, lv) => { const A = posts[a].position, Bp = posts[b].position;
    const mesh = new (T().Mesh)(new (T().BufferGeometry)(), lv ? rm : rm2); g.add(mesh); const rope = { mesh, A: new (T().Vector3)(A.x, h + y - .6 + .25, A.z), B: new (T().Vector3)(Bp.x, h + y - .6 + .25, Bp.z), sag: .12 + rnd() * .1, push: 0, broken: false, side, lv };
    rope.update = () => { if (rope.broken) { mesh.visible = false; return; } const m = rope.A.clone().lerp(rope.B, .5); const out = m.clone().setY(0).normalize(); m.y -= rope.sag + rope.push * .2; m.addScaledVector(out, rope.push);
      const c = new (T().QuadraticBezierCurve3)(rope.A, m.clone().multiplyScalar(2).sub(rope.A.clone().lerp(rope.B, .5)), rope.B); mesh.geometry.dispose(); mesh.geometry = new (T().TubeGeometry)(c, 16, .022, 5, false); };
    rope.update(); ropes.push(rope); }));
  const halves = []; ropes.forEach(r => { [r.A, r.B].forEach(P => { const hm = new (T().Mesh)(new (T().CylinderGeometry)(.02, .02, .9, 5), r.lv ? rm : rm2); hm.position.copy(P); hm.position.y -= .45; hm.visible = false; g.add(hm); halves.push({ r, hm }); }); });
  const stools = [[-1, -1], [1, 1]].map(([sx, sz]) => { const st = new (T().Group)(); const seat = box(.38, .05, .38, mat('#3a3a40')); seat.position.y = .45; st.add(seat); [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([a, b]) => { const l = box(.04, .45, .04, mat('#2a2a30')); l.position.set(a * .15, .22, b * .15); st.add(l); });
    st.position.set(sx * (half - .45), h, sz * (half - .45)); st.visible = false; g.add(st); return st; });
  return { g, posts, ropes, stools, h, half, breakRope: (k, on) => { ropes[k].broken = on; halves.filter(x => x.r === ropes[k]).forEach(x => { x.hm.visible = on; x.hm.rotation.z = on ? .2 : 0; }); ropes[k].update(); } };
};
/* guantes en primera persona (hijos de la cámara) */
B.povGloves = function (cam, color = '#c0161d') { const mk = (k) => { const g = new (T().Group)(); const gl = new (T().Mesh)(new (T().IcosahedronGeometry)(.13, 1), mat(color, { roughness: .35 })); gl.scale.set(1, .9, 1.25); g.add(gl);
    const cuff = new (T().Mesh)(new (T().CylinderGeometry)(.085, .09, .12, 10), mat('#f2f2f2')); cuff.rotation.x = Math.PI / 2; cuff.position.z = .17; g.add(cuff);
    const arm = new (T().Mesh)(new (T().CylinderGeometry)(.07, .085, .6, 8), mat('#b98260')); arm.rotation.x = Math.PI / 2; arm.position.z = .5; g.add(arm); cam.add(g); return g; };
  const L = mk(-1), R = mk(1); return { L, R, pose: ({ l = 0, r = 0, t = 0, hook = 0 } = {}) => {
    L.position.set(-.24 + l * .1, -.3 + l * .12 + Math.sin(t * 6) * .01, -.62 - l * .55); L.rotation.set(-.15, .2 - l * .2, 0);
    R.position.set(.24 - r * .1 - hook * .25, -.3 + r * .12 + hook * .05 + Math.sin(t * 6 + 1) * .01, -.62 - r * .55 - hook * .3); R.rotation.set(-.15, -.2 + r * .2 + hook * 1.1, hook * .8); } };
};
B.card = function (lines) { const t = B.canvasTex(1024, 600, (x, w, h) => { x.fillStyle = '#f4ecd8'; x.fillRect(0, 0, w, h); x.strokeStyle = '#1a1a1a'; x.lineWidth = 14; x.strokeRect(24, 24, w - 48, h - 48);
    x.fillStyle = '#b3121b'; x.fillRect(24, 24, w - 48, 120); x.fillStyle = '#fff'; x.font = 'bold 76px Inter, sans-serif'; x.textAlign = 'center'; x.fillText(lines[0], w / 2, 112);
    x.fillStyle = '#1a1a1a'; x.font = 'bold 64px Inter, sans-serif'; x.fillText(lines[1], w / 2, 300); x.font = '44px Inter, sans-serif'; x.fillText(lines[2], w / 2, 390); x.fillText(lines[3], w / 2, 470); });
  const m = new (T().Mesh)(new (T().BoxGeometry)(1.7, 1, .01), [mat('#eee'), mat('#eee'), mat('#eee'), mat('#eee'), new (T().MeshStandardMaterial)({ map: t, roughness: .7 }), mat('#e8e0cc')]); m.castShadow = true; return m; };
})();
