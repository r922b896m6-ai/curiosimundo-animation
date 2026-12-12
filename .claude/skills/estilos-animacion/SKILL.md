---
name: estilos-animacion
description: Catálogo de estilos y tipos de animación para los vídeos del dueño (CURIOSIMUNDO, PIXELDATO, series de ficción), incluido 3D con three.js y cámara en primera persona. Úsala al planear o elegir el estilo visual de un vídeo nuevo.
---

# Estilos de animación (recetas propias)

Inspirado en dos vídeos de referencia que mandó el dueño (diciembre de 2026): «10 estilos de animación» y «30 animaciones con Claude».
Son recetas nuestras; los packs de esos vídeos no se instalaron (se venden o regalan desde el perfil de sus autores).

## 3D real (nuevo)
- `lib/three.min.js` (three.js r157, licencia MIT en `lib/three.LICENSE.txt`) y `lib/box3d.js` (`B3`): ciudad de noche con neones,
  estacionamiento con público, personas y boxeadores articulados (`B3.person`, `B3.guard`, `B3.walk`), guantes en primera persona
  (`B3.povGloves`), tarjeta con texto (`B3.card`), texturas de canvas (`B3.canvasTex`, `B3.neon`, `B3.windowTex`).
- Un solo `<canvas>` con `preserveDrawingBuffer`, dibujado en `gm.onFrame`. Cámara por tiempos de palabras (`W('...')`).
- Primera persona: cámara a 1,65 m, balanceo al caminar, guantes hijos de la cámara, sacudida + destello rojo + desenfoque al recibir golpe.
- Ejemplo completo: `series/boxeo-tijuana/gen_ep01.py`.

## 10 estilos para una misma escena
Pixel art · pizarra (tiza sobre verde) · boceto luminoso (líneas neón sobre oscuro) · estilo PS2 (low-poly 3D, texturas simples) ·
cómic (contornos negros, tramas, bocadillos) · vector plano · línea minimalista · CGI · estilo LEGO (bloques con pivotes) · 3D explicativo (isométrico claro).

## 30 tipos de animación
Mapa con ruta · titular de diario · despiece · cartel de aeropuerto (letras que giran) · ciudad de código · gráfico de números ·
arcos sobre el mundo · enjambre de agentes · antes y después · grilla suiza · plano que se dibuja · notebook que se abre ·
hoja sobre la mesa · notificaciones · recorrido isométrico · acuarela · letras que golpean · contador de días · holograma ·
dibujo a tinta · tiempo profundo · curvas de nivel · silueta de neón · logo de partículas · producto que gira · pila de plata ·
ticket · iceberg · dibujo en primera persona · terminal que florece.
Para cada uno, usar las recetas de givemotion (`.agents/skills/givemotion/references/techniques/`) y nuestras librerías
(`cm.js`, `space.js`, `egypt.js`, `px.js`, `box3d.js`).
