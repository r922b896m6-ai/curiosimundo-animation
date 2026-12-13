"""DE LA CALLE AL RING · Episodio 1 «300 pesos» (ficción, 9:16) — versión con diálogos (8 voces), público, ring callejero,
6 rounds y varias cámaras: primera persona, espectador, rival, aérea, grúa, esquina, desde la lona.
Voz: python3 tools/dialogo.py series/boxeo-tijuana/ep01   ·   Vídeo: python3 series/boxeo-tijuana/gen_ep01.py"""
import sys, json
R = '/home/user/curiosimundo-animation/'; sys.path.insert(0, R + 'tools')
from corto import corto
D = R + 'series/boxeo-tijuana/ep01/'
LT = json.load(open(D + 'lineas.json'))
L = lambda i: LT[i]['start']
THEME = {'#FFD23F': '#ff5a36', '#1565C0, #0B2A5B': '#3a0f14, #0a0508', '#1d2a5a, #050a1a': '#3a0f14, #050203', 'color-mix(in oklab, #0B2A5B': 'color-mix(in oklab, #1a0505',
         '#frame {': '#frame { display:none;'}
RND = [11, 16, 20, 24, 27, 31]
titles = [(0, 'TIJUANA<br><em>2:00 AM</em>'), (L(5) + 2.5, 'EL <em>TANQUE</em><br>90 KG'), (L(7) + 1.5, '<em>DIEGO</em> RAMÍREZ<br>17 AÑOS')]
titles += [(L(i), f'ROUND <em>{k + 1}</em>' if k < 5 else '<em>ÚLTIMO</em> ROUND') for k, i in enumerate(RND)]
titles += [(L(35), '<em>K.O.</em>'), (L(38), 'DON <em>CHUY</em>')]
titles += [(x + 3.2, '') for x, h in list(titles) if x + 3.2 < 160]
titles.sort()
JS = r'''
  const THR = THREE, sec = $('s0'); sec.style.background = '#000';
  const LT = %LT%, RS = %RS%, Ls = i => LT[i][0], Le = i => LT[i][1];
  const { r, c } = B3.renderer(sec); const cam = new THR.PerspectiveCamera(52, 1080 / 1920, .05, 400);
  B3.seed(7); const city = B3.city(); B3.seed(11); const GA = B3.garage({ r0: 4.4 }); const S3 = GA.s; const RG = B3.ring(S3, { half: 2.4, h: .6 }); const H = RG.h + .02;
  const fill = new THR.PointLight('#ffe2c4', 2.2, 6, 1.6); fill.position.set(0, .3, .2); cam.add(fill); S3.add(cam);
  const gl = B3.povGloves(cam, '#c0161d');
  const card = B3.card(['GIMNASIO LA FRONTERA', 'BOX · TIJUANA', 'Pregunta por Don Chuy', 'Av. Internacional · 6:00 AM']); card.visible = false; cam.add(card);
  const DG = B3.person({ skin: '#b98260', shorts: '#c0161d', gloves: '#c0161d', hair: '#120c08' }); S3.add(DG.g);
  const TK = B3.person({ skin: '#8a5a3a', shorts: '#111', gloves: '#1a1a1a', wide: 1.35, scale: 1.12, hair: '#0a0a0a' }); S3.add(TK.g);
  const FL = B3.person({ suit: true, skin: '#c49070', hair: '#111', hold: 'mic' }); S3.add(FL.g);
  const CH = B3.person({ skin: '#a87050', shirt: '#ffb030', shorts: '#2a4a8a', hat: '#1a1a1a' }); S3.add(CH.g);
  const LU = B3.person({ skin: '#c48a66', shirt: '#d84a8a', shorts: '#223', longHair: true, hair: '#2a1408', scale: .95 }); S3.add(LU.g);
  const BO = B3.person({ skin: '#9a6a48', shirt: '#6a8a3a', shorts: '#3a3a3a', hold: 'bottle', hat: '#7a5a2a' }); S3.add(BO.g);
  const SE = B3.person({ skin: '#b07a58', shirt: '#8a3ad8', shorts: '#2a2a3a', longHair: true, hair: '#5a5a5a', scale: .93 }); S3.add(SE.g);
  const CU = B3.person({ suit: true, skin: '#c49070', hair: '#9a9a9a', hat: '#2a2a2a' }); S3.add(CU.g);
  const place = (P, a, rr) => { P.g.position.set(Math.cos(a) * rr, 0, Math.sin(a) * rr); P.g.lookAt(0, 0, 0); };
  place(LU, -.55, 3.55); place(BO, 2.55, 3.55); place(SE, .9, 3.6); CH.g.position.set(-3.05, 0, -3.05); CH.g.lookAt(0, 0, 0);
  /* capas 2D: destello rojo, viñeta, nombre del que habla */
  const red = document.createElement('div'); red.style.cssText = 'position:absolute;inset:0;z-index:4;background:radial-gradient(circle at 50% 50%, rgba(160,0,0,0) 30%, rgba(170,0,0,.85));opacity:0;pointer-events:none'; document.body.append(red);
  const vig = document.createElement('div'); vig.style.cssText = 'position:absolute;inset:0;z-index:3;background:radial-gradient(900px 1500px at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.6));pointer-events:none'; document.body.append(vig);
  const NAMES = { DIEGO: ['DIEGO', '#ff5a36'], TANQUE: ['EL TANQUE', '#9aa0a8'], FLACO: ['EL FLACO · PRESENTADOR', '#ffd23f'], CHINO: ['EL CHINO · SU ESQUINA', '#ffb030'], LUPE: ['LUPE', '#ff7ab6'], BORRACHO: ['ESPECTADOR', '#8ad04a'], 'SEÑORA': ['ESPECTADORA', '#c08aff'], CHUY: ['DON CHUY', '#e8e2d0'] };
  const tag = document.createElement('div'); tag.style.cssText = "position:absolute;left:0;right:0;top:1160px;z-index:9;text-align:center;font:800 34px Inter;letter-spacing:.12em;opacity:0;text-shadow:0 3px 12px rgba(0,0,0,.9)"; document.body.append(tag);
  /* tiempos clave */
  const [r1, r2, r3, r4, r5, r6] = RS, hit1 = W('esquivé') + .05, rise = W('pelea') + .2, tRope = Ls(29) - .3, tKO = Ls(35) - .35;
  const cL = W('izquierda', 2), cR = W('derecha', 2), cG = W('gancho', 2), hg = [W('hígado'), W('otro'), W('otro', 2)];
  const ev = [{ t: r1 + 1.2, who: 'T', arm: 'L', hit: false }, { t: r1 + 2.4, who: 'D', arm: 'L', hit: false }, { t: hit1 - .35, who: 'T', arm: 'R', hit: true }];
  for (let k = 0; k < 7; k++) ev.push({ t: Ls(18) + .4 + k * 1.05, who: 'T', arm: k % 2 ? 'L' : 'R', hit: false });
  for (let k = 0; k < 6; k++) ev.push({ t: Ls(22) + .3 + k * .75, who: 'T', arm: 'B' + (k % 2 ? 'L' : 'R'), hit: true });
  hg.forEach(t => ev.push({ t: t - .15, who: 'D', arm: 'BR', hit: true })); [cL, cR].forEach((t, k) => ev.push({ t: t - .12, who: 'D', arm: k ? 'R' : 'L', hit: true })); ev.push({ t: cG - .12, who: 'D', arm: 'H', hit: true });
  for (let k = 0; k < 3; k++) ev.push({ t: r6 + .8 + k * .9, who: 'T', arm: k % 2 ? 'L' : 'R', hit: false });
  const cl = gm.clamp, ease = k => k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2, pulse = (t, a, d = .32) => { const k = (t - a) / d; return k < 0 || k > 1 ? 0 : Math.sin(k * Math.PI); };
  const V = (x, y, z) => new THR.Vector3(x, y, z);
  /* estado de los púgiles */
  function fighters(t) { const st = { seated: false, dDown: 0, tDown: 0 };
    let a = .8 + .35 * Math.sin(t * .35), dist = 1.6, cx = 0, cz = 0;
    if (t < r1) { if (t < Ls(10) - .5) { st.d = V(-1.55, H, -1.55); st.t = V(1.55, H, 1.55); } else { const k = ease(cl((t - Ls(10) + .5) / 1)); st.d = V(-1.55 + k * .85, H, -1.55 + k * .85); st.t = V(1.55 - k * .85, H, 1.55 - k * .85); } }
    else { if (t >= Ls(22) - .5 && t < r4) { cx = 0; cz = -1.35; a = -Math.PI / 2 + .15 * Math.sin(t); dist = 1.35; }
      if (t >= r4 && t < r5) st.seated = true;
      if (t >= tRope && t < r6) { const k = cl((t - tRope) / .6) * (1 - cl((t - tRope - 1.6) / .8)); cz = k * 1.2; a = Math.PI / 2 - .2; }
      const u = V(Math.cos(a), 0, Math.sin(a)), lat = (t >= r2 && t < r3) ? Math.sin((t - r2) * 3.1) * .35 : 0, perp = V(-u.z, 0, u.x);
      st.d = V(cx, H, cz).addScaledVector(u, -dist / 2).addScaledVector(perp, lat); st.t = V(cx, H, cz).addScaledVector(u, dist / 2); }
    if (st.seated) { st.d = V(-(RG.half - .45), H, -(RG.half - .45)); st.t = V(RG.half - .45, H, RG.half - .45); }
    st.dDown = t > hit1 && t < rise + 1 ? ease(cl((t - hit1) / .6)) * (1 - ease(cl((t - rise) / 1))) : 0; st.tDown = t > tKO ? ease(cl((t - tKO) / .9)) : 0; return st; }
  function poseF(P, who, t, st, other) { const me = who === 'D' ? st.d : st.t, op = who === 'D' ? st.t : st.d; P.g.position.copy(me); P.g.lookAt(op.x, me.y, op.z);
    let pl = 0, pr = 0, recoil = 0, body = 0;
    ev.forEach(e => { const k = pulse(t, e.t); if (!k) return; if (e.who === who) { if (e.arm === 'L' || e.arm === 'BL') pl = Math.max(pl, k); else pr = Math.max(pr, k); }
      else if (e.hit) { const kk = pulse(t, e.t + .12, .4); if (e.arm[0] === 'B') body = Math.max(body, kk); else recoil = Math.max(recoil, kk); } });
    B3.guard(P, { punchL: pl, punchR: pr, bob: t * 3 + (who === 'D' ? 1 : 0), lean: body * .45 - recoil * .25 });
    P.head.rotation.set(-recoil * .5, (who === 'D' ? 1 : -1) * recoil * .4, 0); P.legs.forEach(l => { l.kn.rotation.x = 0; });
    if (st.seated) { P.legs.forEach(l => { l.p.rotation.x = -1.4; l.kn.rotation.x = 1.4; }); P.body.position.y = -.42; P.arms.forEach(a => { a.p.rotation.x = -.4; a.el.rotation.x = -.6; }); }
    const down = who === 'D' ? st.dDown : st.tDown; P.body.rotation.x += -down * 1.45; P.body.position.y += -down * .45; P.body.position.z = -down * .5;
    if (who === 'D' && t > Ls(37) && t < Ls(38) + 1) { P.arms.forEach(a => { a.p.rotation.x = -3; a.el.rotation.x = 0; }); } }
  /* planos */
  const headOf = (P, s = 1.85) => P.g.position.clone().add(V(0, s * P.g.scale.y, 0));
  const shots = [
    [0, 'city'], [Ls(1), 'walk'], [Ls(4), 'crane'], [Ls(5), 'flaco'], [Ls(5) + 2.5, 'lowT'], [Ls(6), 'spec:BO'], [Ls(7), 'flaco'], [Ls(7) + 1.5, 'lowD'], [Ls(8), 'face:BO'], [Ls(9), 'face:LU'],
    [Ls(10), 'pov'], [r1, 'side'], [r1 + 3, 'pov'], [hit1 + .9, 'canvas'], [rise - 1.2, 'pov'], [Ls(15), 'spec:SE'], [r2, 'top'], [Ls(17), 'face:CH'], [Ls(18), 'orbit'], [Ls(19), 'spec:BO'],
    [r3, 'tpov'], [Ls(22), 'ropes'], [Ls(23), 'face:LU'], [r4, 'corner'], [Ls(26), 'cornerT'], [r5, 'pov'], [Ls(29) - .6, 'ropes2'], [Ls(30), 'flaco'], [r6, 'top'], [Ls(32), 'faceT'], [Ls(33), 'tpov'],
    [Ls(34), 'pov'], [tKO + .3, 'spec:SE'], [Ls(36), 'canvasT'], [Ls(37), 'crane2'], [Ls(38), 'chuy'], [Ls(39), 'chuyR'], [Ls(40), 'chuy'], [Ls(41), 'out']];
  const shotAt = t => { let s = shots[0]; for (const x of shots) if (t >= x[0]) s = x; return s; };
  const SPEC = { BO: BO, SE: SE, LU: LU, CH: CH };
  gm.onFrame(sec, (l, i) => { const t = i.time, [t0, mode] = shotAt(t), dt = t - t0, st = fighters(t); let scene = S3, blur = 0, redA = 0;
    [DG, TK, FL, CH, LU, BO, SE, CU].forEach(P => P.g.visible = true); gl.L.visible = gl.R.visible = false; card.visible = false; cam.rotation.z = 0;
    poseF(DG, 'D', t, st); poseF(TK, 'T', t, st);
    FL.g.visible = t < r1 + 1 || (t > Ls(30) - .2 && t < Ls(30) + 2.4) || (t > Ls(13) - .3 && t < Le(13) + .3) || (t > Ls(36) - .3 && t < Le(36) + .3);
    FL.g.position.set(t < r1 ? 0 : 1.2, H, t < r1 ? 0 : -1.4); FL.g.lookAt(0, H, 3); FL.arms[1].p.rotation.x = -1.3; FL.arms[1].el.rotation.x = -1.2; FL.arms[0].p.rotation.x = -.3 - Math.abs(Math.sin(t * 5)) * .8;
    if (t > Ls(13) - .3 && t < Le(13) + .3 || t > Ls(36) - .3) { FL.g.position.set(st.d.x * .2 + .9, H, st.d.z * .2 + .9); FL.g.lookAt(0, H, 0); FL.arms[0].p.rotation.x = -2.6 + Math.abs(Math.sin(t * 6)) * 1.2; }
    RG.stools.forEach(s => s.visible = st.seated); RG.ropes.forEach(rp => { rp.push = 0; });
    if (t >= Ls(22) && t < r4) { RG.ropes[0].push = .1 + Math.abs(Math.sin(t * 2.2)) * .25; RG.ropes[1].push = .08 + Math.abs(Math.sin(t * 2.2 + .4)) * .22; }
    const broke = t >= Ls(29) - .15; RG.breakRope(5, broke); if (t >= tRope && !broke) RG.ropes[5].push = cl((t - tRope) / .4) * .5; [0, 1, 4, 5].forEach(k => RG.ropes[k].update());
    const hype = (t > r1 ? .4 : .15) + pulse(t, tKO, 2) + pulse(t, rise, 1.5) + pulse(t, Ls(37), 2) + (t > Ls(28) && t < Ls(31) ? .3 : 0);
    GA.anim(t, hype); [LU, BO, SE].forEach((P, k) => { P.body.position.y = Math.abs(Math.sin(t * 6 + k)) * .05 * (1 + hype); P.arms.forEach((a, j) => { a.p.rotation.x = -2.4 - Math.sin(t * 7 + k + j) * .4 * hype; a.el.rotation.x = -.3; }); });
    if (t >= r4 && t < r5) { CH.g.position.set(-2.35, 0, -2.75); CH.g.lookAt(st.d.x, 0, st.d.z); CH.arms.forEach((a, k) => { a.p.rotation.x = -1.2 - Math.sin(t * 5 + k) * .3; }); } else { CH.g.position.set(-3.05, 0, -3.05); CH.g.lookAt(0, 0, 0); CH.arms.forEach((a, k) => { a.p.rotation.x = t > r1 ? -2.5 - Math.sin(t * 6 + k) * .4 : -.2; }); }
    CU.g.visible = t > Ls(37); if (CU.g.visible) { const k = ease(cl((t - Ls(37)) / 2.2)); CU.g.position.set(.3 + k * .2, 0, 6 - k * 2.8); CU.g.lookAt(st.d.x, 0, st.d.z); B3.walk(CU, t, 1 - k); CU.arms[1].p.rotation.x = t > W('seis') - .5 ? -1.3 : 0; }
    if (t > Ls(37) + 1.5) { DG.g.position.set(.4, H, 2.05); DG.g.lookAt(CU.g.position.x, H, CU.g.position.z); B3.guard(DG, { bob: 0 }); DG.arms.forEach(a => { a.p.rotation.x = -.4; a.el.rotation.x = -.5; }); DG.body.rotation.x = 0; DG.body.position.set(0, 0, 0); }
    const dH = headOf(DG), tH = headOf(TK, 1.85);
    const lookP = (from, to, shake = 0) => { cam.position.copy(from); if (shake) cam.position.add(V(Math.sin(t * 13) * shake, Math.sin(t * 17) * shake, 0)); cam.lookAt(to); };
    const mid = st.d.clone().lerp(st.t, .5).setY(1.5);
    switch (mode.split(':')[0]) {
      case 'city': { scene = city; if (cam.parent !== city) city.add(cam); const k = ease(cl(t / Ls(1))); cam.position.set(Math.sin(t * .3) * 1.5, 16 - k * 14, 30 - t * 5.5); cam.lookAt(0, 2 - k, cam.position.z - 30); cam.rotation.z = Math.sin(t * .4) * .05; break; }
      case 'walk': { const k = cl(dt / (Ls(4) - Ls(1))); CH.g.position.set(Math.sin(t) * .1, 0, 8.8 - k * 4.6); CH.g.lookAt(0, 0, 12); B3.walk(CH, t, 1); CH.arms[0].p.rotation.x = -1.6 + Math.sin(t * 4) * .4;
        lookP(V(Math.sin(t * 7) * .02, 1.62 + Math.abs(Math.sin(t * 7)) * .04, 11 - k * 4.6), V(CH.g.position.x * .5, 1.5, CH.g.position.z - 3)); gl.L.visible = gl.R.visible = true; gl.pose({ t }); DG.g.visible = false; break; }
      case 'crane': { const a = -.6 + dt * .18; lookP(V(Math.cos(a) * 5.2, 3.2 - dt * .2, Math.sin(a) * 5.2), V(0, .9, 0)); break; }
      case 'crane2': { const a = 1.2 + dt * .25; lookP(V(Math.cos(a) * 4.5, 3.6, Math.sin(a) * 4.5), V(st.d.x, 1.4, st.d.z)); break; }
      case 'flaco': { const f = FL.g.position; lookP(V(f.x + 1.4, 1.7, f.z + 1.6), V(f.x, 2.05, f.z), .004); break; }
      case 'lowT': lookP(V(st.t.x - 2.0, .9, st.t.z - 1.1), V(st.t.x, 1.9, st.t.z)); break;
      case 'lowD': lookP(V(st.d.x + 1.9, .9, st.d.z + 1.0), V(st.d.x, 1.8, st.d.z)); break;
      case 'spec': { const P = SPEC[mode.split(':')[1]]; P.g.visible = false; const p = P.g.position; lookP(V(p.x * 1.08, 1.72, p.z * 1.08), mid, .02); break; }
      case 'face': { const P = SPEC[mode.split(':')[1]], p = P.g.position, h = headOf(P, 1.8); lookP(h.clone().add(V(-p.x, 0, -p.z).normalize().multiplyScalar(2.0)).add(V(0, .05, 0)), h.clone().add(V(0, -.35, 0)), .006); break; }
      case 'faceT': lookP(tH.clone().add(st.d.clone().sub(st.t).setY(0).normalize().multiplyScalar(2.0)).add(V(.25, -.1, 0)), tH.clone().add(V(0, -.3, 0))); break;
      case 'pov': { DG.g.visible = st.dDown > .5 && false; DG.g.visible = false; gl.L.visible = gl.R.visible = true; const dn = st.dDown;
        const eye = st.d.clone().add(V(0, 1.68 - dn * 1.3, 0)).add(st.d.clone().sub(st.t).setY(0).normalize().multiplyScalar(.35)); let pl = 0, pr = 0, hk = 0, low = 0; ev.forEach(e => { if (e.who !== 'D') return; const k = pulse(t, e.t); if (e.arm === 'L') pl = Math.max(pl, k); if (e.arm === 'R') pr = Math.max(pr, k); if (e.arm === 'H') hk = Math.max(hk, k); if (e.arm === 'BR') { pr = Math.max(pr, k); low = Math.max(low, k); } });
        gl.pose({ t, l: pl, r: pr, hook: hk }); if (low) gl.R.position.y -= low * .25;
        const tgt = dn > .05 ? eye.clone().add(V(0, 3, 0)).add(st.t.clone().sub(st.d).multiplyScalar(.3)) : tH.clone().add(V(0, -.15, 0));
        const sh = Math.exp(-Math.max(0, t - hit1) * 5) * (t > hit1 ? .08 : 0); lookP(eye, tgt, .01 + sh); cam.rotation.z += dn * .45;
        if (t > hit1 - .05 && t < rise + 1) { redA = Math.max(pulse(t, hit1, .5), dn * .4); blur = dn * 5; } break; }
      case 'tpov': { TK.g.visible = false; const back = st.t.clone().sub(st.d).setY(0).normalize().multiplyScalar(.45); lookP(st.t.clone().add(back).add(V(0, 2.02, 0)), dH.clone().add(V(0, -.25, 0)), .008); break; }
      case 'side': { const n = V(-(st.t.z - st.d.z), 0, st.t.x - st.d.x).normalize(); lookP(mid.clone().addScaledVector(n, 3.4).setY(1.55), mid); break; }
      case 'orbit': { const a = dt * .5; lookP(mid.clone().add(V(Math.cos(a) * 3, 1.2, Math.sin(a) * 3)), mid); break; }
      case 'top': lookP(V(.01, 7.5, .3), V(0, 0, 0)); cam.rotation.z = dt * .05; break;
      case 'ropes': lookP(V(-2.6, 1.2, -3.6), V(st.d.x, 1.3, st.d.z), .01); break;
      case 'ropes2': lookP(V(2.6, 2.3, 5.4), V(0, 1.0, 1.6), .015); break;
      case 'canvas': { DG.g.visible = false; const eye = st.d.clone().add(V(0, .25, 0)); lookP(eye, V(eye.x + .3, 3.6, eye.z + .2)); cam.rotation.z = .3; blur = 3 * (1 - cl((t - rise + .5) / .8)); redA = .3; break; }
      case 'canvasT': { const w = new THR.Vector3(); TK.torso.getWorldPosition(w); lookP(w.clone().add(V(-1.4, 1.2, 1.3)), w); break; }
      case 'corner': lookP(st.d.clone().add(V(2.1, 1.5, 1.0)), st.d.clone().add(V(-.5, 1.0, -.4))); break;
      case 'cornerT': lookP(st.t.clone().add(V(-2.2, 1.5, -.9)), st.t.clone().add(V(0, 1.1, 0)), .004); TK.body.position.y += Math.sin(t * 4) * .02; break;
      case 'chuy': { const h = headOf(CU, 1.82); DG.g.visible = false; lookP(DG.g.position.clone().add(V(0, 1.68, 0)), h); gl.L.visible = gl.R.visible = true; gl.pose({ t });
        if (t > W('seis') - .4) { card.visible = true; const c2 = ease(cl((t - W('seis') + .4) / .7)); card.position.set(.2 * (1 - c2), -.45 + c2 * .1, -3.4); card.rotation.set(-.2, Math.sin(t) * .06, .04); } break; }
      case 'chuyR': { const h = headOf(DG); lookP(h.clone().add(CU.g.position.clone().sub(DG.g.position).setY(0).normalize().multiplyScalar(2.0)).add(V(.25, 0, 0)), h.clone().add(V(0, -.3, 0))); break; }
      case 'out': { scene = city; if (cam.parent !== city) city.add(cam); cam.position.set(2.5, 1.65, 6 - dt * .3); cam.lookAt(0, 3, -60); card.visible = true; card.position.set(0, -.45 + Math.sin(t * 1.5) * .02, -3.3); card.rotation.set(-.15, Math.sin(t * .5) * .08, .04); break; }
    }
    if (scene === S3 && cam.parent !== S3) S3.add(cam);
    r.render(scene, cam); c.style.filter = blur > .1 ? `blur(${blur}px)` : 'none'; red.style.opacity = redA;
    const ln = LT.find(x => t >= x[0] - .05 && t <= x[1] + .1); if (ln) { const [n, col] = NAMES[ln[2]]; tag.textContent = n; tag.style.color = col; tag.style.opacity = 1; } else tag.style.opacity = 0; });
'''.replace('%LT%', json.dumps([[round(x['start'], 2), round(x['end'], 2), x['spk']] for x in LT])).replace('%RS%', json.dumps([L(i) for i in RND]))
corto(D, 'DE LA CALLE AL RING · Episodio 1 · 300 pesos', ['three.min.js', 'box3d.js'], [('s0', 0)], titles, JS,
 L(42), 'DE LA CALLE<br>AL <span style="color:#ff5a36">RING</span><br><span style="font-size:60px">EPISODIO 1 · CONTINUARÁ</span>',
 [[0, L(11), 'tension'], [L(11), L(38), 'battle'], [L(38), L(42), 'tension_up'], [L(42), 99, 'end']], tail=1.6,
 hits=['esquivé', 'hígado', ('otro', 1), ('otro', 2), ('izquierda', 2), ('derecha', 2), ('gancho', 2)] + [round(L(22) + .42 + k * .75, 2) for k in range(6)], final=('quieres', '¿QUIERES LA<br><span style="color:#ff5a36">PARTE 2</span>?'), theme=THEME, card=False,
 extra={'crowd': [[L(1), L(41)]], 'cheers': [L(5) + 3, L(6), L(15), L(19), L(29), L(35), L(37)], 'ringbell': [L(i) - .2 for i in RND] + [L(35) + 6]})
