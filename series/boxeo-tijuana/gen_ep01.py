"""DE LA CALLE AL RING · Episodio 1 «300 pesos» (ficción, 9:16). Todo en 3D (three.js) con cámara en primera persona.
uso: python3 series/boxeo-tijuana/gen_ep01.py"""
import sys
R = '/home/user/curiosimundo-animation/'; sys.path.insert(0, R + 'tools')
from corto import corto
D = R + 'series/boxeo-tijuana/ep01/'
THEME = {'#FFD23F': '#ff5a36', '#1565C0, #0B2A5B': '#3a0f14, #0a0508', '#1d2a5a, #050a1a': '#3a0f14, #050203', 'color-mix(in oklab, #0B2A5B': 'color-mix(in oklab, #1a0505',
         '#frame {': '#frame { display:none;'}
corto(D, 'DE LA CALLE AL RING · Episodio 1 · 300 pesos', ['three.min.js', 'box3d.js'], [('s0', 0)],
 [(0, 'TIJUANA<br><em>2:00 AM</em>'), ('trescientos', '<em>$300</em> PESOS'), ('diego', 'DIEGO <em>RAMÍREZ</em><br>17 AÑOS'), ('estacionamiento', 'PELEAS<br><em>CLANDESTINAS</em>'),
  ('tanque', 'EL <em>TANQUE</em>'), ('veinte', '<em>+20</em> KG'), ('primer', 'ROUND <em>1</em>'), ('jefe', '«EL QUE NO SE LEVANTA,<br>NO <em>PELEA</em>»'),
  ('izquierda', '<em>IZQUIERDA</em>'), ('derecha', '<em>DERECHA</em>'), ('gancho', '¡<em>GANCHO</em>!'), (('cae', 2), '<em>K.O.</em>'), ('tarjeta', 'GIMNASIO<br><em>LA FRONTERA</em>'), ('cambió', 'ESA <em>TARJETA</em>')],
 r'''
  const THR = THREE, sec = $('s0'); sec.style.background = '#000';
  const { r, c } = B3.renderer(sec); const cam = new THR.PerspectiveCamera(55, 1080 / 1920, .05, 400);
  B3.seed(7); const city = B3.city(); B3.seed(11); const GA = B3.garage();
  const tank = B3.person({ skin: '#8a5a3a', shorts: '#111', gloves: '#1a1a1a', wide: 1.35, scale: 1.12, hair: '#0a0a0a' }); GA.s.add(tank.g); tank.g.rotation.y = 0;
  const suit = B3.person({ skin: '#c49070', suit: true, hair: '#6a6a6a' }); GA.s.add(suit.g); suit.g.visible = false;
  GA.s.add(cam); const fill = new THR.PointLight('#ffe2c4', 9, 9, 1.2); fill.position.set(0, .3, .2); cam.add(fill); const gl = B3.povGloves(cam); city.add(new THR.Group());
  const card = B3.card(['GIMNASIO LA FRONTERA', 'BOX · TIJUANA', 'Pregunta por Don Chuy', 'Av. Internacional · 6:00 AM']); card.visible = false; cam.add(card);
  /* capas 2D: destello rojo, viñeta */
  const red = document.createElement('div'); red.style.cssText = 'position:absolute;inset:0;z-index:4;background:radial-gradient(circle at 50% 50%, rgba(160,0,0,0) 30%, rgba(170,0,0,.85));opacity:0;pointer-events:none'; document.body.append(red);
  const vig = document.createElement('div'); vig.style.cssText = 'position:absolute;inset:0;z-index:3;background:radial-gradient(900px 1500px at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.65));pointer-events:none'; document.body.append(vig);
  /* tiempos (palabras de la narración) */
  const tB = W('llamo') - .6, tC = W('mi') - .3, tD = W('primer') - .3, tHit = W('esquivo') + .1, tE = W('jefe') - .5, tUp = W('levanta') - .2, tF = W('izquierda') - .4,
        tL = W('izquierda'), tR = W('derecha'), tG = W('gancho'), tK = W('cae', 2) - .1, tS = W('multitud') - .3, tCard = W('tarjeta') - .4, tH = W('esa') - .3;
  const ease = k => k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2, cl = gm.clamp, pulse = (t, a, d = .35) => { const k = (t - a) / d; return k < 0 || k > 1 ? 0 : Math.sin(k * Math.PI); };
  const look = (x, y, z) => cam.lookAt(x, y, z);
  gm.onFrame(sec, (l, i) => { const t = i.time; let scene = GA.s, blur = 0, redA = 0; card.visible = false; gl.L.visible = gl.R.visible = false; cam.rotation.z = 0;
    tank.g.visible = true; suit.g.visible = false;
    if (t < tB) { /* A: ciudad, dron que baja a la avenida */ scene = city; if (cam.parent !== city) city.add(cam); const k = ease(cl(t / tB)); cam.position.set(Math.sin(t * .3) * 1.5, 16 - k * 14, 30 - t * 5.5); look(0, 2 - k, cam.position.z - 30); cam.rotation.z = Math.sin(t * .4) * .05; }
    else { if (cam.parent !== GA.s) GA.s.add(cam); }
    if (t >= tB && t < tC) { /* B: entro caminando al estacionamiento */ const k = cl((t - tB) / (tC - tB)); cam.position.set(Math.sin(t * 7) * .02, 1.62 + Math.abs(Math.sin(t * 7)) * .04, 12 - k * 9); look(0, 1.6, -2);
      gl.L.visible = gl.R.visible = true; gl.pose({ t }); B3.guard(tank, { bob: t * 3 }); tank.g.position.set(0, 0, 0); GA.anim(t, .2); }
    if (t >= tC && t < tD) { /* C: El Tanque, plano bajo */ const k = cl((t - tC) / (tD - tC)); cam.position.set(.5 - k * .3, .9, 2.6 - k * .5); look(0, 1.95, 0); B3.guard(tank, { bob: t * 3 }); tank.head.rotation.y = Math.sin(t) * .15; GA.anim(t, .4); }
    if (t >= tD && t < tE) { /* D: POV, el golpe y la caída */ gl.L.visible = gl.R.visible = true; const pre = cl((t - (tHit - .5)) / .5), post = cl((t - tHit) / .9);
      B3.guard(tank, { punchR: pre * (1 - post), bob: t * 3, lean: pre * .15 }); GA.anim(t, .7);
      if (t < tHit) { cam.position.set(Math.sin(t * 2) * .05, 1.65, 2.5); look(0, 1.9, 0); gl.pose({ t, l: 0, r: 0 }); }
      else { const sh = Math.exp(-(t - tHit) * 5) * .08; const e = ease(post); cam.position.set(Math.sin(t * 50) * sh - e * .3, 1.65 - e * 1.4, 1.9 + e * .6); look(-e * 1.5, 2 - e * 0 + e * 3.5, -e * 1); cam.rotation.z += e * .5;
        redA = Math.max(pulse(t, tHit, .5), e * .45); blur = e * 6; } }
    if (t >= tE && t < tF) { /* E: en el suelo mirando la lámpara; me levanto */ const up = ease(cl((t - tUp) / 1.3)); GA.anim(t, .3); B3.guard(tank, { bob: t * 2 });
      cam.position.set(-.3 + up * .3, .25 + up * 1.4, 2.5 - up * .6); if (up < .01) look(-.2, 3.5, 1.4); else look(0, 1.0 + (1 - up) * 2.5 + up * 1, 0); cam.rotation.z += (1 - up) * .35;
      blur = (1 - up) * 4; redA = (1 - up) * .35; gl.L.visible = gl.R.visible = up > .5; gl.pose({ t }); }
    if (t >= tF && t < tS) { /* F: izquierda, derecha, gancho, K.O. */ gl.L.visible = gl.R.visible = true; GA.anim(t, cl((t - tK) / .5) + .5);
      const pl = pulse(t, tL), pr = pulse(t, tR), ph = pulse(t, tG, .45), fall = ease(cl((t - tK) / .8));
      gl.pose({ t, l: pl, r: pr, hook: ph }); cam.position.set(Math.sin(t * 3) * .04 + pl * .05 - pr * .05, 1.65, 2.3 - (pl + pr + ph) * .25); look(0, 1.8, 0); cam.rotation.z = -ph * .08;
      B3.guard(tank, { bob: t * 3 }); tank.head.rotation.y = (pl - pr) * .5; tank.head.rotation.z = ph * .6; tank.body.rotation.x = -fall * 1.4; tank.body.position.z = -fall * .7; tank.body.position.y = -fall * .3;
      tank.arms.forEach(a => { a.p.rotation.x -= fall * .8; }); }
    if (t >= tS && t < tH) { /* G: el señor de traje y la tarjeta */ GA.anim(t, 1); tank.body.rotation.x = -1.4; tank.body.position.set(0, -.3, -.7); suit.g.visible = true;
      const k = ease(cl((t - tS) / 2.4)); suit.g.position.set(-2.2 + k * 2.6, 0, -1.2 + k * 2.4); suit.g.rotation.y = .75; if (k < 1) B3.walk(suit, t, 1); else B3.walk(suit, 0, 0);
      suit.arms[1].p.rotation.x = -k * 1.2; cam.position.set(.2, 1.65, 3.4); look(suit.g.position.x * (1 - cl((t - tCard) / .5)), 1.7, suit.g.position.z);
      if (t > tCard) { card.visible = true; const c2 = ease(cl((t - tCard) / .6)); card.position.set(.4 * (1 - c2), -.35 + c2 * .2, -3.6 + c2 * .4); card.rotation.set(-.3 * (1 - c2), .5 * (1 - c2) + Math.sin(t) * .05, .05); } }
    if (t >= tH) { /* H: afuera, la tarjeta en la mano */ scene = city; if (cam.parent !== city) city.add(cam); cam.position.set(2.5, 1.65, 6 - (t - tH) * .3); look(0, 3, -60); card.visible = true;
      card.position.set(0, -.4 + Math.sin(t * 1.5) * .02, -3.3); card.rotation.set(-.15, Math.sin(t * .5) * .08, .04); blur = 0; }
    r.render(scene, cam); c.style.filter = blur > .1 ? `blur(${blur}px)` : 'none'; red.style.opacity = redA; });
''', 'continuará', 'DE LA CALLE<br>AL <span style="color:#ff5a36">RING</span><br><span style="font-size:60px">EPISODIO 1 · CONTINUARÁ</span>',
 [[0, 'primer', 'tension'], ['primer', 'multitud', 'battle'], ['multitud', 'continuará', 'tension_up'], ['continuará', 99, 'end']], tail=1.6,
 hits=['esquivo', 'izquierda', 'derecha', 'gancho', ('cae', 2)], final=('quieres', '¿QUIERES LA<br><span style="color:#ff5a36">PARTE 2</span>?'), theme=THEME, card=False)
'''
'''
