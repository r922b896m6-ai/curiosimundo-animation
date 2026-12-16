"""Narración con varias voces (diálogos). Entrada: guion con líneas «PERSONAJE|rate|pitch|pausa|texto» y cabeceras
«@VOZ PERSONAJE=es-MX-JorgeNeural». Salida: voz.mp3 + voz.json (palabras con 'spk') + lineas.json (inicio/fin/personaje de cada línea).
uso: python3 tools/dialogo.py <carpeta>   (lee <carpeta>/guion.txt)"""
import asyncio, json, ssl, sys, subprocess, os, re
import edge_tts, edge_tts.communicate as c
if os.path.exists("/root/.ccr/ca-bundle.crt"):
    c._SSL_CTX = c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
d = sys.argv[1].rstrip('/') + '/'
voices, segs = {}, []
for l in open(d + 'guion.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if l.startswith('@VOZ'):
        k, v = l[4:].strip().split('='); voices[k.strip()] = v.strip()
    elif l.strip() and not l.startswith('#'):
        segs.append(l.split('|', 4))
tmp = d + 'voz_parts'; os.makedirs(tmp, exist_ok=True)
norm = lambda s: re.sub(r'[^\wáéíóúñü]', '', s.lower())
async def one(i, voice, rate, pitch, text):
    for attempt in range(4):
        try:
            comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary"); words = []
            with open(f"{tmp}/{i}.mp3", "wb") as f:
                async for ch in comm.stream():
                    if ch["type"] == "audio": f.write(ch["data"])
                    elif ch["type"] == "WordBoundary":
                        s = ch["offset"] / 1e7; words.append({"word": ch["text"], "start": s, "end": s + ch["duration"] / 1e7})
            return words
        except Exception as e:
            print('reintento', i, e); await asyncio.sleep(2)
    raise RuntimeError('tts falló en la línea %d' % i)
async def main():
    allw, lines, t, files = [], [], 0.3, []
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '0.3', f'{tmp}/lead.wav']); files.append(f'{tmp}/lead.wav')
    for i, (spk, rate, pitch, pause, text) in enumerate(segs):
        ws = await one(i, voices[spk], rate, pitch, text)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{tmp}/{i}.mp3', '-ar', '24000', '-ac', '1', f'{tmp}/{i}.wav'])
        dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{tmp}/{i}.wav']))
        end = min(dur, ws[-1]['end'] + 0.15) if ws else dur
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{tmp}/{i}.wav', '-t', str(end), f'{tmp}/{i}t.wav']); files.append(f'{tmp}/{i}t.wav')
        toks = text.split(); k = 0
        for w in ws:
            while norm(toks[k]) == '': k += 1
            assert norm(toks[k]) == norm(w['word']), (toks[k], w['word'])
            allw.append({"word": toks[k], "start": round(t + w['start'], 3), "end": round(t + w['end'], 3), "spk": spk}); k += 1
        lines.append({"spk": spk, "start": round(t, 3), "end": round(t + end, 3), "text": text})
        t += end; p = float(pause)
        if p > 0:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', str(p), f'{tmp}/p{i}.wav']); files.append(f'{tmp}/p{i}.wav'); t += p
    open(f'{tmp}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in files))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-ar', '44100', '-ac', '2', '-b:a', '192k', d + 'voz.mp3'])
    json.dump(allw, open(d + 'voz.json', 'w'), ensure_ascii=False); json.dump(lines, open(d + 'lineas.json', 'w'), ensure_ascii=False, indent=0)
    subprocess.run(['rm', '-rf', tmp]); print('total', round(t, 2), 'líneas', len(lines))
asyncio.run(main())
