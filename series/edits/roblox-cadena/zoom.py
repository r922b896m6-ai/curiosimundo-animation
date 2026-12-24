# Vertical + zooms sincronizados con la letra: cadena (7.04), zapatos nuevos (9.16), gorra nueva (10.04).
import sys,subprocess
F=sys.argv[1]
def sm(a,b): p=f"clip((it-{a})/{b-a},0,1)"; return f"({p}*{p}*(3-2*{p}))"
Sc=f"({sm(6.92,7.12)}-{sm(7.6,7.85)})"
Ss=f"({sm(9.02,9.2)}-{sm(9.86,10.06)})"
Sk=f"({sm(9.86,10.06)}-{sm(10.6,10.85)})"
z=f"1+1.6*{Sc}+1.6*{Ss}+1.5*{Sk}"
px=f"(574*(1-{Sc}-{Ss}-{Sk})+574*{Sc}+574*{Ss}+534*{Sk})"
py=f"(1020*(1-{Sc}-{Ss}-{Sk})+1110*{Sc}+1540*{Ss}+870*{Sk})"
x=f"clip({px}-iw/zoom/2,0,iw-iw/zoom)"; y=f"clip({py}-ih/zoom/2,0,ih-ih/zoom)"
cx="if(between(t,3.26,3.99)+between(t,4.66,6.39),520,663)"
vf=(f"crop=574:1020:'{cx}':60,scale=1148:2040:flags=lanczos,"
    f"zoompan=z='{z}':x='{x}':y='{y}':d=1:s=1080x1920:fps=30,"
    "unsharp=5:5:0.7:5:5:0.0,eq=saturation=1.12:contrast=1.04,setsar=1")
subprocess.run(['ffmpeg','-v','error','-y','-i',F,'-vf',vf,'-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-threads','2','out/roblox_cadena.mp4'],check=True)
