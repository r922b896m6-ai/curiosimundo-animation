# Subtítulos ASS palabra a palabra (estilo TikTok) a partir de words.json.
import json, re
W=json.load(open('words.json'))
HOT={'bellacotes','madre','mierda','pánico','cagado','gana','chingar','vale'}
def ts(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h}:{m:02d}:{s:05.2f}"
head="""[Script Info]
PlayResX: 720
PlayResY: 1280
ScriptType: v4.00+

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Inter Display Black,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,8,4,5,40,40,0

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]
norm=[]
for a,b,w in W:
    if re.fullmatch(r'\.?[A-Z]{1,2}\.?',w):   # tecleo/grito: letras sueltas
        norm.append((a,b,w.strip('.'),'g'))
    else: norm.append((a,b,w,'n'))
# agrupar: palabras normales de 1-2 (si son cortas), letras en bloques de 4
groups=[]; i=0
while i<len(norm):
    a,b,w,k=norm[i]
    if k=='g':
        j=i; s=''
        while j<len(norm) and norm[j][3]=='g' and j-i<4: s+=norm[j][2]; j+=1
        groups.append((a,norm[j-1][1],s,'g')); i=j
    else:
        if i+1<len(norm) and norm[i+1][3]=='n' and len(w)+len(norm[i+1][2])<=9 and norm[i+1][0]-b<0.25 and w.strip(',.').lower() not in HOT and norm[i+1][2].strip(',.').lower() not in HOT:
            groups.append((a,norm[i+1][1],w+' '+norm[i+1][2],'n')); i+=2
        else: groups.append((a,b,w,'n')); i+=1
for n,(a,b,txt,k) in enumerate(groups):
    end=groups[n+1][0] if n+1<len(groups) and groups[n+1][0]-b<0.6 else b+0.25
    txt=txt.strip(',.').upper()
    if k=='g': continue   # parte del grito/convulsión: sin subtítulos
    pop=r"\fscx70\fscy70\t(0,90,\fscx108\fscy108)\t(90,160,\fscx100\fscy100)"
    if k=='g':
        import random; random.seed(n)
        x=360+random.randint(-60,60); y=820+random.randint(-40,40); r=random.randint(-12,12)
        tag=r"{\pos(%d,%d)\frz%d\c&H3A3AFF&\fs84%s}"%(x,y,r,pop)
    else:
        hot=any(h in txt.lower() for h in HOT)
        tag=r"{\pos(360,860)%s%s}"%(r"\c&H00E5FF&" if hot else "",pop)
    ev.append(f"Dialogue: 0,{ts(a)},{ts(end)},W,,0,0,0,,{tag}{txt}")
open('subs.ass','w').write(head+'\n'.join(ev)+'\n')
print(len(ev))
